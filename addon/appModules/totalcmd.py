# Total Commander add-on for NVDA: app module for TOTALCMD.EXE and TOTALCMD64.EXE
# (NVDA maps totalcmd64 to this module name).
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Everything is found by structure: window classes and TC's internal interface WM_USER+50,
# never by words. Labels come from TC, roles and states from NVDA.

import ctypes
import os
import re
import time
from ctypes import wintypes

import addonHandler
import api
import appModuleHandler
import controlTypes
import core
import scriptHandler
import speech
import textInfos
import ui
import winUser
from NVDAObjects.IAccessible import IAccessible, getNVDAObjectFromEvent
from NVDAObjects.window import Window
from displayModel import DisplayModelTextInfo
from scriptHandler import script

addonHandler.initTranslation()

# Category of the commands in NVDA's Input gestures dialog (the program's name, not translated).
CATEGORY = "Total Commander"

_user32 = ctypes.windll.user32
_SendMessageTimeout = _user32.SendMessageTimeoutW
_SendMessageTimeout.argtypes = (
	wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM,
	wintypes.UINT, wintypes.UINT, ctypes.POINTER(ctypes.c_size_t),
)
_SendMessageTimeout.restype = ctypes.c_ssize_t
_user32.RedrawWindow.argtypes = (wintypes.HWND, ctypes.c_void_p, wintypes.HANDLE, wintypes.UINT)
_user32.RedrawWindow.restype = wintypes.BOOL
_SMTO_ABORTIFHUNG = 0x2
_RDW_INVALIDATE = 0x1
_RDW_UPDATENOW = 0x100
_RDW_ALLCHILDREN = 0x80
_user32.GetWindow.argtypes = (wintypes.HWND, wintypes.UINT)
_user32.GetWindow.restype = wintypes.HWND
_GW_HWNDNEXT = 2
_GW_CHILD = 5

# WM_USER+50: TC returns window handles and numbers (measured 2026-11-26, docs\stanje.md).
_TC_GET = winUser.WM_USER + 50
_GET_LIST = (1, 2)  # left, right file list
_GET_HEADER = (5, 6)
_GET_STATUS = (7, 8)
_GET_PATH = (9, 10)
_GET_ACTIVE_LIST = 3
_GET_ACTIVE_PANEL = 1000  # 1 left, 2 right

_DUPLICATE_FOCUS_SECONDS = 0.5
_MARK_COUNT_FALLBACK_MS = 400
_TREE_KEY_SECONDS = 1.0
_TREE_KEY_CHECK_MS = 200
_VIEW_QUIET_SECONDS = 1.5
_VIEW_MESSAGE_DELAY_MS = 150

_MAIN_CLASS = "TTOTAL_CMD"
_LIST_CLASS = "LCLListBox"
_TREE_DIALOG_CLASS = "TCHANGETREEDLG"  # Alt+F10, Stablo mapa


def _ensureInsertProfile():
	"""The configuration profile for TC (Insert keys) is kept by the add-on's global part."""
	try:
		from globalPlugins.nemovizTotalCommander import insertProfile
	except ImportError:
		from logHandler import log
		log.error("Total Commander add-on: global part not loaded", exc_info=True)
		return
	insertProfile.ensureOnFirstRun()


def _tcGet(mainHwnd, code):
	"""Asks TC's main window for a handle or number; 0 when TC does not answer."""
	result = ctypes.c_size_t(0)
	if not _SendMessageTimeout(mainHwnd, _TC_GET, code, 0, _SMTO_ABORTIFHUNG, 500, ctypes.byref(result)):
		return 0
	return result.value


def _mainWindow(hwnd):
	root = winUser.getAncestor(hwnd, winUser.GA_ROOT)
	if root and winUser.getClassName(root) == _MAIN_CLASS:
		return root
	return 0


def _windowText(hwnd):
	return winUser.getWindowText(hwnd) if hwnd else ""


def _panelIndex(listHwnd):
	"""0 for the left panel, 1 for the right, None when TC does not tell."""
	main = _mainWindow(listHwnd)
	if not main:
		return None
	for index, code in enumerate(_GET_LIST):
		if _tcGet(main, code) == listHwnd:
			return index
	return None


def _activePanel(anyHwnd):
	"""(main window, panel index) of the active panel, or (main, None)."""
	main = _mainWindow(anyHwnd) or api.getForegroundObject().windowHandle
	panel = _tcGet(main, _GET_ACTIVE_PANEL)
	return main, (panel - 1 if panel in (1, 2) else None)


def _stripFilter(text):
	"""'c:\\dir\\*.*' -> 'c:\\dir'; 'c:\\*.*' -> 'c:\\'; FTP paths use '/'."""
	cut = max(text.rfind("\\"), text.rfind("/"))
	if cut < 0 or not any(c in text[cut + 1:] for c in "*?"):
		return text
	path = text[:cut]
	if path.endswith(":") or path == "":
		path += text[cut]
	return path


def _panelPath(main, panel):
	if main and panel is not None:
		return _stripFilter(_windowText(_tcGet(main, _GET_PATH[panel])))
	return ""


def _parentName(path):
	"""Where '..' leads: the folder above the current one ('c:\\' for a top folder)."""
	sep = "/" if "/" in path and "\\" not in path else "\\"
	parts = [p for p in path.rstrip(sep).split(sep) if p]
	if len(parts) < 2:
		return ""
	target = parts[-2]
	return target + sep if target.endswith(":") else target


def _headerTitles(main, panel):
	"""Column titles as TC draws them in the header (NVDA's display model)."""
	hwnd = _tcGet(main, _GET_HEADER[panel]) if main and panel is not None else 0
	if not hwnd:
		return []
	titles = _readHeader(hwnd)
	if not titles:
		# The display model holds only what was drawn while NVDA ran: after NVDA restarts with
		# TC open, the header is empty until TC draws it again (author's machine, 2026-11-26).
		_user32.RedrawWindow(hwnd, None, None, _RDW_INVALIDATE | _RDW_UPDATENOW)
		titles = _readHeader(hwnd)
	return titles


def _readHeader(hwnd):
	# Each title is drawn separately, so it is its own chunk of text in the display model;
	# the joined text glued titles from different heights together ("AtributIme").
	# The title of the sorted column is drawn a little lower, so reading order put it last
	# ("Ime" after "Atribut", 2026-11-26); titles are ordered by their left edge instead.
	try:
		# The object must stay alive: the TextInfo holds only a weak reference to it.
		header = Window(windowHandle=hwnd)
		info = DisplayModelTextInfo(header, textInfos.POSITION_ALL)
		fields = info.getTextWithFields()
	except Exception:
		return []
	chunks = []
	offset = 0
	for field in fields:
		if not isinstance(field, str):
			continue
		title = field.strip()
		if title:
			start = offset + len(field) - len(field.lstrip())
			try:
				left = info._getBoundingRectFromOffset(start).left
			except Exception:
				left = None
			chunks.append((left, len(chunks), title))
		offset += len(field)
	if chunks and all(left is not None for left, _i, _t in chunks):
		chunks.sort()
	return [title for _left, _i, title in chunks]


def _nvdaBlank():
	"""NVDA's own word for an empty line ("blank", Croatian "prazno"), from NVDA's translations:
	addonHandler.initTranslation replaces _ only in this module, builtins keeps NVDA's."""
	import builtins
	return builtins._("blank")


def _plain(value):
	"""'<DIR>' -> 'DIR': TC's angle brackets are read out as symbols."""
	if len(value) > 2 and value.startswith("<") and value.endswith(">"):
		return value[1:-1]
	return value


def _statusText(main, panel):
	if main and panel is not None:
		return _windowText(_tcGet(main, _GET_STATUS[panel])).strip()
	return ""


def _markCounts(status):
	"""'0 KB / 878 KB u 1 / 3 datoteka, 0 / 2 mape' -> '1 / 3 datoteka, 0 / 2 mape':
	the status line from the marked file count on, without the sizes and without words of
	our own (as the JAWS script, decision 2026-11-18)."""
	parts = status.split("/")
	if len(parts) < 3 or not parts[1].split():
		return status
	return parts[1].split()[-1] + " /" + "/".join(parts[2:])


class FileItem(IAccessible):
	"""A row in a file panel: TC gives the columns separated by tabs."""

	scriptCategory = CATEGORY

	def _get_row(self):
		return super()._get_name() or ""

	def _get_columns(self):
		return self.row.split("\t")

	def _get_isUpDir(self):
		return self.columns[0] == ".."

	def _get_values(self):
		"""The columns after the name, without TC's angle brackets ("<DIR>" was read as
		"less than DIR greater than", author 2026-11-26)."""
		return [_plain(v) for v in self.columns[1:]]

	def _get_isMarked(self):
		return controlTypes.State.SELECTED in super()._get_states()

	def _get_name(self):
		first = self.columns[0]
		if first == "..":
			main = _mainWindow(self.windowHandle)
			target = _parentName(_panelPath(main, _panelIndex(self.windowHandle)))
			return f".. {target}" if target else ".."
		# A marked item starts with NVDA's own word for the state, before the name (author,
		# 2026-11-26: the state at the end, after the name and before the position, came too late).
		if self.isMarked:
			return f"{controlTypes.State.SELECTED.displayString} {first}"
		return first

	def _get_states(self):
		# TC's marked files come as MSAA "selected", which NVDA does not say on the focused row,
		# while every unmarked row gets "not selected". The name carries the marking instead.
		states = set(super()._get_states())
		states -= {controlTypes.State.SELECTED, controlTypes.State.SELECTABLE}
		return states

	def _hasUpDir(self):
		try:
			first = self.IAccessibleObject.accName(1) or ""
		except Exception:
			return False
		return first.split("\t")[0] == ".."

	def _get_positionInfo(self):
		# Position without '..', like the JAWS script.
		if self.isUpDir:
			return {}
		try:
			count = self.IAccessibleObject.accChildCount
		except Exception:
			return {}
		offset = 1 if self._hasUpDir() else 0
		index = self.IAccessibleChildID - offset
		total = count - offset
		if index < 1 or total < 1:
			return {}
		return {"indexInGroup": index, "similarItemsInGroup": total}

	def reportFocus(self):
		app = self.appModule
		if app._isDuplicateFocus((self.windowHandle, self.IAccessibleChildID, self.row)):
			return
		main = _mainWindow(self.windowHandle)
		panel = _panelIndex(self.windowHandle)
		path = _panelPath(main, panel)
		previous = app._lastPath.get(self.windowHandle)
		app._lastPath[self.windowHandle] = path
		if app._inViewQuiet():
			app._lastList = self.windowHandle
			return
		# A new folder in the same panel: its path first. Entering a panel says only the row.
		if path and previous is not None and previous != path and app._lastList == self.windowHandle:
			speech.speakMessage(path)
		app._lastList = self.windowHandle
		# After Insert: how many items are marked now, then the item TC moved to. TC first raises
		# focus again on the item it just marked (measured 2026-11-26); that one is not said.
		pending = app._pendingMark
		if pending and pending[0] == self.windowHandle:
			if not pending[2]:
				counts = _markCounts(_statusText(main, panel))
				if counts:
					speech.speakMessage(counts)
				app._pendingMark = (pending[0], pending[1], True)
			if self.IAccessibleChildID == pending[1]:
				return
			app._pendingMark = None
		super().reportFocus()

	def _isPendingMark(self):
		pending = self.appModule._pendingMark
		return bool(pending) and pending[0] == self.windowHandle

	def event_nameChange(self):
		# The item Insert just marked changes its name (the state word); after Insert only the
		# counts and the next item are said. With Space this is how the mark is heard.
		if self._isPendingMark():
			return
		super().event_nameChange()

	def event_stateChange(self):
		if self._isPendingMark():
			return
		super().event_stateChange()

	@script(
		# Translators: input help for the extended Insert in a file panel.
		description=_("Marks the item and moves to the next one, reporting how many items are marked"),
		gestures=("kb:insert", "kb:numpadInsert"),
	)
	def script_markAndMove(self, gesture):
		app = self.appModule
		app._pendingMark = (self.windowHandle, self.IAccessibleChildID, False)
		gesture.send()
		# On the last item TC may not raise focus at all: say the counts anyway, then stop waiting.
		core.callLater(_MARK_COUNT_FALLBACK_MS, app._endPendingMark, self.windowHandle)

	@script(
		# Translators: input help for NVDA+up arrow in a file panel.
		description=_("Reports the whole row of the focused item and its position"),
		gestures=("kb(desktop):NVDA+upArrow", "kb(laptop):NVDA+l"),
	)
	def script_reportRow(self, gesture):
		values = [v for v in [self.columns[0]] + self.values if v]
		seq = [", ".join(values)]
		# getPropertiesSpeech takes the position as positionInfo_<key> arguments.
		position = {f"positionInfo_{k}": v for k, v in self.positionInfo.items()}
		seq.extend(speech.getPropertiesSpeech(reason=controlTypes.OutputReason.QUERY, **position))
		speech.speak(seq)

	@script(
		# Translators: input help for Alt+1 to Alt+9 in a file panel.
		description=_("Reports a column after the name (Alt+1 to Alt+9); pressed twice, shows all columns"),
		gestures=[f"kb:alt+{n}" for n in range(1, 10)],
	)
	def script_reportColumn(self, gesture):
		number = int(gesture.mainKeyName)
		values = self.values
		columns = [self.columns[0]] + values
		main = _mainWindow(self.windowHandle)
		titles = _headerTitles(main, _panelIndex(self.windowHandle))
		# The name column may hold the extension too, so titles are matched from the right.
		titles = titles[-len(values):] if values and len(titles) >= len(values) else [""] * len(values)
		if scriptHandler.getLastScriptRepeatCount() == 1:
			allTitles = [""] + titles
			lines = [f"{t}: {v}" if t else v for t, v in zip(allTitles, columns)]
			ui.browseableMessage("\n".join(lines), CATEGORY)
			return
		if number > len(values):
			# Translators: when there is nothing to report, e.g. no such column.
			ui.message(_("Not available"))
			return
		title = titles[number - 1]
		value = values[number - 1]
		# A column that exists but holds no letter or digit ("----" for a folder's attributes)
		# was silent, which could mean anything (author, 2026-11-26): NVDA's own word for blank.
		if not any(c.isalnum() for c in value):
			value = _nvdaBlank()
		ui.message(f"{title}: {value}" if title else value)


class PanelList(IAccessible):
	"""A panel's list itself ("LEFT list"): quiet right after a view change, like its items."""

	def reportFocus(self):
		if self.appModule._inViewQuiet():
			return
		super().reportFocus()

	def _get_isPresentableFocusAncestor(self):
		# NVDA says the list as the new item's ancestor ("LEFT list") when TC rebuilds it.
		if self.appModule._inViewQuiet():
			return False
		return super().isPresentableFocusAncestor


def _isTreeRow(row):
	"""The folder tree (Ctrl+F8) shows full paths ("C:", "C:\\Program Files", "\\\\Desktop")
	without columns; file names cannot hold "\\" or ":" (JAWS script, measured 2026-11-21)."""
	return "\t" not in row and ("\\" in row or row.endswith(":"))


def _treeParts(path):
	"""Path segments without empty ones (the leading "\\\\" of virtual folders, a trailing "\\")."""
	return [p for p in path.split("\\") if p]


def _treeParent(path):
	cut = path.rstrip("\\").rfind("\\")
	return path[:cut] if cut > 0 else ""


def _hasSubfolders(path):
	"""Through the file system; virtual and network paths ("\\\\...") are not checked."""
	if path.startswith("\\\\"):
		return False
	if path.endswith(":"):
		path += "\\"
	try:
		with os.scandir(path) as entries:
			return any(e.is_dir(follow_symlinks=False) for e in entries)
	except OSError:
		return False


class TreeItem(IAccessible):
	"""A folder in TC's tree. TC exposes no branch state, so open branches are learned from what
	is seen and pressed, as in the JAWS script: the parents of a visible item are open; an item
	followed directly by its subfolder is open; moving down to an item that is not its subfolder
	means it is closed; Right Arrow on a branch opens it, Left Arrow on an open branch closes it."""

	role = controlTypes.Role.TREEVIEWITEM

	def _get_path(self):
		raw = (super()._get_name() or "").strip()
		# In the Alt+F10 dialog only the first row is a drive ("C:\"); the others are relative to
		# it ("app\proba\lijevo", measured 2026-11-26).
		if self._inTreeDialog and ":" not in raw and not raw.startswith("\\\\"):
			try:
				root = (self.IAccessibleObject.accName(1) or "").strip()
			except Exception:
				root = ""
			if root:
				return root.rstrip("\\") + "\\" + raw
		return raw

	def _get__inTreeDialog(self):
		root = winUser.getAncestor(self.windowHandle, winUser.GA_ROOT)
		return bool(root) and winUser.getClassName(root) == _TREE_DIALOG_CLASS

	def _get__openSet(self):
		return self.appModule._treeOpen.setdefault(self.windowHandle, set())

	def _get_name(self):
		parts = _treeParts(self.path)
		return parts[-1] if parts else self.path

	def _get_states(self):
		states = set(super()._get_states())
		states -= {controlTypes.State.SELECTED, controlTypes.State.SELECTABLE}
		# In the Alt+F10 dialog every branch stays open and the arrows only move (author,
		# 2026-11-26: "collapsed" was said, Left Arrow changed nothing): no branch state there.
		path = self.path
		if self._inTreeDialog or not _isTreeRow(path):
			return states
		if path in self._openSet:
			states.add(controlTypes.State.EXPANDED)
		elif _hasSubfolders(path):
			states.add(controlTypes.State.COLLAPSED)
		return states

	def _get_positionInfo(self):
		# Virtual folders below the desktop have only a name, so no level.
		if not _isTreeRow(self.path):
			return {}
		level = len(_treeParts(self.path))
		return {"level": level} if level else {}

	def _learn(self):
		app = self.appModule
		path = self.path
		index = self.IAccessibleChildID
		parent = _treeParent(path)
		while parent:
			self._openSet.add(parent)
			parent = _treeParent(parent)
		previous, previousIndex = app._treePrevious.get(self.windowHandle, ("", -1))
		if previous and previous != path:
			if _treeParent(path) == previous:
				self._openSet.add(previous)
			elif index == previousIndex + 1:
				# The next line is not its subfolder: the previous item is closed (or a leaf).
				self._openSet.discard(previous)
		app._treePrevious[self.windowHandle] = (path, index)

	def reportFocus(self):
		app = self.appModule
		if app._isDuplicateFocus((self.windowHandle, self.IAccessibleChildID, self.path)):
			return
		key = app._treeKey
		# Right Arrow on a closed branch opens it and moves to its first subfolder at once
		# (JAWS script, 2026-11-21): the opening is said first.
		if (
			key and key[1] and time.monotonic() - key[3] < _TREE_KEY_SECONDS
			and _treeParent(self.path) == key[0] and key[0] not in self._openSet
		):
			parts = _treeParts(key[0])
			speech.speakMessage(f"{parts[-1] if parts else key[0]} {controlTypes.State.EXPANDED.displayString}")
		self._learn()
		if app._inViewQuiet():
			return
		super().reportFocus()

	def _treeKeyScript(self, gesture, opening):
		app = self.appModule
		if self._inTreeDialog:
			gesture.send()
			return
		app._treeKey = (self.path, opening, self.IAccessibleChildID, time.monotonic())
		gesture.send()
		core.callLater(_TREE_KEY_CHECK_MS, app._afterTreeKey, self.windowHandle)

	@script(gesture="kb:rightArrow")
	def script_treeOpen(self, gesture):
		self._treeKeyScript(gesture, True)

	@script(gesture="kb:leftArrow")
	def script_treeClose(self, gesture):
		self._treeKeyScript(gesture, False)


# --- Drive menu (Alt+F1, Alt+F2) and the drive box of a panel --------------------------------

# TC's items are "[-c-]" for a drive, "[-+-]", "[-*-]" and "[-\-]" for This PC, Documents and
# Network; their labels are painted in a way screen readers cannot read (JAWS script,
# 2026-11-17). The names are asked from the Windows shell, as Explorer shows them.
_DRIVE_ITEM = re.compile(r"^\[-(.)-\]$")
_SHELL_FOLDERS = {"+": 17, "*": 5, "\\": 18}  # ssfDrives, ssfPersonal, ssfNetwork
_DRIVE_NAME_SECONDS = 30
_driveNames = {}


def _driveName(key):
	cached = _driveNames.get(key)
	if cached and time.monotonic() - cached[1] < _DRIVE_NAME_SECONDS:
		return cached[0]
	name = ""
	try:
		import comtypes.client
		shell = comtypes.client.CreateObject("Shell.Application", dynamic=True)
		if key in _SHELL_FOLDERS:
			name = shell.NameSpace(_SHELL_FOLDERS[key]).Title
		elif key.isalpha():
			item = shell.NameSpace(_SHELL_FOLDERS["+"]).ParseName(f"{key}:\\")
			label = item.Name if item else ""
			suffix = f" ({key.upper()}:)"
			if label.endswith(suffix):
				label = label[: -len(suffix)]
			name = f"{key} {label}" if label else key
	except Exception:
		name = ""
	_driveNames[key] = (name, time.monotonic())
	return name


def _driveText(raw):
	match = _DRIVE_ITEM.match((raw or "").strip())
	if not match:
		return None
	return _driveName(match.group(1)) or None


class DriveItem(IAccessible):
	"""An item of the drive menu: the drive letter and its label, or the special folder's name."""

	def _get_name(self):
		raw = super()._get_name()
		return _driveText(raw) or raw


class DriveBox(IAccessible):
	"""The drive box of a panel (Alt+F1 opens it): its value is the current drive."""

	def _get_value(self):
		raw = super()._get_value()
		return _driveText(raw) or raw


# --- TC's own dialogs: their texts are only painted, read from NVDA's display model ----------

_MESSAGE_CLASSES = ("TCheckMsgBox", "TExtMsgForm")  # questions such as the delete confirmation
_OVERWRITE_CLASS = "TOverWriteForm"
_PROGRESS_PREFIX = "TDLG2FILEACTION"  # copy, move, delete progress; also the Alt+F10 disk scan
_DIALOG_RETRY_MS = 200
_PROGRESS_INTERVAL_MS = 25000  # the periodic progress report (author, 2026-11-26)


def _windowLines(hwnd, redraw=False):
	"""The painted lines of a window, top to bottom, as NVDA's object review reads them."""
	def read():
		lines = []
		try:
			obj = Window(windowHandle=hwnd)  # kept alive: the TextInfo holds a weak reference
			info = DisplayModelTextInfo(obj, textInfos.POSITION_FIRST)
			for _i in range(200):
				line = info.copy()
				line.expand(textInfos.UNIT_LINE)
				text = " ".join(line.text.split())
				if text and (not lines or lines[-1] != text):
					lines.append(text)
				if not info.move(textInfos.UNIT_LINE, 1):
					break
		except Exception:
			return []
		return lines
	lines = read()
	if not lines and redraw:
		_user32.RedrawWindow(hwnd, None, None, _RDW_INVALIDATE | _RDW_UPDATENOW | _RDW_ALLCHILDREN)
		lines = read()
	return lines


def _childWindows(hwnd):
	result = []
	child = _user32.GetWindow(hwnd, _GW_CHILD)
	while child:
		result.append(child)
		child = _user32.GetWindow(child, _GW_HWNDNEXT)
	return result


def _controlWords(hwnd):
	"""Words of the dialog's buttons and check boxes (TC's own texts, without the & marks)."""
	words = set()
	for child in _childWindows(hwnd):
		words.update(winUser.getWindowText(child).replace("&", "").split())
	return words


def _messageQuestion(hwnd, redraw=False):
	"""The painted question of a TC message box: every line except the row of buttons."""
	controls = _controlWords(hwnd)
	lines = [
		line for line in _windowLines(hwnd, redraw)
		if not all(word in controls for word in line.split())
	]
	return " ".join(lines)


def _overwriteGroups(hwnd, redraw=False):
	"""[(label, path, details)] for the existing file and the new one, top to bottom.
	The two group boxes are Button windows with a child window (the icon); below each painted
	label come the path and "size, date" (JAWS script, measured again 2026-11-26)."""
	labels = [
		winUser.getWindowText(child).strip()
		for child in _childWindows(hwnd)
		if winUser.getClassName(child) == "Button" and _user32.GetWindow(child, _GW_CHILD)
	]
	lines = _windowLines(hwnd, redraw)
	found = []
	for label in labels:
		if label in lines:
			i = lines.index(label)
			if i + 2 < len(lines):
				found.append((i, label, lines[i + 1], lines[i + 2]))
	found.sort()
	return [(label, path, details) for _i, label, path, details in found]


def _overwriteSummary(hwnd, redraw=False):
	groups = _overwriteGroups(hwnd, redraw)
	if len(groups) < 2:
		return ""
	(label, existingPath, existing), (_label2, _newPath, new) = groups[0], groups[1]
	name = existingPath.replace("/", "\\").rsplit("\\", 1)[-1]
	# Translators: said when the overwrite dialog opens. {operation} is TC's own word
	# (e.g. "Overwrite"), {existing} and {new} are TC's "size, date" of the two files.
	return _("{operation} {name}. Existing: {existing}. New: {new}.").format(
		operation=label.rstrip(": "), name=name, existing=existing, new=new,
	)


def _dialogIntro(hwnd, cls, redraw=False):
	if cls == _OVERWRITE_CLASS:
		return _overwriteSummary(hwnd, redraw)
	question = _messageQuestion(hwnd, redraw)
	if not question:
		return ""
	# The window's title first (author, 2026-11-26: only the question was heard). NVDA itself
	# says the title of TExtMsgForm, but not of TCheckMsgBox (measured 2026-11-26).
	title = winUser.getWindowText(hwnd).strip() if cls == "TCheckMsgBox" else ""
	return f"{title}. {question}" if title else question


def _progressParts(hwnd):
	"""(total percent, file percent, counts, time left, current file name) from the painted
	lines: the first percent line is the current file, the second the total (one line: only
	the total); the first path is the source; the first other line holds the operation and the
	time left after its last comma; the first other " / " line the counts (JAWS script)."""
	title = winUser.getWindowText(hwnd).strip()
	filePct = totalPct = header = counts = fileName = ""
	for line in _windowLines(hwnd, redraw=True):
		if line == title:
			continue
		if line.endswith("%"):
			if not filePct:
				filePct = line
			elif not totalPct:
				totalPct = line
		elif "\\" in line or ":/" in line:  # a path (FTP: "0:/pub")
			if not fileName:
				fileName = line.replace("/", "\\").rsplit("\\", 1)[-1]
		elif not header:
			header = line
		elif not counts and " / " in line:
			counts = line
	if filePct and not totalPct:
		filePct, totalPct = "", filePct
	if not counts and " / " in header:
		header, counts = "", header
	timeLeft = header.rsplit(",", 1)[-1].strip() if "," in header else ""
	return totalPct, filePct, counts, timeLeft, fileName


def _progressSummary(hwnd):
	totalPct, filePct, counts, timeLeft, _name = _progressParts(hwnd)
	parts = []
	if totalPct:
		# Translators: total progress of a copy, e.g. "Total 16 %".
		parts.append(_("Total {percent}").format(percent=totalPct))
	if filePct:
		# Translators: progress of the current file, e.g. "file 100 %".
		parts.append(_("file {percent}").format(percent=filePct))
	if counts:
		parts.append(counts)
	if timeLeft:
		# Translators: time left of a copy, as TC shows it.
		parts.append(_("left {time}").format(time=timeLeft))
	return ", ".join(parts)


def _progressTick(hwnd):
	"""The periodic report: the current file and the total (author, 2026-11-26)."""
	totalPct, _filePct, _counts, _time, name = _progressParts(hwnd)
	parts = [name] if name else []
	if totalPct:
		parts.append(_("Total {percent}").format(percent=totalPct))
	return ", ".join(parts)



class AppModule(appModuleHandler.AppModule):

	scriptCategory = CATEGORY

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self._lastFocusKey = None
		self._lastFocusTime = 0.0
		self._lastPath = {}
		self._lastList = None
		# After Insert: (list window, child ID of the item marked, counts already said).
		self._pendingMark = None
		# Folder tree: open branches (paths), the last item and its list position, and the last
		# Right or Left Arrow: (path, opening, child ID, time).
		self._treeOpen = {}  # list window -> set of open paths
		self._treePrevious = {}  # list window -> (path, child ID)
		self._treeKey = None
		self._viewQuietUntil = 0.0
		# The TC dialog whose painted question or summary was already said.
		self._announcedDialog = None
		# The progress window being reported periodically.
		self._progressWindow = None
		_ensureInsertProfile()

	def _afterTreeKey(self, listHwnd):
		"""After Right or Left Arrow in the tree: if the focus stayed on the item, TC opened or
		closed it, which is said; a move to another item is spoken by the focus handling."""
		key = self._treeKey
		focus = api.getFocusObject()
		if not key or not isinstance(focus, TreeItem) or focus.windowHandle != listHwnd:
			return
		path, opening, childID, _t = key
		if focus.IAccessibleChildID != childID:
			return
		parts = _treeParts(path)
		name = parts[-1] if parts else path
		if opening:
			if (_hasSubfolders(path) or path.startswith("\\\\")) and path not in self._treeOpen.setdefault(listHwnd, set()):
				self._treeOpen.setdefault(listHwnd, set()).add(path)
				speech.speakMessage(f"{name} {controlTypes.State.EXPANDED.displayString}")
		elif path in self._treeOpen.setdefault(listHwnd, set()):
			self._treeOpen.setdefault(listHwnd, set()).discard(path)
			seq = [f"{name} {controlTypes.State.COLLAPSED.displayString}"]
			seq.extend(speech.getPropertiesSpeech(
				reason=controlTypes.OutputReason.QUERY, positionInfo_level=len(parts),
			))
			speech.speak(seq)

	def _endPendingMark(self, listHwnd):
		pending = self._pendingMark
		if not pending or pending[0] != listHwnd:
			return
		self._pendingMark = None
		if not pending[2]:
			counts = _markCounts(_statusText(_mainWindow(listHwnd), _panelIndex(listHwnd)))
			if counts:
				ui.message(counts)

	def chooseNVDAObjectOverlayClasses(self, obj, clsList):
		if isinstance(obj, IAccessible) and obj.role in (controlTypes.Role.LISTITEM, controlTypes.Role.COMBOBOX):
			try:
				childID = obj.IAccessibleChildID
				raw = obj.IAccessibleObject.accName(childID) if obj.role == controlTypes.Role.LISTITEM \
					else obj.IAccessibleObject.accValue(childID)
			except Exception:
				raw = ""
			if _DRIVE_ITEM.match((raw or "").strip()):
				clsList.insert(0, DriveItem if obj.role == controlTypes.Role.LISTITEM else DriveBox)
				return
		if (
			obj.windowClassName == _LIST_CLASS
			and isinstance(obj, IAccessible)
			and obj.role == controlTypes.Role.LIST
			and _mainWindow(obj.windowHandle)
		):
			clsList.insert(0, PanelList)
			return
		if (
			obj.windowClassName == _LIST_CLASS
			and isinstance(obj, IAccessible)
			and obj.role == controlTypes.Role.LISTITEM
		):
			if _mainWindow(obj.windowHandle):
				# A panel shows files or the folder tree (Ctrl+F8) in the same list. The tree starts
				# with a path ("\\Desktop"); its virtual folders below have only names. Only in the
				# main window: other lists with paths (search results) are not trees.
				try:
					first = obj.IAccessibleObject.accName(1) or ""
				except Exception:
					first = ""
				if _isTreeRow(first):
					clsList.insert(0, TreeItem)
				else:
					# Full view has tab-separated columns; Brief view only names (2026-11-26).
					clsList.insert(0, FileItem)
			elif winUser.getClassName(winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT)) == _TREE_DIALOG_CLASS:
				# Alt+F10: every row of its list is a folder.
				clsList.insert(0, TreeItem)

	def _isDuplicateFocus(self, key):
		"""TC raises focus twice for the same item within a few milliseconds (after Tab, at start,
		in the tree dialog), with a focus loss in between (measured 2026-11-26)."""
		now = time.monotonic()
		if key == self._lastFocusKey and now - self._lastFocusTime < _DUPLICATE_FOCUS_SECONDS:
			return True
		self._lastFocusKey = key
		self._lastFocusTime = now
		return False

	def _inViewQuiet(self):
		return time.monotonic() < self._viewQuietUntil

	@staticmethod
	def _viewMessage(key):
		"""Messages for TC's view and sort keys, in TC's own words (its menus; the Croatian ones
		from WCMD_HR.MNU, as in the JAWS script)."""
		messages = {
			# Translators: TC's view, said after Ctrl+F1 (TC's menu word).
			"f1": _("Brief view"),
			# Translators: TC's view, said after Ctrl+F2.
			"f2": _("Full view"),
			# Translators: TC's view, said after Ctrl+Shift+F1.
			"shift+f1": _("Thumbnail view"),
			# Translators: TC's view, said after Ctrl+Shift+F2.
			"shift+f2": _("Comments view"),
			# Translators: TC's view, said after Ctrl+F8.
			"f8": _("Tree view"),
			# Translators: TC's view, said after Ctrl+Shift+F8.
			"shift+f8": _("Separate tree"),
			# Translators: TC's sort order, said after Ctrl+F3.
			"f3": _("Sorted by name"),
			# Translators: TC's sort order, said after Ctrl+F4.
			"f4": _("Sorted by extension"),
			# Translators: TC's sort order, said after Ctrl+F5.
			"f5": _("Sorted by date"),
			# Translators: TC's sort order, said after Ctrl+F6.
			"f6": _("Sorted by size"),
			# Translators: TC's sort order, said after Ctrl+F7.
			"f7": _("Unsorted"),
			# Translators: TC's command, said after Ctrl+Q.
			"q": _("Quick View Panel"),
			# Translators: TC's command, said after Ctrl+T.
			"t": _("New Folder Tab"),
			# Translators: TC's filter, said after Ctrl+F10.
			"f10": _("All Files"),
			# Translators: TC's filter, said after Ctrl+F11.
			"f11": _("Programs"),
		}
		return messages.get(key, "")

	@script(
		# Translators: input help for TC's view and sort keys.
		description=_("Changes the panel view or sorting as Total Commander does, and says the new one"),
		gestures=(
			"kb:control+f1", "kb:control+f2", "kb:control+shift+f1", "kb:control+shift+f2",
			"kb:control+f8", "kb:control+shift+f8", "kb:control+f3", "kb:control+f4",
			"kb:control+f5", "kb:control+f6", "kb:control+f7", "kb:control+q", "kb:control+t",
			"kb:control+f10", "kb:control+f11",
		),
	)
	def script_changeView(self, gesture):
		inMain = self._inMainWindow()
		gesture.send()
		if not inMain:
			return
		shift = "shift+" if "shift" in getattr(gesture, "modifierNames", ()) else ""
		message = self._viewMessage(shift + gesture.mainKeyName)
		if not message:
			return
		# The name at once; TC's re-reading of the panel and item stays quiet for a while
		# (JAWS script, author's decision 2026-11-21). Said a moment later, so the focus
		# events of the change do not cut it off.
		self._viewQuietUntil = time.monotonic() + _VIEW_QUIET_SECONDS
		core.callLater(_VIEW_MESSAGE_DELAY_MS, ui.message, message)

	@script(
		# Translators: input help for Alt+F10 in Total Commander's main window.
		description=_("Opens Total Commander's directory tree window and says its name"),
		gesture="kb:alt+f10",
	)
	def script_directoryTree(self, gesture):
		inMain = self._inMainWindow()
		gesture.send()
		if inMain:
			# TC first scans the disk in a progress window that says only "Total Commander"
			# (author, 2026-11-26): its name at once, so it is clear what started.
			# Translators: TC's directory tree window (Alt+F10), in TC's own words.
			core.callLater(_VIEW_MESSAGE_DELAY_MS, ui.message, _("Directory tree"))

	def _inMainWindow(self):
		fg = api.getForegroundObject()
		return fg is not None and fg.windowClassName == _MAIN_CLASS

	@script(
		# Translators: input help for Alt+Shift+P.
		description=_("Reports the path of the active panel; pressed twice, copies it to the clipboard"),
		gesture="kb:alt+shift+p",
	)
	def script_reportPath(self, gesture):
		if not self._inMainWindow():
			gesture.send()
			return
		main, panel = _activePanel(api.getForegroundObject().windowHandle)
		path = _panelPath(main, panel)
		if not path:
			ui.message(_("Not available"))
			return
		if scriptHandler.getLastScriptRepeatCount() == 1:
			api.copyToClip(path, notify=True)
		else:
			ui.message(path)

	@script(
		# Translators: input help for Alt+Shift+A.
		description=_("Reports which panel is active"),
		gesture="kb:alt+shift+a",
	)
	def script_reportActivePanel(self, gesture):
		if not self._inMainWindow():
			gesture.send()
			return
		main, panel = _activePanel(api.getForegroundObject().windowHandle)
		listHwnd = _tcGet(main, _GET_LIST[panel]) if panel is not None else 0
		name = ""
		if listHwnd:
			obj = getNVDAObjectFromEvent(listHwnd, winUser.OBJID_CLIENT, 0)
			name = (obj.name or "").strip() if obj else ""
		if not name:
			ui.message(_("Not available"))
			return
		# Translators: {panel} is TC's own panel name, e.g. LEFT.
		ui.message(_("Active panel {panel}").format(panel=name))

	@script(
		# Translators: input help for NVDA+End in Total Commander's main window.
		description=_("Reports the status bar of the active panel"),
		gestures=("kb(desktop):NVDA+end", "kb(laptop):NVDA+shift+end"),
	)
	def script_reportStatusBar(self, gesture):
		fg = api.getForegroundObject()
		if fg and fg.windowClassName.startswith(_PROGRESS_PREFIX):
			# The progress window: a summary instead of the status line (JAWS: Insert+Page Down).
			ui.message(_progressSummary(fg.windowHandle) or _("Not available"))
			return
		if not self._inMainWindow():
			# Elsewhere (dialogs, Lister) NVDA's own command.
			import globalCommands
			globalCommands.commands.script_reportStatusLine(gesture)
			return
		main, panel = _activePanel(api.getForegroundObject().windowHandle)
		ui.message(_statusText(main, panel) or _("Not available"))

	# --- TC's own dialogs (phase 2) -------------------------------------------------------

	def event_gainFocus(self, obj, nextHandler):
		root = winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT) if obj.windowHandle else 0
		cls = winUser.getClassName(root) if root else ""
		if cls in _MESSAGE_CLASSES or cls == _OVERWRITE_CLASS:
			if root != self._announcedDialog:
				self._announcedDialog = root
				text = _dialogIntro(root, cls)
				if text:
					speech.speakMessage(text)
				else:
					# Not painted yet: said once it is, after the focused control.
					core.callLater(_DIALOG_RETRY_MS, self._introLater, root, cls)
		elif cls == _MAIN_CLASS:
			self._announcedDialog = None
		if cls.startswith(_PROGRESS_PREFIX) and self._progressWindow != root:
			self._progressWindow = root
			core.callLater(_PROGRESS_INTERVAL_MS, self._progressReport, root)
		nextHandler()

	def _progressReport(self, hwnd):
		"""Every 25 seconds while the progress window is in the foreground: the current file and
		the total; the progress bars themselves are silent there (author, 2026-11-26)."""
		if self._progressWindow != hwnd:
			return
		if not _user32.IsWindow(hwnd) or api.getForegroundObject().windowHandle != hwnd:
			self._progressWindow = None
			return
		text = _progressTick(hwnd)
		if text:
			ui.message(text)
		core.callLater(_PROGRESS_INTERVAL_MS, self._progressReport, hwnd)

	def event_valueChange(self, obj, nextHandler):
		# The automatic percentages of TC's progress windows jumped between the bars and cut each
		# other off (author, 2026-11-26): silent there; NVDA+End and the periodic report instead.
		if obj.role == controlTypes.Role.PROGRESSBAR and obj.windowHandle:
			root = winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT)
			if root and winUser.getClassName(root).startswith(_PROGRESS_PREFIX):
				return
		nextHandler()

	def _introLater(self, root, cls):
		if winUser.getAncestor(api.getFocusObject().windowHandle, winUser.GA_ROOT) != root:
			return
		text = _dialogIntro(root, cls, redraw=True)
		if text:
			ui.message(text)

	@script(
		# Translators: input help for NVDA+B in Total Commander's dialogs.
		description=_("In Total Commander's own dialogs, reads the whole dialog including its painted text"),
		gesture="kb:NVDA+b",
	)
	def script_readDialog(self, gesture):
		fg = api.getForegroundObject()
		cls = fg.windowClassName if fg else ""
		if not (cls in _MESSAGE_CLASSES or cls == _OVERWRITE_CLASS or cls.startswith(_PROGRESS_PREFIX)):
			import globalCommands
			globalCommands.commands.script_speakForeground(gesture)
			return
		hwnd = fg.windowHandle
		if cls == _OVERWRITE_CLASS:
			groups = _overwriteGroups(hwnd)
			text = " ".join(f"{label} {path}, {details}." for label, path, details in groups)
		else:
			text = " ".join(_windowLines(hwnd, redraw=True))
		speech.speak([fg.name or "", text or _("Not available")])
