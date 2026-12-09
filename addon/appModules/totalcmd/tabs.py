# Total Commander add-on for NVDA: folder tabs of the panels.
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Measured 2026-12-06 (tests\faza3\47, 52): TC's tab header is a standard SysTabControl32, shown
# only when a panel has two or more tabs; the panel's path window is its child then. Ctrl+1 to
# Ctrl+9 and Alt+Shift+T are not TC's own keys. The tab menu (duplicate, rename, lock, save, load,
# recently closed) opens only with a right click on a tab; TC has a command for it but no key.
#
# What is said (author, 2026-12-07, the same in the JAWS script): a tab stands for a path, so the
# focused item is not said after tab actions. "Tab 2" (and "locked"); Alt+Shift+T "Tab 2 of 3" and
# the path; opening "Opened tab, 3 of 3"; closing "Tab 5 closed, Tab 4 of 4" and the path; a change
# in the other panel "Opened tab in the other panel". TC marks a locked tab with "*" before its name.

import ctypes

import addonHandler
import winUser
from NVDAObjects.IAccessible import getNVDAObjectFromEvent

from .tc import *  # noqa: F401,F403

addonHandler.initTranslation()

_TC_COMMAND = 0x400 + 51  # WM_USER+51: run a TC command by number (TOTALCMD.INC)
CM_ACTIVATE_TAB_FIRST = 5001  # cm_SrcActivateTab1; tab n is 5000 + n
CM_TABS_MENU = 3009  # cm_DirTabsShowMenu
_TCM_GETITEMCOUNT = 0x1304
_TCM_GETCURSEL = 0x130B
TAB_SETTLE_MS = 250  # after a tab key, before reading the tab header again


def tcCommand(mainHwnd, command):
	ctypes.windll.user32.PostMessageW(mainHwnd, _TC_COMMAND, command, 0)


def _tabControl(mainHwnd, panel):
	"""The panel's tab header, found as the parent of its path window; 0 with only one tab."""
	pathWindow = _tcGet(mainHwnd, _GET_PATH[panel]) if panel is not None else 0
	parent = winUser.getAncestor(pathWindow, winUser.GA_PARENT) if pathWindow else 0
	if parent and winUser.getClassName(parent) == "SysTabControl32" and winUser.isWindowVisible(parent):
		return parent
	return 0


def isTabLocked(mainHwnd, panel, index):
	"""Whether a tab (from 0) is locked: TC puts "*" before its name."""
	tab = _tabControl(mainHwnd, panel)
	if not tab:
		return False
	try:
		obj = getNVDAObjectFromEvent(tab, winUser.OBJID_CLIENT, 0)
		return (obj.IAccessibleObject.accName(index + 1) or "").lstrip().startswith("*")
	except Exception:
		return False


def panelTabs(mainHwnd, panel):
	"""(number of tabs, index of the active tab from 0, is the active tab locked) of a panel.
	Right after the second last tab is closed the header is still there, but empty: one tab then."""
	tab = _tabControl(mainHwnd, panel)
	if not tab:
		return 1, 0, False
	count = winUser.sendMessage(tab, _TCM_GETITEMCOUNT, 0, 0)
	current = winUser.sendMessage(tab, _TCM_GETCURSEL, 0, 0)
	if count < 1:
		return 1, 0, False
	current = max(current, 0)
	return count, current, isTabLocked(mainHwnd, panel, current)


def tabNumber(number, locked):
	# Translators: a folder tab after switching to it, e.g. "Tab 2".
	text = _("Tab {number}").format(number=number)
	return f"{text}, {lockedWord()}" if locked else text


def tabPosition(number, count, locked):
	# Translators: a folder tab and the number of tabs, e.g. "Tab 2 of 3".
	text = _("Tab {number} of {count}").format(number=number, count=count)
	return f"{text}, {lockedWord()}" if locked else text


def tabOpened(number, count, locked):
	# Translators: a folder tab just opened, e.g. "Opened tab, 3 of 3".
	text = _("Opened tab, {number} of {count}").format(number=number, count=count)
	return f"{text}, {lockedWord()}" if locked else text


def tabClosed(number):
	# Translators: a folder tab just closed, e.g. "Tab 5 closed".
	return _("Tab {number} closed").format(number=number)


def lockedWord():
	# Translators: said after a locked folder tab (TC marks it with "*").
	return _("locked")


def otherPanelChange(opened):
	if opened:
		# Translators: a folder tab was opened in the inactive panel (e.g. from the tab menu).
		return _("Opened tab in the other panel")
	# Translators: a folder tab was closed in the inactive panel.
	return _("Closed tab in the other panel")


__all__ = [
	"CM_ACTIVATE_TAB_FIRST", "CM_TABS_MENU", "TAB_SETTLE_MS", "isTabLocked", "otherPanelChange", "panelTabs", "tabClosed",
	"tabNumber", "tabOpened", "tabPosition", "tcCommand",
]
