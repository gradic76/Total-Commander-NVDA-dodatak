# Total Commander add-on for NVDA: compare by content (TFileCompForm).
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Measured 2026-11-26: four painted panes (left file, right file, and below them the current
# difference, left line above right), a status window with real text ("pronađeno je 2 razlika")
# and two edit fields with the paths, left first in the window. NVDA read the panes as one glued
# string ("1:Jedan2:Dva3:Tri"); the lines are in its display model. Rules from the JAWS script.

import ctypes
from ctypes import wintypes

import addonHandler
import api
import core
import speech
import ui
import winUser
from NVDAObjects.IAccessible import IAccessible

from .tc import *  # noqa: F401,F403

addonHandler.initTranslation()

_COMPARE_CLASS = "TFileCompForm"
_AFTER_KEY_MS = 300
_COMPARE_WATCH_MS = 400  # how often the current difference is checked
_MIN_PANE_WIDTH = 40  # the splitter between the panes is 5 pixels wide (100 %)


def _rect(hwnd):
	r = wintypes.RECT()
	ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(r))
	return r


def _descendants(hwnd):
	result = []
	for child in _childWindows(hwnd):
		result.append(child)
		result.extend(_descendants(child))
	return result


def _compareParts(hwnd):
	"""(panes left to right, the difference pane, the status window, path fields left to right)."""
	windows = [w for w in _descendants(hwnd) if winUser.isWindowVisible(w)]
	painted = [
		w for w in windows
		if winUser.getClassName(w) == "Window" and not winUser.getWindowText(w)
		and not _childWindows(w)
	]
	# The difference pane is the lowest of the painted panes; the file panes are the others,
	# without the narrow splitter between them (taken for the right pane before, measured
	# 2026-11-29; a pane has a scroll bar only when the file does not fit, so not that).
	painted.sort(key=lambda w: (_rect(w).top, _rect(w).left))
	diff = painted[-1] if len(painted) >= 3 else 0
	panes = sorted(
		[w for w in painted if w != diff and _rect(w).top < _rect(diff).top
			and _rect(w).right - _rect(w).left > _MIN_PANE_WIDTH],
		key=lambda w: _rect(w).left,
	)[:2] if diff else []
	status = next((w for w in windows if winUser.getClassName(w) == "Window" and winUser.getWindowText(w).strip()), 0)
	edits = sorted([w for w in windows if winUser.getClassName(w) == "Edit"], key=lambda w: _rect(w).left)
	return panes, diff, status, edits


def _editText(hwnd):
	"""The text of an edit field in TC's process: GetWindowText gives only captions across
	processes, WM_GETTEXT the content."""
	buf = ctypes.create_unicode_buffer(1024)
	result = ctypes.c_size_t(0)
	ctypes.windll.user32.SendMessageTimeoutW(
		wintypes.HWND(hwnd), 0x000D, wintypes.WPARAM(1024), wintypes.LPARAM(ctypes.addressof(buf)),
		0x2, 500, ctypes.byref(result),
	)
	return buf.value


def _compareRoot(hwnd):
	root = winUser.getAncestor(hwnd, winUser.GA_ROOT)
	return root if root and winUser.getClassName(root) == _COMPARE_CLASS else 0


def compareSummary(root):
	"""Left file, right file, the status line (JAWS script: on opening and on NVDA+B)."""
	_panes, _diff, status, edits = _compareParts(root)
	parts = [t for t in (_editText(e) for e in edits[:2]) if t]
	text = winUser.getWindowText(status).strip() if status else ""
	if text:
		parts.append(text)
	return ", ".join(parts)


def currentDifference(root):
	"""The current difference: the left line, then the right one; NVDA's "blank" for a side
	without the line."""
	_panes, diff, status, _edits = _compareParts(root)
	lines = _windowLines(diff, redraw=True) if diff else []
	# Without the status line: it repeated "pronađeno je 2 razlika" with every difference
	# (author, 2026-11-28); it is said on opening and on NVDA+B.
	return ", ".join(lines[:2] or [_nvdaBlank()])


class _GUITHREADINFO(ctypes.Structure):
	_fields_ = [("cbSize", wintypes.DWORD), ("flags", wintypes.DWORD), ("hwndActive", wintypes.HWND),
		("hwndFocus", wintypes.HWND), ("hwndCapture", wintypes.HWND), ("hwndMenuOwner", wintypes.HWND),
		("hwndMoveSize", wintypes.HWND), ("hwndCaret", wintypes.HWND), ("rcCaret", wintypes.RECT)]


def _hasCaret(hwnd):
	"""In Edit mode the pane has a caret (none outside it)."""
	tid = ctypes.windll.user32.GetWindowThreadProcessId(hwnd, None)
	gti = _GUITHREADINFO(cbSize=ctypes.sizeof(_GUITHREADINFO))
	return bool(ctypes.windll.user32.GetGUIThreadInfo(tid, ctypes.byref(gti))) and gti.hwndCaret == hwnd


class ComparePane(IAccessible):
	"""A pane of the comparison: its visible lines one by one instead of one glued string; in
	Edit mode only the line at the caret (author, 2026-11-29: the whole pane after Copy <- was
	noise, and the "0:" of the copied line was lost in it)."""

	def _get_name(self):
		if _hasCaret(self.windowHandle):
			# NVDA itself says the line at the caret there (measured: it was said twice).
			return ""
		lines = _windowLines(self.windowHandle, redraw=True)
		return ", ".join(lines) if lines else super().name

	# TC gives the pane's text glued together also as its value or description.
	def _get_value(self):
		return ""

	def _get_description(self):
		return ""


def isComparePane(obj):
	hwnd = obj.windowHandle
	return (
		bool(_compareRoot(hwnd)) and winUser.getClassName(hwnd) == "Window"
		and not winUser.getWindowText(hwnd) and not _childWindows(hwnd)
	)


__all__ = ["_COMPARE_WATCH_MS", "ComparePane", "compareSummary", "currentDifference", "isComparePane", "_COMPARE_CLASS", "_compareRoot"]
