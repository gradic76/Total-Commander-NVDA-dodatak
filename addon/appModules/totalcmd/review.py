# Total Commander add-on for NVDA: detailed review of TC's working windows in a virtual window
# (NVDA's browseable message): every character can be checked there by NVDA's own navigation
# (author's idea, 2026-11-28). First: Multi-Rename. The key is Alt+Shift+V for now (NVDA+Shift+V was taken);
# the JAWS script gets the same.
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.

import html

import addonHandler
import ui
import winUser
from NVDAObjects.IAccessible import getNVDAObjectFromEvent

from .tc import *  # noqa: F401,F403

addonHandler.initTranslation()

_MULTIRENAME_CLASS = "TMultiRename"


def _listRows(listHwnd):
	"""All rows of a TC list as TC gives them (MSAA names, columns separated by tabs)."""
	obj = getNVDAObjectFromEvent(listHwnd, winUser.OBJID_CLIENT, 0)
	if not obj:
		return []
	acc = obj.IAccessibleObject
	try:
		count = acc.accChildCount
	except Exception:
		return []
	rows = []
	for child in range(1, count + 1):
		try:
			rows.append(acc.accName(child) or "")
		except Exception:
			rows.append("")
	return rows


def _findList(root):
	for w in _childWindows(root):
		if winUser.getClassName(w) == _LIST_CLASS:
			return w
	return 0


def multiRenameReview(root):
	"""A table of the old and the new name of every file, in full (the screen shortens them),
	with the rows where the name changes marked."""
	listHwnd = _findList(root)
	if not listHwnd:
		return False
	rows = [r.split("\t") for r in _listRows(listHwnd)]
	title = winUser.getWindowText(root).strip()
	# Translators: column headers of the Multi-Rename review table.
	headers = (_("Old name"), _("New name"))
	cells = []
	changed = 0
	for columns in rows:
		old = columns[0] if columns else ""
		new = columns[1] if len(columns) > 1 else ""
		if old != new:
			changed += 1
		cells.append(f"<tr><td>{html.escape(old)}</td><td>{html.escape(new)}</td></tr>")
	# Translators: the summary above the Multi-Rename review table.
	summary = _("{changed} of {total} names change").format(changed=changed, total=len(rows))
	body = (
		f"<h1>{html.escape(title)}</h1>"
		f"<p>{html.escape(summary)}</p>"
		f"<table border='1'><tr><th>{html.escape(headers[0])}</th><th>{html.escape(headers[1])}</th></tr>"
		+ "".join(cells) + "</table>"
	)
	ui.browseableMessage(body, title, isHtml=True)
	return True


def _syncRow(row):
	"""A result row as a dict: side (L, R, 2), code (EQ, UNEQ, UNKNOWN, "L to R", "R to L",
	OFF), name, and size and date on both sides; None for a folder row ("Glazba\\")."""
	if "|" not in row:
		return None
	left, right = row.split("|", 1)
	tokens = left.split()
	if len(tokens) < 2:
		return None
	side, rest = tokens[0], tokens[1:]
	if rest[:3] in (["L", "to", "R"], ["R", "to", "L"]):
		code, rest = " ".join(rest[:3]), rest[3:]
	else:
		code, rest = rest[0], rest[1:]
	r = right.split()
	result = {"side": side, "code": code, "name": "", "lsize": "", "ldate": "", "rsize": "", "rdate": ""}
	if len(rest) >= 3:
		result["name"] = " ".join(rest[:-3])
		result["lsize"], result["ldate"] = rest[-3], f"{rest[-2]} {rest[-1]}"
	if len(r) >= 3:
		result["rdate"], result["rsize"] = f"{r[0]} {r[1]}", r[2]
		result["name"] = result["name"] or " ".join(r[3:])
	return result


def _sideNames(root):
	"""Names for the two sides: the last part of each folder path ("Laptop", "Backup"); with the
	drive letter added when both are the same; "left"/"right" when even that does not tell them
	apart (author's proposal, 2026-11-29). Also the full paths."""
	from .compare import _editText
	edits = []
	for w in _allWindowsOf(root):
		if winUser.getClassName(w) == "Edit" and winUser.isWindowVisible(w):
			parent = winUser.getAncestor(w, winUser.GA_PARENT)
			if winUser.getClassName(parent) != "LCLComboBox":
				edits.append(w)
	edits.sort(key=_leftEdge)
	paths = [_editText(e).strip() for e in edits[:2]]
	if len(paths) < 2:
		# Translators: the left and right side of Synchronize dirs, when no folder name tells them apart.
		return _("left"), _("right"), "", ""
	names = [p.rstrip("\\/").replace("/", "\\").rsplit("\\", 1)[-1] for p in paths]
	if names[0].lower() == names[1].lower():
		drives = [p[:2] if len(p) > 1 and p[1] == ":" else "" for p in paths]
		if drives[0] and drives[1] and drives[0].lower() != drives[1].lower():
			names = [f"{names[0]} ({drives[0].upper()})", f"{names[1]} ({drives[1].upper()})"]
		else:
			names = [_("left"), _("right")]
	return names[0], names[1], paths[0], paths[1]


def _allWindowsOf(hwnd):
	result = []
	for child in _childWindows(hwnd):
		result.append(child)
		result.extend(_allWindowsOf(child))
	return result


def _leftEdge(hwnd):
	import ctypes
	from ctypes import wintypes
	r = wintypes.RECT()
	ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(r))
	return r.left


def _statusNumbers(status):
	"""TC's status line, by its numbers in their fixed order: found (shown/all), equal
	(shown/all), different, only left, only right. The words are TC's, in its language."""
	import re
	numbers = [(int(a.replace(".", "")), int(b.replace(".", "")) if b else None)
		for a, b in re.findall(r"(\d[\d.]*)(?:/(\d[\d.]*))?", status)]
	return numbers


def _table(headers, rows):
	return (
		"<table border='1'><tr>" + "".join(f"<th>{html.escape(h)}</th>" for h in headers) + "</tr>"
		+ "".join("<tr>" + "".join(f"<td>{html.escape(c or _nvdaBlank())}</td>" for c in row) + "</tr>" for row in rows)
		+ "</table>"
	)


def syncReview(root):
	"""The result of Synchronize dirs sorted by what differs (author's layout, 2026-11-29): a
	heading, the counts line by line, then a table per kind of difference."""
	from .sync import syncStatus
	listHwnd = _findList(root)
	if not listHwnd:
		return False
	left, right, leftPath, rightPath = _sideNames(root)
	# Translators: the copy direction by side, as TC's dialog names the directions (author, 2026-11-29).
	toRight, toLeft = _("Left to right"), _("Right to left")
	byDate, byContent, oneSide, equal, skipped = [], [], [], [], []
	folder = ""
	for raw in _listRows(listHwnd):
		row = _syncRow(raw.replace("\t", " "))
		if row is None:
			folder = raw.strip().rstrip("\\")
			continue
		place = f"{folder}\\{row['name']}" if folder else row["name"]
		code, side = row["code"], row["side"]
		if code == "OFF":
			skipped.append((place,))
		elif side in ("L", "R"):
			only = left if side == "L" else right
			# Translators: the copy direction in the review, e.g. "from Laptop to Backup".
			direction = _("from {source} to {target}").format(
				source=only, target=right if side == "L" else left)
			oneSide.append((place, only, direction, toRight if side == "L" else toLeft))
		elif code == "EQ":
			equal.append((place,))
		elif code in ("L to R", "R to L"):
			newer, older = (left, right) if code == "L to R" else (right, left)
			byDate.append((place, newer, _("from {source} to {target}").format(source=newer, target=older),
				toRight if code == "L to R" else toLeft))
		else:
			# UNEQ (or not compared yet): the same date, different content or size; no direction.
			byContent.append((place, row["lsize"], row["rsize"]))
	numbers = _statusNumbers(syncStatus(root))
	lines = []
	if leftPath:
		# Translators: the full paths of the two sides, at the top of the review.
		lines.append(_("Left: {path}").format(path=leftPath))
		lines.append(_("Right: {path}").format(path=rightPath))
	if len(numbers) >= 5:
		equalAll = numbers[1][1] if numbers[1][1] is not None else numbers[1][0]
		different, onlyLeft, onlyRight = numbers[2][0], numbers[3][0], numbers[4][0]
		# Translators: the review's count lines; {side} is the folder name of a side.
		lines.append(_("Files in {side}: {count}").format(side=left, count=equalAll + different + onlyLeft))
		lines.append(_("Files in {side}: {count}").format(side=right, count=equalAll + different + onlyRight))
		lines.append(_("Differences found: {count}").format(count=different + onlyLeft + onlyRight))
		lines.append(_("Only in {side}: {count}").format(side=left, count=onlyLeft))
		lines.append(_("Only in {side}: {count}").format(side=right, count=onlyRight))
		if numbers[1][1] is not None and numbers[1][0] < numbers[1][1]:
			# Translators: when TC's Show equal button is off.
			lines.append(_("Equal files not shown: {count}").format(count=numbers[1][1] - numbers[1][0]))
	# Translators: the main heading of the Synchronize dirs review.
	body = f"<h1>{html.escape(_('Comparison result'))}</h1>"
	body += "".join(f"<p>{html.escape(line)}</p>" for line in lines)
	# Translators: column headers of the review tables.
	place, newerH, copyH, directionH = _("Location"), _("Newer in"), _("Copy"), _("Direction")
	sections = (
		# Translators: review section: files on both sides with different dates.
		(_("Date and time"), (place, newerH, copyH, directionH), byDate),
		# Translators: review section: same date, different content or size; no direction.
		(_("Content (same date, direction not set)"), (place, _("Size in {side}").format(side=left),
			_("Size in {side}").format(side=right)), byContent),
		# Translators: review section: files on one side only.
		(_("Only on one side"), (place, _("Only in"), copyH, directionH), oneSide),
		# Translators: review section: rows switched off with the space bar.
		(_("Skipped"), (place,), skipped),
		# Translators: review section: equal files (when TC shows them).
		(_("Equal"), (place,), equal),
	)
	for heading, headers, rows in sections:
		if rows:
			body += f"<h2>{html.escape(heading)} ({len(rows)})</h2>" + _table(headers, rows)
	ui.browseableMessage(body, winUser.getWindowText(root).strip(), isHtml=True)
	return True


def reviewWindow(root):
	"""Opens the review for TC's window, if it has one; False otherwise."""
	cls = winUser.getClassName(root)
	if cls == _MULTIRENAME_CLASS:
		return multiRenameReview(root)
	if cls == "TCmpForm":
		return syncReview(root)
	return False


__all__ = ["reviewWindow"]
