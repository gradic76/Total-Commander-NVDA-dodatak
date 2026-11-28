# Total Commander add-on for NVDA: TC interface (WM_USER+50, windows, display model) shared by the parts.
#
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Everything is found by structure: window classes and TC's internal interface WM_USER+50,
# never by words. Labels come from TC, roles and states from NVDA.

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

# Category of the commands in NVDA's Input gestures dialog (the program's name, not translated).
CATEGORY = "Total Commander"

_user32 = ctypes.windll.user32
_SendMessageTimeout = _user32.SendMessageTimeoutW
_SendMessageTimeout.argtypes = (
	wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM,
	wintypes.UINT, wintypes.UINT, ctypes.POINTER(ctypes.c_size_t),
)
_SendMessageTimeout.restype = ctypes.c_ssize_t
_user32.RedrawWindow.argtypes = (wintypes.HWND, ctypes.c_void_p, wintypes.HANDLE, wintypes.UINT)
_user32.RedrawWindow.restype = wintypes.BOOL
_SMTO_ABORTIFHUNG = 0x2
_RDW_INVALIDATE = 0x1
_RDW_UPDATENOW = 0x100
_RDW_ALLCHILDREN = 0x80
_user32.GetWindow.argtypes = (wintypes.HWND, wintypes.UINT)
_user32.GetWindow.restype = wintypes.HWND
_GW_HWNDNEXT = 2
_GW_HWNDPREV = 3
_GW_CHILD = 5

# WM_USER+50: TC returns window handles and numbers (measured 2026-11-26, docs\stanje.md).
_TC_GET = winUser.WM_USER + 50
_GET_LIST = (1, 2)  # left, right file list
_GET_HEADER = (5, 6)
_GET_STATUS = (7, 8)
_GET_PATH = (9, 10)
_GET_ACTIVE_LIST = 3
_GET_ACTIVE_PANEL = 1000  # 1 left, 2 right

_DUPLICATE_FOCUS_SECONDS = 0.5
_MARK_COUNT_FALLBACK_MS = 400
_TREE_KEY_SECONDS = 1.0
_TREE_KEY_CHECK_MS = 200
_VIEW_QUIET_SECONDS = 1.5
_VIEW_MESSAGE_DELAY_MS = 150

_MAIN_CLASS = "TTOTAL_CMD"
_PRODUCT_NAME = "Total Commander"  # the program's name in its title (a name, not translated)
_LIST_CLASS = "LCLListBox"
_TREE_DIALOG_CLASS = "TCHANGETREEDLG"  # Alt+F10, Stablo mapa
_LISTER_CLASS = "TLister"


def _ensureInsertProfile():
	"""The configuration profile for TC (Insert keys) is kept by the add-on's global part."""
	try:
		from globalPlugins.nemovizTotalCommander import insertProfile
	except ImportError:
		from logHandler import log
		log.error("Total Commander add-on: global part not loaded", exc_info=True)
		return
	insertProfile.ensureOnFirstRun()


def _tcGet(mainHwnd, code):
	"""Asks TC's main window for a handle or number; 0 when TC does not answer."""
	result = ctypes.c_size_t(0)
	if not _SendMessageTimeout(mainHwnd, _TC_GET, code, 0, _SMTO_ABORTIFHUNG, 500, ctypes.byref(result)):
		return 0
	return result.value


def _mainWindow(hwnd):
	root = winUser.getAncestor(hwnd, winUser.GA_ROOT)
	if root and winUser.getClassName(root) == _MAIN_CLASS:
		return root
	return 0


def _windowText(hwnd):
	return winUser.getWindowText(hwnd) if hwnd else ""


def _panelIndex(listHwnd):
	"""0 for the left panel, 1 for the right, None when TC does not tell."""
	main = _mainWindow(listHwnd)
	if not main:
		return None
	for index, code in enumerate(_GET_LIST):
		if _tcGet(main, code) == listHwnd:
			return index
	return None


def _activePanel(anyHwnd):
	"""(main window, panel index) of the active panel, or (main, None)."""
	main = _mainWindow(anyHwnd) or api.getForegroundObject().windowHandle
	panel = _tcGet(main, _GET_ACTIVE_PANEL)
	return main, (panel - 1 if panel in (1, 2) else None)


def _stripFilter(text):
	"""'c:\\dir\\*.*' -> 'c:\\dir'; 'c:\\*.*' -> 'c:\\'; FTP paths use '/'."""
	cut = max(text.rfind("\\"), text.rfind("/"))
	if cut < 0 or not any(c in text[cut + 1:] for c in "*?"):
		return text
	path = text[:cut]
	if path.endswith(":") or path == "":
		path += text[cut]
	return path


def _panelPath(main, panel):
	if main and panel is not None:
		return _stripFilter(_windowText(_tcGet(main, _GET_PATH[panel])))
	return ""


def _parentName(path):
	"""Where '..' leads: the folder above the current one ('c:\\' for a top folder)."""
	sep = "/" if "/" in path and "\\" not in path else "\\"
	parts = [p for p in path.rstrip(sep).split(sep) if p]
	if len(parts) < 2:
		return ""
	target = parts[-2]
	return target + sep if target.endswith(":") else target


def _headerTitles(main, panel):
	"""Column titles as TC draws them in the header (NVDA's display model)."""
	hwnd = _tcGet(main, _GET_HEADER[panel]) if main and panel is not None else 0
	if not hwnd:
		return []
	titles = _readHeader(hwnd)
	if not titles:
		# The display model holds only what was drawn while NVDA ran: after NVDA restarts with
		# TC open, the header is empty until TC draws it again (author's machine, 2026-11-26).
		_user32.RedrawWindow(hwnd, None, None, _RDW_INVALIDATE | _RDW_UPDATENOW)
		titles = _readHeader(hwnd)
	return titles


def _readHeader(hwnd):
	# Each title is drawn separately, so it is its own chunk of text in the display model;
	# the joined text glued titles from different heights together ("AtributIme").
	# The title of the sorted column is drawn a little lower, so reading order put it last
	# ("Ime" after "Atribut", 2026-11-26); titles are ordered by their left edge instead.
	try:
		# The object must stay alive: the TextInfo holds only a weak reference to it.
		header = Window(windowHandle=hwnd)
		info = DisplayModelTextInfo(header, textInfos.POSITION_ALL)
		fields = info.getTextWithFields()
	except Exception:
		return []
	chunks = []
	offset = 0
	for field in fields:
		if not isinstance(field, str):
			continue
		title = field.strip()
		if title:
			start = offset + len(field) - len(field.lstrip())
			try:
				left = info._getBoundingRectFromOffset(start).left
			except Exception:
				left = None
			chunks.append((left, len(chunks), title))
		offset += len(field)
	if chunks and all(left is not None for left, _i, _t in chunks):
		chunks.sort()
	return [title for _left, _i, title in chunks]


# Sounds where there is nothing to say (JAWS script: list edge, reread, font size). JAWS's own
# sound files belong to Freedom Scientific and cannot be shipped, so these are short tones in the
# same spirit, to be judged by ear (2026-11-28). Each: [(frequency Hz, length ms), ...].
_SOUNDS = {
	"edge": [(220, 40)],
	"reread": [(880, 45), (660, 60)],
	"zoomIn": [(523, 45), (659, 60)],
	"zoomOut": [(659, 45), (523, 60)],
	"zoomReset": [(587, 40), (587, 40), (587, 40)],
}


def _sound(kind):
	import core
	import tones
	delay = 0
	for frequency, length in _SOUNDS.get(kind, ()):
		core.callLater(delay, tones.beep, frequency, length)
		delay += length + 25


def _nvdaBlank():
	"""NVDA's own word for an empty line ("blank", Croatian "prazno"), from NVDA's translations:
	addonHandler.initTranslation replaces _ only in this module, builtins keeps NVDA's."""
	import builtins
	return builtins._("blank")


def _plain(value):
	"""'<DIR>' -> 'DIR': TC's angle brackets are read out as symbols."""
	if len(value) > 2 and value.startswith("<") and value.endswith(">"):
		return value[1:-1]
	return value


def _statusText(main, panel):
	if main and panel is not None:
		return _windowText(_tcGet(main, _GET_STATUS[panel])).strip()
	return ""


def _markCounts(status):
	"""'0 KB / 878 KB u 1 / 3 datoteka, 0 / 2 mape' -> '1 / 3 datoteka, 0 / 2 mape':
	the status line from the marked file count on, without the sizes and without words of
	our own (as the JAWS script, decision 2026-11-18)."""
	parts = status.split("/")
	if len(parts) < 3 or not parts[1].split():
		return status
	return parts[1].split()[-1] + " /" + "/".join(parts[2:])



def _windowLines(hwnd, redraw=False):
	"""The painted lines of a window, top to bottom, as NVDA's object review reads them."""
	def read():
		lines = []
		try:
			obj = Window(windowHandle=hwnd)  # kept alive: the TextInfo holds a weak reference
			info = DisplayModelTextInfo(obj, textInfos.POSITION_FIRST)
			for _i in range(200):
				line = info.copy()
				line.expand(textInfos.UNIT_LINE)
				text = " ".join(line.text.split())
				if text and (not lines or lines[-1] != text):
					lines.append(text)
				if not info.move(textInfos.UNIT_LINE, 1):
					break
		except Exception:
			return []
		return lines
	lines = read()
	if not lines and redraw:
		_user32.RedrawWindow(hwnd, None, None, _RDW_INVALIDATE | _RDW_UPDATENOW | _RDW_ALLCHILDREN)
		lines = read()
	return lines


def _childWindows(hwnd):
	result = []
	child = _user32.GetWindow(hwnd, _GW_CHILD)
	while child:
		result.append(child)
		child = _user32.GetWindow(child, _GW_HWNDNEXT)
	return result


def _controlWords(hwnd):
	"""Words of the dialog's buttons and check boxes (TC's own texts, without the & marks)."""
	words = set()
	for child in _childWindows(hwnd):
		words.update(winUser.getWindowText(child).replace("&", "").split())
	return words



__all__ = ["CATEGORY", "_GW_HWNDPREV", "_PRODUCT_NAME", "_SOUNDS", "_sound", "_LISTER_CLASS", "_DUPLICATE_FOCUS_SECONDS", "_GET_ACTIVE_LIST", "_GET_ACTIVE_PANEL", "_GET_HEADER", "_GET_LIST", "_GET_PATH", "_GET_STATUS", "_GW_CHILD", "_GW_HWNDNEXT", "_LIST_CLASS", "_MAIN_CLASS", "_MARK_COUNT_FALLBACK_MS", "_RDW_ALLCHILDREN", "_RDW_INVALIDATE", "_RDW_UPDATENOW", "_SMTO_ABORTIFHUNG", "_SendMessageTimeout", "_TC_GET", "_TREE_DIALOG_CLASS", "_TREE_KEY_CHECK_MS", "_TREE_KEY_SECONDS", "_VIEW_MESSAGE_DELAY_MS", "_VIEW_QUIET_SECONDS", "_activePanel", "_childWindows", "_controlWords", "_ensureInsertProfile", "_headerTitles", "_mainWindow", "_markCounts", "_nvdaBlank", "_panelIndex", "_panelPath", "_parentName", "_plain", "_readHeader", "_statusText", "_stripFilter", "_tcGet", "_user32", "_windowLines", "_windowText"]
