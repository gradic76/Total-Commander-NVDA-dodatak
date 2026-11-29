# Total Commander add-on for NVDA: System information (TINFODLG, cm_SysInfo).
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Measured 2026-11-29 (tests\faza3\29): three tabs (hardware, software, network); each tab is a
# window under the SysTabControl32 with group boxes (Button windows with TC's caption) holding
# read-only fields. Tab only reaches OK, Help and the tabs, never the data; the labels are only
# painted. NVDA's display model holds "label: value" lines of the visible tab (author: not readable).

import html

import addonHandler
import ui
import winUser
from NVDAObjects.IAccessible import getNVDAObjectFromEvent

from .tc import *  # noqa: F401,F403

addonHandler.initTranslation()

_SYSINFO_CLASS = "TINFODLG"
_SYSINFO_WATCH_MS = 400  # how often the selected tab is checked
_TCM_GETCURSEL = 0x130B


def _tabControl(root):
	for child in _childWindows(root):
		if winUser.getClassName(child) == "SysTabControl32":
			return child
	return 0


def sysInfoTab(root):
	"""(index, name) of the selected tab; (-1, "") when not found."""
	tab = _tabControl(root)
	if not tab:
		return -1, ""
	index = winUser.sendMessage(tab, _TCM_GETCURSEL, 0, 0)
	name = ""
	obj = getNVDAObjectFromEvent(tab, winUser.OBJID_CLIENT, 0)
	if obj and index >= 0:
		try:
			name = (obj.IAccessibleObject.accName(index + 1) or "").strip()
		except Exception:
			name = ""
	return index, name


def _visiblePage(root):
	tab = _tabControl(root)
	for child in _childWindows(tab) if tab else []:
		if winUser.isWindowVisible(child):
			return child
	return 0


def sysInfoLines(root):
	"""The lines of the visible tab, top to bottom: group names and "label: value" lines, as
	painted. Drawn again only when nothing is there: read right after a forced redraw, the
	display model held the values without their labels (2026-11-29). A label without a value
	gets NVDA's word for blank (author's rule: no silence that can mean several things)."""
	page = _visiblePage(root)
	if not page:
		return [], set()
	groups = set()
	for w in _childWindows(page):
		if winUser.getClassName(w) == "Button":
			text = winUser.getWindowText(w).replace("&", "").strip()
			if text:
				groups.add(text)
	lines = []
	for line in _windowLines(page, redraw=True):
		line = line.rstrip(" ,")
		if line.endswith(":"):
			line = f"{line} {_nvdaBlank()}"
		if line:
			lines.append(line)
	return lines, groups


def sysInfoSpeech(root):
	"""The selected tab's name and its lines, for speaking on opening and on changing the tab."""
	_index, name = sysInfoTab(root)
	lines, _groups = sysInfoLines(root)
	return [name] + lines if name else lines


def sysInfoReview(root):
	"""The visible tab in a virtual window: the tab as heading, group names as subheadings, each
	"label: value" line as a paragraph."""
	_index, name = sysInfoTab(root)
	lines, groups = sysInfoLines(root)
	if not lines:
		return False
	title = winUser.getWindowText(root).strip()
	body = f"<h1>{html.escape(name or title)}</h1>"
	for line in lines:
		tag = "h2" if line in groups else "p"
		body += f"<{tag}>{html.escape(line)}</{tag}>"
	ui.browseableMessage(body, title, isHtml=True)
	return True


__all__ = ["_SYSINFO_CLASS", "_SYSINFO_WATCH_MS", "sysInfoLines", "sysInfoReview", "sysInfoSpeech", "sysInfoTab"]
