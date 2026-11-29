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


def _syncColumns(row):
	"""A Synchronize dirs row split into (name, relation, left size, left date, right size,
	right date); a folder row ("Mapa A\\") gives (folder, None, ...). The row format is in
	sync.py."""
	from .sync import _relationWord
	if "|" not in row:
		return (row.strip(), None, "", "", "", "")
	left, right = row.split("|", 1)
	tokens = left.split()
	if len(tokens) < 2:
		return (row.strip(), None, "", "", "", "")
	side, rest = tokens[0], tokens[1:]
	if rest[:3] in (["L", "to", "R"], ["R", "to", "L"]):
		code, rest = " ".join(rest[:3]), rest[3:]
	else:
		code, rest = rest[0], rest[1:]
	rightTokens = right.split()
	leftName, leftSize, leftDate = "", "", ""
	if len(rest) >= 3:
		leftName = " ".join(rest[:-3])
		leftSize, leftDate = rest[-3], f"{rest[-2]} {rest[-1]}"
	rightName, rightSize, rightDate = "", "", ""
	if len(rightTokens) >= 3:
		rightDate, rightSize = f"{rightTokens[0]} {rightTokens[1]}", rightTokens[2]
		rightName = " ".join(rightTokens[3:])
	return (leftName or rightName, _relationWord(side, code), leftSize, leftDate, rightSize, rightDate)


def syncReview(root):
	"""Every row of Synchronize dirs: name, relation, and size and date on both sides; folders
	as rows of their own."""
	listHwnd = _findList(root)
	if not listHwnd:
		return False
	title = winUser.getWindowText(root).strip()
	headers = (
		# Translators: column headers of the Synchronize dirs review table.
		_("Name"), _("Relation"), _("Left size"), _("Left date"), _("Right size"), _("Right date"),
	)
	cells = []
	for row in _listRows(listHwnd):
		columns = _syncColumns(row.replace("\t", " "))
		if columns[1] is None:
			# A folder: one wide row, so table navigation shows where its files start.
			cells.append(f"<tr><th colspan='6'>{html.escape(columns[0])}</th></tr>")
		else:
			# An empty cell (no file on that side) says NVDA's word for blank: no ambiguous silence.
			cells.append("<tr>" + "".join(f"<td>{html.escape(c or _nvdaBlank())}</td>" for c in columns) + "</tr>")
	status = ""
	try:
		from .sync import syncStatus
		status = syncStatus(root)
	except Exception:
		pass
	body = (
		f"<h1>{html.escape(title)}</h1>"
		+ (f"<p>{html.escape(status)}</p>" if status else "")
		+ "<table border='1'><tr>" + "".join(f"<th>{html.escape(h)}</th>" for h in headers) + "</tr>"
		+ "".join(cells) + "</table>"
	)
	ui.browseableMessage(body, title, isHtml=True)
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
