# Total Commander add-on for NVDA: TC's own dialogs: questions, overwrite, progress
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


# --- TC's own dialogs: their texts are only painted, read from NVDA's display model ----------

_MESSAGE_CLASSES = ("TCheckMsgBox", "TExtMsgForm")  # questions such as the delete confirmation
_OVERWRITE_CLASS = "TOverWriteForm"
_PROGRESS_PREFIX = "TDLG2FILEACTION"  # copy, move, delete progress; also the Alt+F10 disk scan
_DIALOG_RETRY_MS = 200
_PROGRESS_INTERVAL_MS = 25000  # the periodic progress report (author, 2026-11-26)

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




_PACK_CLASS = "TDLGZIP"  # Alt+F5, pack files


class CompressionButton(IAccessible):
	"""The pack dialog's button that shows only the compression level ("0"); JAWS script:
	"Compression ratio 6 button" (2026-11-16)."""

	def _get_name(self):
		level = (super()._get_name() or "").strip()
		# Translators: the pack dialog's button that shows only a digit, the compression level.
		return _("Compression ratio {level}").format(level=level)


__all__ = ["CompressionButton", "_PACK_CLASS", "_DIALOG_RETRY_MS", "_MESSAGE_CLASSES", "_OVERWRITE_CLASS", "_PROGRESS_INTERVAL_MS", "_PROGRESS_PREFIX", "_dialogIntro", "_messageQuestion", "_overwriteGroups", "_overwriteSummary", "_progressParts", "_progressSummary", "_progressTick"]
