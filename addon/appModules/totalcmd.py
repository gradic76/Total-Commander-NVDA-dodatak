# Total Commander add-on for NVDA: app module for TOTALCMD.EXE and TOTALCMD64.EXE
# (NVDA maps totalcmd64 to this module name).
# Design and project: Nemoguća vizija; coding: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Everything is found by structure: window classes and TC's internal interface WM_USER+50,
# never by words. Labels come from TC, roles and states from NVDA.

import ctypes
import os
import time
from ctypes import wintypes

import addonHandler
import api
import appModuleHandler
import config
import controlTypes
import globalVars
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
_SMTO_ABORTIFHUNG = 0x2

# WM_USER+50: TC returns window handles and numbers (measured 2026-11-26, docs\stanje.md).
_TC_GET = winUser.WM_USER + 50
_GET_LIST = (1, 2)  # left, right file list
_GET_HEADER = (5, 6)
_GET_STATUS = (7, 8)
_GET_PATH = (9, 10)
_GET_ACTIVE_LIST = 3
_GET_ACTIVE_PANEL = 1000  # 1 left, 2 right

_DUPLICATE_FOCUS_SECONDS = 0.5

_MAIN_CLASS = "TTOTAL_CMD"
_LIST_CLASS = "LCLListBox"


# Insert marks files in TC, but both Inserts are NVDA keys by default. A configuration profile
# triggered by TC makes only the numeric Insert (or Caps Lock) the NVDA key there, so the extended
# Insert reaches TC (measured 2026-11-26). The user can change or delete the profile in NVDA.
_PROFILE_NAME = "Total Commander"
_PROFILE_TRIGGERS = ("app:totalcmd64", "app:totalcmd")
_PROFILE_MARKER = "nemovizTotalCommander-profile.done"
_MODIFIER_EXTENDED_INSERT = 4
_MODIFIER_NUMPAD_INSERT = 2


def _ensureInsertProfile():
	"""Creates the profile once. Never again after that, so a deleted profile stays deleted."""
	from logHandler import log
	try:
		configPath = globalVars.appArgs.configPath
		marker = os.path.join(configPath, _PROFILE_MARKER)
		if os.path.exists(marker):
			return
		profileFile = os.path.join(configPath, "profiles", _PROFILE_NAME + ".ini")
		triggers = config.conf.triggersToProfiles
		# A profile of the same name or a trigger for TC is the user's own: leave everything alone.
		if not os.path.exists(profileFile) and not any(t in triggers for t in _PROFILE_TRIGGERS):
			base = config.conf.profiles[0]
			keys = int(base.get("keyboard", {}).get("NVDAModifierKeys", 6))
			keys &= ~_MODIFIER_EXTENDED_INSERT
			if not keys:
				keys = _MODIFIER_NUMPAD_INSERT
			os.makedirs(os.path.dirname(profileFile), exist_ok=True)
			with open(profileFile, "w", encoding="utf-8") as f:
				f.write(f"[keyboard]\n\tNVDAModifierKeys = {keys}\n")
			for trigger in _PROFILE_TRIGGERS:
				triggers[trigger] = _PROFILE_NAME
			config.conf.saveProfileTriggers()
			log.info(f"Total Commander add-on: created profile {_PROFILE_NAME!r} (NVDA keys {keys})")
		with open(marker, "w", encoding="utf-8") as f:
			f.write("The Total Commander add-on created or found its configuration profile.\n")
	except Exception:
		log.error("Total Commander add-on: could not create the configuration profile", exc_info=True)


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


class FileItem(IAccessible):
	"""A row in a file panel: TC gives the columns separated by tabs."""

	scriptCategory = CATEGORY

	def _get_row(self):
		return super()._get_name() or ""

	def _get_columns(self):
		return self.row.split("\t")

	def _get_isUpDir(self):
		return self.columns[0] == ".."

	def _get_name(self):
		first = self.columns[0]
		if first == "..":
			main = _mainWindow(self.windowHandle)
			target = _parentName(_panelPath(main, _panelIndex(self.windowHandle)))
			return f".. {target}" if target else ".."
		return first

	def _get_states(self):
		# TC's marked files come as MSAA "selected", which NVDA does not say on the focused row,
		# while every unmarked row gets "not selected". Marked is reported as checked instead.
		states = set(super()._get_states())
		marked = controlTypes.State.SELECTED in states
		states -= {controlTypes.State.SELECTED, controlTypes.State.SELECTABLE}
		if marked:
			states.add(controlTypes.State.CHECKED)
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
		key = (self.windowHandle, self.IAccessibleChildID, self.row)
		now = time.monotonic()
		# TC raises focus twice for the same row within a few milliseconds (after Tab, at start),
		# with a focus loss in between (measured 2026-11-26); say it once.
		if key == app._lastFocusKey and now - app._lastFocusTime < _DUPLICATE_FOCUS_SECONDS:
			return
		app._lastFocusKey = key
		app._lastFocusTime = now
		main = _mainWindow(self.windowHandle)
		panel = _panelIndex(self.windowHandle)
		path = _panelPath(main, panel)
		previous = app._lastPath.get(self.windowHandle)
		app._lastPath[self.windowHandle] = path
		# A new folder in the same panel: its path first. Entering a panel says only the row.
		if path and previous is not None and previous != path and app._lastList == self.windowHandle:
			speech.speakMessage(path)
		app._lastList = self.windowHandle
		super().reportFocus()

	@script(
		# Translators: input help for NVDA+up arrow in a file panel.
		description=_("Reports the whole row of the focused item and its position"),
		gestures=("kb(desktop):NVDA+upArrow", "kb(laptop):NVDA+l"),
	)
	def script_reportRow(self, gesture):
		values = [v for v in self.columns if v]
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
		columns = self.columns
		values = columns[1:]
		main = _mainWindow(self.windowHandle)
		titles = _headerTitles(main, _panelIndex(self.windowHandle))
		# The name column may hold the extension too, so titles are matched from the right.
		titles = titles[-len(values):] if values and len(titles) >= len(values) else [""] * len(values)
		if scriptHandler.getLastScriptRepeatCount() == 1:
			allTitles = [""] + titles
			lines = [f"{t}: {v}" if t else v for t, v in zip(allTitles, columns)]
			ui.browseableMessage("\n".join(lines), CATEGORY)
			return
		if number > len(values) or not values[number - 1]:
			# Translators: when there is nothing to report.
			ui.message(_("Not available"))
			return
		title = titles[number - 1]
		value = values[number - 1]
		ui.message(f"{title}: {value}" if title else value)


class AppModule(appModuleHandler.AppModule):

	scriptCategory = CATEGORY

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self._lastFocusKey = None
		self._lastFocusTime = 0.0
		self._lastPath = {}
		self._lastList = None
		_ensureInsertProfile()

	def chooseNVDAObjectOverlayClasses(self, obj, clsList):
		if (
			obj.windowClassName == _LIST_CLASS
			and isinstance(obj, IAccessible)
			and obj.role == controlTypes.Role.LISTITEM
			and _mainWindow(obj.windowHandle)
		):
			# Rows of the file panels have tab-separated columns; the folder tree (same class) does not.
			name = obj.IAccessibleObject.accName(obj.IAccessibleChildID) or ""
			if "\t" in name or name == "..":
				clsList.insert(0, FileItem)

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
		if not self._inMainWindow():
			# Elsewhere (dialogs, Lister) NVDA's own command.
			import globalCommands
			globalCommands.commands.script_reportStatusLine(gesture)
			return
		main, panel = _activePanel(api.getForegroundObject().windowHandle)
		text = _windowText(_tcGet(main, _GET_STATUS[panel])) if panel is not None else ""
		ui.message(text.strip() or _("Not available"))
