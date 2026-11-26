# Total Commander add-on for NVDA: Synchronize dirs (TCmpForm).
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# A result row (JAWS script, measured again 2026-11-26), separated by spaces:
# "<side> <code> <left name> <size> <date> <time> | <date> <time> <size> <right name>",
# side L, R or 2 (both), code EQ, UNEQ, UNKNOWN, "L to R", "R to L" or OFF; folders are rows
# like "Mapa A\". Said as "name, relation"; NVDA+Up Arrow reads the whole row.

import ctypes
from ctypes import wintypes

import addonHandler
import controlTypes
import speech
import winUser
from NVDAObjects.IAccessible import IAccessible
from scriptHandler import script

from .tc import *  # noqa: F401,F403

addonHandler.initTranslation()

_SYNC_CLASS = "TCmpForm"


def _relationWord(side, code):
	if code == "OFF":
		# Translators: Synchronize dirs: the row is switched off (the file is skipped).
		return _("skip")
	if side == "L":
		# Translators: Synchronize dirs: the file exists only on the left.
		return _("left only")
	if side == "R":
		# Translators: Synchronize dirs: the file exists only on the right.
		return _("right only")
	return {
		# Translators: Synchronize dirs: the two files are equal.
		"EQ": _("equal"),
		# Translators: Synchronize dirs: the two files differ.
		"UNEQ": _("different"),
		# Translators: Synchronize dirs: not compared by content yet.
		"UNKNOWN": _("not compared yet"),
		# Translators: Synchronize dirs: copy direction.
		"L to R": _("left to right"),
		# Translators: Synchronize dirs: copy direction.
		"R to L": _("right to left"),
	}.get(code, "")


def syncRowSpeech(row):
	"""'2 UNEQ razlika.txt 25 26.11.26 16:00:25 | 26.11.26 16:00:25 36 razlika.txt'
	-> 'razlika.txt, different'; rows without the "|" (folders) stay as they are."""
	if "|" not in row:
		return row
	left, right = row.split("|", 1)
	tokens = left.split()
	if len(tokens) < 2:
		return row
	side, rest = tokens[0], tokens[1:]
	if rest[:3] in (["L", "to", "R"], ["R", "to", "L"]):
		code, rest = " ".join(rest[:3]), rest[3:]
	else:
		code, rest = rest[0], rest[1:]
	if side == "R":
		name = " ".join(right.split()[3:])
	else:
		name = " ".join(rest[:-3]) if len(rest) > 3 else " ".join(rest)
	word = _relationWord(side, code)
	return f"{name}, {word}" if name and word else row


class SyncItem(IAccessible):
	"""A result row of Synchronize dirs."""

	scriptCategory = CATEGORY

	def _get_row(self):
		return super()._get_name() or ""

	def _get_name(self):
		return syncRowSpeech(self.row.replace("\t", " "))

	def _get_states(self):
		# The list's own selection marks only the focused row (JAWS script).
		return set(super()._get_states()) - {controlTypes.State.SELECTED, controlTypes.State.SELECTABLE}

	def reportFocus(self):
		# TC raises focus twice for the same row (measured 2026-11-26).
		if self.appModule._isDuplicateFocus((self.windowHandle, self.IAccessibleChildID, self.name)):
			return
		super().reportFocus()

	@script(gestures=("kb(desktop):NVDA+upArrow", "kb(laptop):NVDA+l"))
	def script_reportRow(self, gesture):
		speech.speakMessage(" ".join(self.row.split()))


def _rect(hwnd):
	r = wintypes.RECT()
	ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(r))
	return r


def syncStatus(form):
	"""The status line at the bottom: the lowest visible painted child window without children;
	TC shows the number of rows and, when Show hides files, the hidden count (JAWS script)."""
	found, foundTop = 0, None
	for child in _childWindows(form):
		if (
			winUser.getClassName(child) == "Window" and winUser.isWindowVisible(child)
			and not _childWindows(child)
		):
			top = _rect(child).top
			if foundTop is None or top > foundTop:
				found, foundTop = child, top
	return " ".join(_windowLines(found, redraw=True)) if found else ""


def syncShowMessage(key):
	"""TC switches the painted Show buttons with Ctrl+Shift and these letters (TC help)."""
	return {
		# Translators: Synchronize dirs, Ctrl+Shift+L: TC's Show button.
		"l": _("show left to right"),
		# Translators: Synchronize dirs, Ctrl+Shift+E.
		"e": _("show equal"),
		# Translators: Synchronize dirs, Ctrl+Shift+N.
		"n": _("show different"),
		# Translators: Synchronize dirs, Ctrl+Shift+R.
		"r": _("show right to left"),
		# Translators: Synchronize dirs, Ctrl+Shift+D.
		"d": _("show duplicates"),
		# Translators: Synchronize dirs, Ctrl+Shift+S.
		"s": _("show singles"),
	}.get(key, "")


__all__ = ["SyncItem", "syncRowSpeech", "syncShowMessage", "syncStatus", "_SYNC_CLASS"]
