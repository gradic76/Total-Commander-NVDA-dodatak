# Total Commander add-on for NVDA: folder tabs of the panels.
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Measured 2026-12-06 (tests\faza3\47, 52): TC's tab header is a standard SysTabControl32, shown
# only when a panel has two or more tabs; the panel's path window is its child then. Ctrl+1 to
# Ctrl+9 and Alt+Shift+T are not TC's own keys. The tab menu (duplicate, rename, lock, save, load,
# recently closed) opens only with a right click on a tab; TC has a command for it but no key.

import ctypes

import winUser

from .tc import *  # noqa: F401,F403

_TC_COMMAND = 0x400 + 51  # WM_USER+51: run a TC command by number (TOTALCMD.INC)
CM_ACTIVATE_TAB_FIRST = 5001  # cm_SrcActivateTab1; tab n is 5000 + n
CM_TABS_MENU = 3009  # cm_DirTabsShowMenu
_TCM_GETITEMCOUNT = 0x1304
_TCM_GETCURSEL = 0x130B


def tcCommand(mainHwnd, command):
	ctypes.windll.user32.PostMessageW(mainHwnd, _TC_COMMAND, command, 0)


def _tabControl(mainHwnd, panel):
	"""The panel's tab header, found as the parent of its path window; 0 with only one tab."""
	pathWindow = _tcGet(mainHwnd, _GET_PATH[panel]) if panel is not None else 0
	parent = winUser.getAncestor(pathWindow, winUser.GA_PARENT) if pathWindow else 0
	if parent and winUser.getClassName(parent) == "SysTabControl32" and winUser.isWindowVisible(parent):
		return parent
	return 0


def panelTabs(mainHwnd, panel):
	"""(number of tabs, index of the active tab from 0) of a panel."""
	tab = _tabControl(mainHwnd, panel)
	if not tab:
		return 1, 0
	return winUser.sendMessage(tab, _TCM_GETITEMCOUNT, 0, 0), winUser.sendMessage(tab, _TCM_GETCURSEL, 0, 0)


__all__ = ["CM_ACTIVATE_TAB_FIRST", "CM_TABS_MENU", "panelTabs", "tcCommand"]
