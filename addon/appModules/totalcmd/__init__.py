# Total Commander add-on for NVDA: app module for TOTALCMD.EXE and TOTALCMD64.EXE (NVDA maps totalcmd64 to this name)
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.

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

from .tc import *  # noqa: F401,F403
from .panel import *  # noqa: F401,F403
from .tree import *  # noqa: F401,F403
from .drives import *  # noqa: F401,F403
from .dialogs import *  # noqa: F401,F403
from .lister import *  # noqa: F401,F403
from .compare import *  # noqa: F401,F403
from .sync import *  # noqa: F401,F403
from .labels import *  # noqa: F401,F403
from .review import *  # noqa: F401,F403
from .sysinfo import *  # noqa: F401,F403
from .tabs import *  # noqa: F401,F403
from .cmdselect import *  # noqa: F401,F403
from .buttonbar import *  # noqa: F401,F403
from .history import describe as describeHistory, partName as historyPartName, title as historyTitle
from .history import FOLDERS as HISTORY_FOLDERS, TABS as HISTORY_TABS


class MainWindow(IAccessible):
	"""TC's main window: its long title is said once, short, on entering (event_foreground), not
	again as the ancestor of the panel (measured 2026-11-28)."""

	def _get_isPresentableFocusAncestor(self):
		return False

	def reportFocus(self):
		# After some dialogs (F7) the focus rests on the main window itself for a moment; its short
		# name was already said by event_foreground.
		pass


class QuickSearchWindow(IAccessible):
	"""The quick search window and the pane inside it: the title is TC's internal "QUICKSEARCH",
	which NVDA said as the field's ancestor ("Quick Search", author 2026-12-09), and the empty pane
	then came as "pane"; neither is said, the field itself is named."""

	def _get_isPresentableFocusAncestor(self):
		return False

	def _get_name(self):
		return ""

	def event_foreground(self):
		pass

	def reportFocus(self):
		pass


_HISTORY_CLASS = "THistoryForm"  # folder history (Alt+Down) and the list of tabs


class HistoryList(IAccessible):
	"""TC's history window, the list of tabs or the folder history: its title is TC's internal
	"PathSelForm" and its role a pane (measured 2026-12-06). Named by the key that opened it, and
	every arrow says the item (see history.py)."""

	_HISTORY_RETRY_MS = 100
	_HISTORY_RETRIES = 5

	def _get_name(self):
		# TC reports the chosen item as the window's new name; the caption is replaced.
		name = super()._get_name() or ""
		if name == winUser.getWindowText(self.windowHandle):
			return historyTitle(self.appModule._historyKind)
		return name

	def _get_role(self):
		return controlTypes.Role.LIST

	def event_nameChange(self):
		# Said on the key instead: TC does not report an item equal to the one before.
		pass

	@script(gestures=(
		"kb:upArrow", "kb:downArrow", "kb:home", "kb:end", "kb:pageUp", "kb:pageDown",
	))
	def script_moveInHistory(self, gesture):
		gesture.send()
		core.callLater(self._HISTORY_RETRY_MS, self._reportHistoryItem, 0)

	def _reportHistoryItem(self, tries):
		app = self.appModule
		item = super()._get_name() or ""
		if item == winUser.getWindowText(self.windowHandle):
			item = ""
		described = describeHistory(self.windowHandle, app._historyKind, item)
		if described is None and tries < self._HISTORY_RETRIES:
			# The highlighted line is not painted yet (JAWS script: up to five tenths).
			core.callLater(self._HISTORY_RETRY_MS, self._reportHistoryItem, tries + 1)
			return
		text, part = described if described else (item, app._historyPart)
		if part != app._historyPart:
			name = historyPartName(self.windowHandle, app._historyKind, part)
			# On TC's caption line the caption is the item itself: said once.
			if name and name != text:
				text = f"{name}, {text}"
			app._historyPart = part
		if text:
			ui.message(text)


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
		# Folder tabs: the last known (count, active tab, locked) of each panel, and whether a tab
		# key is being handled now.
		self._tabMemory = {}
		self._tabBusy = False
		self._tabSayPath = False
		# The history window: which list the last key opened, and the part of it last said.
		self._historyKind = None
		self._historyPart = 0
		# The TC dialog whose painted question or summary was already said.
		self._announcedDialog = None
		# The progress window being reported periodically.
		self._progressWindow = None
		# The comparison being watched, and its current difference as last said.
		self._compareWindow = None
		self._compareDiff = ""
		# System information being watched, and the tab last read.
		self._sysInfoWindow = None
		self._sysInfoTab = None
		# The button bar last entered (its kind is said on entering).
		self._lastBar = None
		# The last window that came to the foreground (the short title is said on coming back).
		self._lastForeground = None
		# The colour box last read, and TC's painted word for its default item.
		self._colorBox = None
		self._colorDefaultWord = ""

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
		"""Space, or Insert on the last item (TC does not move): the item and its new state."""
		pending = self._pendingMark
		if not pending or pending["hwnd"] != listHwnd:
			return
		self._pendingMark = None
		text = markReport(pending)
		if text:
			ui.message(text)

	def chooseNVDAObjectOverlayClasses(self, obj, clsList):
		# Only the main window itself (its frame and pane), not its menu bar and menu items: those
		# went silent when every object of the window was silenced (author, 2026-11-28).
		if (
			obj.windowClassName == _MAIN_CLASS and isinstance(obj, IAccessible)
			and obj.IAccessibleChildID == 0 and obj.role in (controlTypes.Role.WINDOW, controlTypes.Role.PANE)
		):
			clsList.insert(0, MainWindow)
			return
		if (
			isinstance(obj, IAccessible) and obj.IAccessibleChildID == 0 and obj.windowClassName != "Edit"
			and obj.windowHandle and winUser.getClassName(winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT)) == "TQUICKSEARCH"
		):
			clsList.insert(0, QuickSearchWindow)
			return
		if obj.windowClassName == _HISTORY_CLASS and isinstance(obj, IAccessible) and obj.IAccessibleChildID == 0:
			clsList.insert(0, HistoryList)
			return
		if isCmdSelectItem(obj):
			clsList.insert(0, CmdSelectItem)
			return
		if isButtonBarItem(obj):
			clsList.insert(0, ButtonBarItem)
			return
		if isinstance(obj, IAccessible) and obj.role == controlTypes.Role.COMBOBOX and isColorBox(obj):
			clsList.insert(0, ColorBox)
		if isinstance(obj, IAccessible) and isColorItem(obj, self):
			clsList.insert(0, ColorItem)
			return
		if isBarButton(obj):
			clsList.insert(0, BarButton)
			return
		if isinstance(obj, IAccessible) and isMultiRenameRow(obj):
			clsList.insert(0, MultiRenameRow)
			return
		if (
			isinstance(obj, IAccessible)
			and obj.role in (controlTypes.Role.BUTTON, controlTypes.Role.EDITABLETEXT, controlTypes.Role.COMBOBOX, controlTypes.Role.CHECKBOX)
			and controlLabel(obj)
		):
			clsList.insert(0, LabelledControl)
			return
		if obj.windowClassName == _LISTER_CLASS:
			clsList.insert(0, ListerText)
			return
		if (
			isinstance(obj, IAccessible) and obj.windowClassName == _LIST_CLASS
			and obj.role == controlTypes.Role.LISTITEM
			and winUser.getClassName(winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT)) == _SYNC_CLASS
		):
			clsList.insert(0, SyncItem)
			return
		if isinstance(obj, IAccessible) and obj.windowClassName == "Window" and isComparePane(obj):
			clsList.insert(0, ComparePane)
			return
		if (
			isinstance(obj, IAccessible) and obj.role == controlTypes.Role.BUTTON
			and obj.windowClassName == "Button"
			and winUser.getWindowText(obj.windowHandle).strip().isdigit()
			and winUser.getClassName(winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT)) == _PACK_CLASS
		):
			clsList.insert(0, CompressionButton)
			return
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
			"kb:control+f5", "kb:control+f6", "kb:control+f7", "kb:control+q",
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

	@script(
		# Translators: input help for Ctrl+Shift+L, E, N, R, D and S in Synchronize dirs.
		description=_("In Synchronize dirs, switches a Show button as Total Commander does and says it with the status line"),
		gestures=[f"kb:control+shift+{k}" for k in "lenrds"],
	)
	def script_syncShow(self, gesture):
		fg = api.getForegroundObject()
		gesture.send()
		if not fg or fg.windowClassName != _SYNC_CLASS:
			return
		message = syncShowMessage(gesture.mainKeyName)
		hwnd = fg.windowHandle

		def report():
			# The button's state is only painted; the status line's hidden count tells it.
			ui.message(", ".join(p for p in (message, syncStatus(hwnd)) if p))
		core.callLater(_VIEW_MESSAGE_DELAY_MS * 2, report)

	@script(gestures=("kb:f2", "kb:control+r"))
	def script_reread(self, gesture):
		focus = api.getFocusObject()
		if isinstance(focus, ListerText):
			# App module scripts come before the focused object's: Lister's own F2.
			focus.script_reload(gesture)
			return
		inMain = self._inMainWindow() and isinstance(api.getFocusObject(), (FileItem, TreeItem))
		gesture.send()
		if inMain:
			# Rereading the panel: a sound, and the panel's repeated item stays quiet (JAWS script).
			_sound("reread")
			self._viewQuietUntil = time.monotonic() + _VIEW_QUIET_SECONDS

	@script(
		# Translators: input help for NVDA+Shift+V.
		description=_("In Multi-Rename, Synchronize dirs, Compare by content and System information, shows everything in a virtual window for detailed review"),
		# NVDA+Shift+V turned out to be taken (formatting information, author 2026-11-28); for now ours.
		gesture="kb:alt+shift+v",
	)
	def script_review(self, gesture):
		fg = api.getForegroundObject()
		if not fg or not reviewWindow(fg.windowHandle):
			# Translators: NVDA+Shift+V where there is nothing to review.
			ui.message(_("Not available"))

	def _inMainWindow(self):
		fg = api.getForegroundObject()
		return fg is not None and fg.windowClassName == _MAIN_CLASS

	@script(
		# Translators: input help for Alt+Shift+P.
		description=_("Reports the active panel and its path; pressed twice, copies the path to the clipboard"),
		gesture="kb:alt+shift+p",
	)
	def script_reportPath(self, gesture):
		# One command for the active panel and its path (author, 2026-12-06; Alt+Shift+A, which
		# said only the panel, is gone). The side comes from TC's interface as a number, so it
		# does not depend on the language of TC's interface; the words are the add-on's.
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
			return
		# Translators: the active panel in Alt+Shift+P, before its path.
		side = (_("Left panel"), _("Right panel"))[panel]
		ui.message(f"{side}, {path}")

	@script(
		# Translators: input help for Ctrl+1 to Ctrl+9 in Total Commander's main window.
		description=_("Switches to the folder tab with that number in the active panel"),
		gestures=[f"kb:control+{n}" for n in range(1, 10)],
	)
	def script_activateTab(self, gesture):
		# TC has commands for this but no keys (author, 2026-12-06: Ctrl+number, as in browsers;
		# free in TC, NVDA and JAWS). TC's settings are not touched: the command is sent directly.
		if not self._inMainWindow():
			gesture.send()
			return
		number = int(gesture.mainKeyName)
		main, panel = _activePanel(api.getForegroundObject().windowHandle)
		count, current, locked = panelTabs(main, panel)
		if panel is None or number > count:
			ui.message(_("Not available"))
			return
		if scriptHandler.getLastScriptRepeatCount() == 1:
			# Pressed twice: the first press said the tab, the second adds its whole path (the
			# number was said twice, author 2026-12-09). When the first press is still being
			# reported, the path is added to that report.
			if self._tabBusy:
				self._tabSayPath = True
				return
			ui.message(_panelPath(main, panel) or _("Not available"))
			return
		if number - 1 == current:
			ui.message(tabNumber(number, locked))
			return
		self._tabAction(main, panel, lambda: tcCommand(main, CM_ACTIVATE_TAB_FIRST + number - 1))

	@script(
		# Translators: input help for Ctrl+Tab and Ctrl+Shift+Tab in Total Commander's main window.
		description=_("Switches to the next or previous folder tab, as Total Commander does, and says its number"),
		gestures=("kb:control+tab", "kb:control+shift+tab"),
	)
	def script_switchTab(self, gesture):
		if not self._inMainWindow():
			gesture.send()
			return
		main, panel = _activePanel(api.getForegroundObject().windowHandle)
		if panel is None or panelTabs(main, panel)[0] < 2:
			gesture.send()
			return
		self._tabAction(main, panel, gesture.send)

	@script(
		# Translators: input help for Ctrl+T, Ctrl+Up Arrow and Ctrl+W in Total Commander's main window.
		description=_("Opens or closes a folder tab, as Total Commander does, and says which one"),
		gestures=("kb:control+t", "kb:control+upArrow", "kb:control+w"),
	)
	def script_openCloseTab(self, gesture):
		if not self._inMainWindow():
			gesture.send()
			return
		main, panel = _activePanel(api.getForegroundObject().windowHandle)
		if panel is None:
			gesture.send()
			return
		self._tabAction(main, panel, gesture.send)

	def _tabAction(self, main, panel, action):
		"""Runs a tab key or command, keeps the panel quiet (a tab stands for a path: the item is
		not said, author 2026-12-07) and says what happened to the tabs."""
		before = panelTabs(main, panel)
		self._tabBusy = True
		self._viewQuietUntil = time.monotonic() + _VIEW_QUIET_SECONDS
		action()
		core.callLater(TAB_SETTLE_MS, self._tabReport, main, panel, before)

	def _tabReport(self, main, panel, before):
		self._tabBusy = False
		sayPath, self._tabSayPath = self._tabSayPath, False
		if api.getForegroundObject().windowHandle != main:
			# Another window came up (e.g. Ctrl+Tab set to open the list of tabs): it speaks itself.
			self._rememberTabs(main)
			return
		text = self._tabChange(main, panel, before, panelTabs(main, panel))
		self._rememberTabs(main)
		if text and sayPath:
			text = f"{text}, {_panelPath(main, panel)}"
		if text:
			ui.message(text)

	def _tabChange(self, main, panel, before, after):
		"""What is said for a change of the tabs of the active panel; "" when nothing changed."""
		(oldCount, oldCurrent, _oldLocked), (count, current, locked) = before, after
		if count > oldCount:
			# In the foreground the new tab is the active one; in the background (Ctrl+Up) TC puts
			# it at the end. Its own lock, not the active tab's (measured 2026-12-09).
			number = current + 1 if current != oldCurrent else count
			return tabOpened(number, count, isTabLocked(main, panel, number - 1))
		if count < oldCount:
			return f"{tabClosed(oldCurrent + 1)}, {tabPosition(current + 1, count, locked)}, {_panelPath(main, panel)}"
		if current != oldCurrent:
			return tabNumber(current + 1, locked)
		return ""

	def _rememberTabs(self, main):
		self._tabMemory = {(main, p): panelTabs(main, p) for p in (0, 1)}

	def _checkTabs(self, main):
		"""When the focus comes back to a panel: tabs opened or closed meanwhile, from the tab
		menu or in the other panel (JAWS script, 2026-12-07)."""
		if self._tabBusy or not _user32.IsWindow(main):
			return
		_main, active = _activePanel(main)
		texts = []
		for p in (0, 1):
			old = self._tabMemory.get((main, p))
			new = panelTabs(main, p)
			if old is None or old[0] == new[0]:
				continue
			if p == active:
				texts.append(self._tabChange(main, p, old, new))
			else:
				texts.append(otherPanelChange(new[0] > old[0]))
		self._rememberTabs(main)
		text = ", ".join(t for t in texts if t)
		if text:
			ui.message(text)

	@script(gestures=("kb:control+shift+a", "kb:alt+downArrow"))
	def script_openHistory(self, gesture):
		# TC's own keys for the list of tabs and the folder history: the key names the list
		# (author, 2026-12-08), since the window's caption is TC's internal "PathSelForm".
		if self._inMainWindow():
			self._historyKind = HISTORY_TABS if gesture.mainKeyName == "a" else HISTORY_FOLDERS
			self._historyPart = 0
		gesture.send()

	@script(
		# Translators: input help for Alt+Shift+T in Total Commander's main window.
		description=_("Says the folder tab of the active panel and its path; pressed twice, opens the menu of the folder tabs"),
		gesture="kb:alt+shift+t",
	)
	def script_tabsMenu(self, gesture):
		# TC opens the tab menu only with a right click on a tab (author, 2026-12-06/07).
		if not self._inMainWindow():
			gesture.send()
			return
		main, panel = _activePanel(api.getForegroundObject().windowHandle)
		if panel is None:
			ui.message(_("Not available"))
			return
		count, current, locked = panelTabs(main, panel)
		if scriptHandler.getLastScriptRepeatCount() == 1:
			# With one tab TC has neither the tab header nor its menu.
			if count < 2:
				ui.message(_("Not available"))
				return
			tcCommand(main, CM_TABS_MENU)
			return
		ui.message(f"{tabPosition(current + 1, count, locked)}, {_panelPath(main, panel)}")

	@script(
		# Translators: input help for NVDA+End in Total Commander's main window.
		description=_("Reports the status bar of the active panel"),
		gestures=("kb(desktop):NVDA+end", "kb(laptop):NVDA+shift+end"),
	)
	def script_reportStatusBar(self, gesture):
		focus = api.getFocusObject()
		if isinstance(focus, ListerText):
			# App module scripts come before the focused object's, so Lister's own is called here.
			focus.script_position(gesture)
			return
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

	@script(
		# Translators: input help for NVDA+Shift+End in Total Commander's main window.
		description=_("Reports the status bar and the free space of the other panel, e.g. to check the target before copying"),
		gesture="kb(desktop):NVDA+shift+end",
	)
	def script_reportOtherStatusBar(self, gesture):
		# Like JAWS Shift+Insert+Page Down (author, 2026-12-10). In the laptop layout NVDA+Shift+End is
		# the status bar of the active panel, so there the command has no key of its own: the user
		# assigns one in Input gestures.
		if not self._inMainWindow():
			gesture.send()
			return
		main, panel = _activePanel(api.getForegroundObject().windowHandle)
		if panel is None:
			ui.message(_("Not available"))
			return
		other = 1 - panel
		status = _statusText(main, other)
		free = _windowText(_tcGet(main, _GET_FREE[other])).strip()
		if not status and not free:
			ui.message(_("Not available"))
			return
		# Translators: the inactive panel before its status line and free space.
		side = (_("Left panel"), _("Right panel"))[other]
		ui.message(", ".join(part for part in (side, status, free) if part))

	# --- TC's own dialogs (phase 2) -------------------------------------------------------

	def event_gainFocus(self, obj, nextHandler):
		if not isinstance(obj, BarButton):
			self._lastBar = None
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
			self._historyKind = None
			# Tabs opened or closed meanwhile (tab menu, the other panel), said on coming back.
			core.callLater(TAB_SETTLE_MS, self._checkTabs, root)
		if cls.startswith(_PROGRESS_PREFIX) and self._progressWindow != root:
			self._progressWindow = root
			core.callLater(_PROGRESS_INTERVAL_MS, self._progressReport, root)
		if cls == _COMPARE_CLASS and self._compareWindow != root:
			# Opening: the two files and the status line; then the current difference is watched.
			self._compareWindow = root
			self._compareDiff = currentDifference(root)
			summary = compareSummary(root)
			if summary:
				speech.speakMessage(summary)
			core.callLater(_COMPARE_WATCH_MS, self._watchCompare, root)
		if cls == _SYSINFO_CLASS and self._sysInfoWindow != root:
			# Opening: the selected tab is read after the focused button; then a new tab is read
			# whenever it changes (Ctrl+Tab, arrows on the tabs), like NVDA's dialog text.
			self._sysInfoWindow = root
			self._sysInfoTab = None
			core.callLater(_SYSINFO_WATCH_MS, self._watchSysInfo, root)
		nextHandler()

	def _watchSysInfo(self, hwnd):
		"""System information: the data are only painted and Tab never reaches them (measured
		2026-11-29); the selected tab's lines are said on opening and on every change of tab."""
		if self._sysInfoWindow != hwnd:
			return
		if not _user32.IsWindow(hwnd):
			self._sysInfoWindow = None
			return
		if api.getForegroundObject().windowHandle == hwnd:
			index, _name = sysInfoTab(hwnd)
			if index != self._sysInfoTab:
				self._sysInfoTab = index
				lines = sysInfoSpeech(hwnd)
				if lines:
					ui.message(". ".join(line.rstrip(".") for line in lines))
		core.callLater(_SYSINFO_WATCH_MS, self._watchSysInfo, hwnd)

	def _watchCompare(self, hwnd):
		"""While the comparison is in the foreground: a new current difference (Next difference,
		Previous difference, by key or button, in any language) is said: left line, right line,
		status (JAWS script)."""
		if self._compareWindow != hwnd:
			return
		if not _user32.IsWindow(hwnd):
			self._compareWindow = None
			return
		if api.getForegroundObject().windowHandle == hwnd:
			diff = currentDifference(hwnd)
			if diff != self._compareDiff:
				self._compareDiff = diff
				ui.message(diff)
		core.callLater(_COMPARE_WATCH_MS, self._watchCompare, hwnd)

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

	def event_foreground(self, obj, nextHandler):
		# The quick search window's title is TC's internal "QUICKSEARCH"; its field is named instead.
		if obj.windowClassName == "TQUICKSEARCH":
			return
		# The main window on entering TC and on returning from a dialog: only the program's name,
		# not "<user>^ - Total Commander (x64) 11.56 - <licensee>"; NVDA+T still reads the whole
		# title (JAWS script, author's decision 2026-11-18).
		previous = self._lastForeground
		self._lastForeground = obj.windowHandle
		if obj.windowClassName == _MAIN_CLASS and _PRODUCT_NAME in (obj.name or ""):
			# Only when coming from another window: opening the drive menu (Alt+F1) raised the
			# main window again and "Total Commander" was heard there too (2026-11-28).
			if previous != obj.windowHandle:
				speech.cancelSpeech()
				speech.speakMessage(_PRODUCT_NAME)
			return
		nextHandler()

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
		# All of TC's own dialogs: NVDA's command read only the title of most of them, because
		# their labels are painted (2026-11-26). The main window and Lister keep NVDA's command.
		if not fg or fg.appModule is not self or cls in (_MAIN_CLASS, _LISTER_CLASS):
			import globalCommands
			globalCommands.commands.script_speakForeground(gesture)
			return
		hwnd = fg.windowHandle
		if cls == _OVERWRITE_CLASS:
			groups = _overwriteGroups(hwnd)
			text = " ".join(f"{label} {path}, {details}." for label, path, details in groups)
		elif cls == _COMPARE_CLASS:
			text = compareSummary(hwnd)
		else:
			text = " ".join(_windowLines(hwnd, redraw=True))
		speech.speak([fg.name or "", text or _("Not available")])
