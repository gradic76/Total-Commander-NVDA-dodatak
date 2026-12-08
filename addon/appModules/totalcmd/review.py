# Total Commander add-on for NVDA: detailed review of TC's working windows in a virtual window
# (NVDA's browseable message): every character can be checked there by NVDA's own navigation
# (author's idea, 2026-11-28). First: Multi-Rename. The key is Alt+Shift+V (final, 2026-12-08; NVDA+Shift+V was taken);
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


def _isAsymmetric(root):
	"""The state of TC's Asymmetric check box, found by structure (tests\\faza3\\26): the topmost
	check box of the window (the default button cannot be the anchor: it loses its default style
	when the focus leaves it). None when not found."""
	import ctypes
	from ctypes import wintypes
	BS_TYPEMASK, BS_AUTOCHECKBOX, BM_GETCHECK = 0xF, 5, 0xF0
	candidates = []
	for w in _allWindowsOf(root):
		if (winUser.getClassName(w) == "Button" and winUser.isWindowVisible(w)
				and winUser.getWindowStyle(w) & BS_TYPEMASK == BS_AUTOCHECKBOX):
			r = wintypes.RECT()
			ctypes.windll.user32.GetWindowRect(w, ctypes.byref(r))
			candidates.append((r.top, r.left, w))
	if not candidates:
		return None
	return bool(winUser.sendMessage(min(candidates)[2], BM_GETCHECK, 0, 0))


def _byContent(root):
	"""The state of TC's "by content" check box, found by structure (tests\\faza3\\26): the check
	box with a ">>" button on its row, to its right (that button opens the compare functions by
	file type). None when not found."""
	import ctypes
	from ctypes import wintypes
	BS_TYPEMASK, BS_AUTOCHECKBOX, BM_GETCHECK = 0xF, 5, 0xF0

	def rect(hwnd):
		r = wintypes.RECT()
		ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(r))
		return r

	buttons = [w for w in _allWindowsOf(root)
		if winUser.getClassName(w) == "Button" and winUser.isWindowVisible(w)]
	boxes = [(w, rect(w)) for w in buttons if winUser.getWindowStyle(w) & BS_TYPEMASK == BS_AUTOCHECKBOX]
	arrows = [rect(w) for w in buttons if winUser.getWindowText(w).strip() == ">>"]
	# The nearest pair on one row: rows lie closer than a check box is high (Empty folders sits
	# just below the ">>" row), so half the height is the limit.
	pairs = []
	for box, b in boxes:
		height = max(b.bottom - b.top, 2)
		for a in arrows:
			if a.left >= b.left and abs(a.top - b.top) < height / 2:
				pairs.append((a.left - b.left, box))
	if not pairs:
		return None
	return bool(winUser.sendMessage(min(pairs)[1], BM_GETCHECK, 0, 0))


def _fileTime(folder, place):
	"""The file's modification time on disk, or None (not there, or not a local path: FTP)."""
	import os
	if not folder:
		return None
	try:
		return os.path.getmtime(os.path.join(folder, place))
	except (OSError, ValueError):
		return None


def _friendlyTime(timestamp):
	"""A date in words, e.g. "2. ožujka 2026. u 21:15" (author, 2026-11-29): Windows writes the
	month in the language of NVDA (in Croatian in the genitive, as after a day)."""
	import ctypes
	import datetime
	import languageHandler
	from ctypes import wintypes

	class SYSTEMTIME(ctypes.Structure):
		_fields_ = [(n, wintypes.WORD) for n in (
			"wYear", "wMonth", "wDayOfWeek", "wDay", "wHour", "wMinute", "wSecond", "wMilliseconds")]

	t = datetime.datetime.fromtimestamp(timestamp)
	st = SYSTEMTIME(t.year, t.month, 0, t.day, t.hour, t.minute, t.second, 0)
	# Translators: the date picture for Windows (d day, MMMM month name, yyyy year), e.g. "2 March 2026".
	picture = _("d MMMM yyyy")
	buf = ctypes.create_unicode_buffer(100)
	date = ""
	for name in (languageHandler.getLanguage().replace("_", "-"), None):
		if ctypes.windll.kernel32.GetDateFormatEx(name, 0, ctypes.byref(st), picture, buf, 100, None):
			date = buf.value
			break
	if not date:
		date = t.strftime("%d.%m.%Y.")
	# Translators: a date with the time of day, e.g. "2 March 2026 at 21:15".
	return _("{date} at {time}").format(date=date, time=f"{t:%H:%M}")


def _syncCells(row, leftPath, rightPath, place, left, right):
	"""The side cells and the newer side of a row, with only what tells the files apart (author,
	2026-11-29): different times, the times only; the same time, the sizes only; on one side
	only, its time."""
	lt, rt = _fileTime(leftPath, place), _fileTime(rightPath, place)

	def timeOf(ts, tcDate):
		return _friendlyTime(ts) if ts is not None else tcDate

	# Translators: a review cell: the file does not exist on that side.
	missing = _("no file")
	if not row["ldate"] or not row["rdate"]:
		if row["ldate"]:
			cells = (timeOf(lt, row["ldate"]), missing)
		else:
			cells = (missing, timeOf(rt, row["rdate"]))
		# Translators: a review cell: the file exists on one side only, e.g. "only in Laptop".
		return cells + (_("only in {side}").format(side=left if row["ldate"] else right),)
	if lt is not None and rt is not None:
		sameTime = abs(lt - rt) < 2
	else:
		sameTime = row["ldate"] == row["rdate"]
	if not sameTime:
		if lt is not None and rt is not None:
			newer = left if lt > rt else right
		else:
			newer = _("Not available")
		return timeOf(lt, row["ldate"]), timeOf(rt, row["rdate"]), newer
	# Translators: a review cell: both files have the same date and time.
	same = _("same date")
	if row["lsize"] != row["rsize"]:
		# Translators: a file size in the review, e.g. "33.000 bytes" (the number as TC writes it).
		return _("{size} bytes").format(size=row["lsize"]), _("{size} bytes").format(size=row["rsize"]), same
	return timeOf(lt, row["ldate"]), timeOf(rt, row["rdate"]), same


def syncReview(root):
	"""The result of Synchronize dirs sorted by what differs (author's layout, 2026-11-29): a
	heading, the counts line by line, then a table per kind of difference."""
	from .sync import syncStatus
	listHwnd = _findList(root)
	if not listHwnd:
		return False
	left, right, leftPath, rightPath = _sideNames(root)
	# Rows by what TC will do with them (the code in the row, changed by the space bar):
	# "L to R", "R to L", "DEL" (on the side the file is on), "OFF" (skipped), "UNEQ" (no
	# action: same date, different content), "EQ" (measured, tests\faza3\20-24).
	actions = {key: [] for key in ("L to R", "R to L", "DEL R", "DEL L", "OFF", "UNEQ", "EQ")}
	folder = ""
	for raw in _listRows(listHwnd):
		row = _syncRow(raw.replace("\t", " "))
		if row is None:
			folder = raw.strip().rstrip("\\")
			continue
		place = f"{folder}\\{row['name']}" if folder else row["name"]
		code = row["code"]
		if code == "DEL":
			code = "DEL L" if row["side"] == "L" else "DEL R"
		elif code not in actions:
			code = "UNEQ"
		actions[code].append((place,) + _syncCells(row, leftPath, rightPath, place, left, right))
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
	sections = (
		# Translators: review section and count line: files TC copies to the right side;
		# {source} and {target} are the folder names, e.g. "Laptop to Backup".
		(_("Copied from left to right, {source} to {target}").format(source=left, target=right), actions["L to R"]),
		# Translators: review section and count line: files TC copies to the left side.
		(_("Copied from right to left, {source} to {target}").format(source=right, target=left), actions["R to L"]),
		# Translators: review section and count line: files TC deletes on the right side.
		(_("Deleted on the right, in folder {side}").format(side=right), actions["DEL R"]),
		# Translators: review section and count line: files TC deletes on the left side.
		(_("Deleted on the left, in folder {side}").format(side=left), actions["DEL L"]),
		# Translators: review section and count line: rows set to skip (space bar).
		(_("Skipped"), actions["OFF"]),
		# Translators: review section and count line: same date, different content; TC does nothing.
		(_("No action (same date, different content)"), actions["UNEQ"]),
		# Translators: review section and count line: equal files (when TC shows them).
		(_("Equal"), actions["EQ"]),
	)
	# Translators: the heading of the count lines for what TC will do.
	lines.append(_("What happens on Synchronize:"))
	asymmetric = _isAsymmetric(root)
	if asymmetric is True:
		# Translators: the outcome of an asymmetric Synchronize, in plain words (measured, tests\faza3\21-26).
		lines.append(_("Asymmetric: {right} becomes a copy of folder {left}. What is not in folder {left} "
			"is deleted in folder {right}. By default, folder {left} does not change.").format(left=left, right=right))
	elif asymmetric is False:
		# Translators: the outcome of a symmetric Synchronize, in plain words.
		lines.append(_("Symmetric: copying goes both ways. What is on one side only is copied to the other, "
			"the newer version replaces the older one. Nothing is deleted."))
	if _byContent(root):
		# Translators: when TC's "by content" check box is on (author, 2026-11-29).
		lines.append(_("The content of the files is compared too."))
	# Translators: after the mode sentence: the action of every file can be changed (author, 2026-11-29).
	lines.append(_("The action for each file is changed with the space bar in the list; this review shows "
		"the current choice."))
	lines.extend(f"{heading}: {len(rows)}" for heading, rows in sections if rows)
	# Translators: the main heading of the Synchronize dirs review.
	body = f"<h1>{html.escape(_('Comparison result'))}</h1>"
	body += "".join(f"<p>{html.escape(line)}</p>" for line in lines)
	# Translators: column headers of the review tables; the sides are headed by their folder names.
	headers = (_("Location"), left, right, _("Newer in"))
	for heading, rows in sections:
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
	from .sysinfo import _SYSINFO_CLASS, sysInfoReview
	if cls == _SYSINFO_CLASS:
		return sysInfoReview(root)
	from .compare import _COMPARE_CLASS
	if cls == _COMPARE_CLASS:
		from .comparereview import compareReview
		return compareReview(root)
	return False


__all__ = ["reviewWindow"]
