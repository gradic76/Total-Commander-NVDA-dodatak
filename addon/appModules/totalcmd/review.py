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


def reviewWindow(root):
	"""Opens the review for TC's window, if it has one; False otherwise."""
	if winUser.getClassName(root) == _MULTIRENAME_CLASS:
		return multiRenameReview(root)
	return False


__all__ = ["reviewWindow"]
