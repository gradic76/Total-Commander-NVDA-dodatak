# Total Commander add-on for NVDA: the history window (THistoryForm): the list of tabs
# (Ctrl+Shift+A) and the folder history (Alt+Down Arrow).
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Measured 2026-12-08/09 (JAWS project docs\stanje.md; here tests\faza3\55): TC draws the items
# itself; the current item is the window's MSAA name (its caption stays "PathSelForm"). TC reports
# a new item as a name change, so two equal items one after the other are silent. In NVDA's display
# model the highlighted line has a background of its own, and the parts of the list are separated
# by a wider gap between lines (39 instead of 26 pixels at 100 %). The list of tabs: open tabs,
# then TC's caption "Recently closed tabs" as a line of its own and the closed tabs. The folder
# history: the most visited folders with the number of visits at the end of the line, then the
# recent ones.
#
# What is said (author, 2026-12-08, as in the JAWS script): "Tabs" or "Folder history" on opening,
# by the key; on every arrow the item, also when it is the same as the one before; in the list of
# tabs its position in its part ("lijevo, 2 of 4"), and the name of a part on entering it; in the
# folder history no position (only some lines are visible), the number of visits of the most
# visited folders, and the part's name on entering it.

import re

import addonHandler
import textInfos
from NVDAObjects.window import Window
from displayModel import DisplayModelTextInfo

from .tc import *  # noqa: F401,F403

addonHandler.initTranslation()

TABS, FOLDERS = "tabs", "folders"
_VISITS = re.compile(r"\s(\d+)\s*$")


class _Formats(dict):
	def __missing__(self, key):
		return False


def _lines(hwnd, redraw=False):
	"""[(top, text, background)] of the window's painted lines, top to bottom, without repeats.
	TC repaints only the two lines that change on an arrow, and the display model then holds only
	those (measured 2026-12-09): the whole window is drawn again first."""
	if redraw:
		_user32.RedrawWindow(hwnd, None, None, _RDW_INVALIDATE | _RDW_UPDATENOW | _RDW_ALLCHILDREN)
	formats = _Formats(reportColor=True)
	result = []
	seen = set()
	try:
		obj = Window(windowHandle=hwnd)  # kept alive: the TextInfo holds a weak reference
		info = DisplayModelTextInfo(obj, textInfos.POSITION_FIRST)
		for _i in range(200):
			line = info.copy()
			line.expand(textInfos.UNIT_LINE)
			raw = line.text.rstrip("\r\n")
			text = " ".join(raw.split())
			background = None
			for item in line.getTextWithFields(formats):
				if isinstance(item, textInfos.FieldCommand) and item.command == "formatChange":
					background = background or str(item.field.get("background-color"))
			try:
				top = line.boundingRects[0].top
			except Exception:
				top = len(result)
			if text and (top, text) not in seen:
				seen.add((top, text))
				result.append((top, text, background, raw))
			if not info.move(textInfos.UNIT_LINE, 1):
				break
	except Exception:
		return []
	return result


def _parts(lines):
	"""The lines split where the gap between two lines is clearly wider than the usual one."""
	if not lines:
		return []
	gaps = [b[0] - a[0] for a, b in zip(lines, lines[1:]) if b[0] > a[0]]
	usual = min(gaps) if gaps else 0
	parts = [[lines[0]]]
	for previous, line in zip(lines, lines[1:]):
		if usual and line[0] - previous[0] > usual * 1.3:
			parts.append([])
		parts[-1].append(line)
	return parts


def describe(hwnd, kind, item):
	"""(text, part) for the current item: the item with its position or visits, and the index of
	its part; None when the highlighted line is not painted yet."""
	lines = _lines(hwnd, redraw=True)
	backgrounds = [line[2] for line in lines]
	if len(set(backgrounds)) < 2:
		return None
	usual = max(set(backgrounds), key=backgrounds.count)
	if kind == FOLDERS:
		return _describeFolder(lines, usual, item)
	parts = _parts(lines)
	for partIndex, part in enumerate(parts):
		for line in part:
			if line[2] == usual:
				continue
			# On TC's caption line (closed tabs) the window's name is its caption: the line is said.
			item = item or line[1]
			if kind == TABS:
				# TC's caption of the closed tabs is the first line of its part; not counted.
				rows = part[1:] if partIndex > 0 else part
				if line in rows:
					# Translators: an item and its position in its part of the list, e.g. "lijevo, 2 of 4".
					return _("{item}, {number} of {count}").format(item=item, number=rows.index(line) + 1, count=len(rows)), partIndex
			return item, partIndex
	return None


def _visitsBlock(lines):
	"""How many lines from the top end with a number: the most visited folders with their visits
	(the display model loses the run of spaces before it, measured 2026-12-09). A recent folder
	whose name ends with a digit comes after a line without one, so it is not counted."""
	block = 0
	for line in lines:
		if not _VISITS.search(line[1]):
			break
		block += 1
	return block


def _describeFolder(lines, usual, item):
	block = _visitsBlock(lines)
	for index, line in enumerate(lines):
		if line[2] == usual:
			continue
		item = item or line[1]
		if index < block:
			return f"{item}, {_VISITS.search(line[1]).group(1)}", 0
		return item, 1
	return None


def partName(hwnd, kind, partIndex):
	"""The name said on entering a part: TC's caption of the closed tabs, or the add-on's words."""
	if kind == TABS:
		if partIndex == 0:
			# Translators: the list of tabs (Ctrl+Shift+A), its open tabs.
			return _("Tabs")
		parts = _parts(_lines(hwnd))
		return parts[partIndex][0][1] if partIndex < len(parts) else ""
	if kind == FOLDERS:
		if partIndex == 0:
			# Translators: the upper part of the folder history (Alt+Down Arrow).
			return _("Most visited")
		# Translators: the lower part of the folder history.
		return _("Recent")
	return ""


def title(kind):
	if kind == TABS:
		return _("Tabs")
	if kind == FOLDERS:
		# Translators: the folder history (Alt+Down Arrow), said on opening it.
		return _("Folder history")
	return ""


__all__ = ["FOLDERS", "TABS", "describe", "partName", "title"]
