# Total Commander add-on for NVDA: Lister (F3), TC's file viewer.
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Lister has no child windows; NVDA reads its painted text as an edit field (display model).
# The rules follow the JAWS script (2026-11-20): a short title, the display modes, the next file,
# the text cursor, window states, font size and the position in the file. After N and P (next
# file) NVDA itself says the new short title, measured 2026-11-26.

import builtins
from ctypes import wintypes

import addonHandler
import api
import controlTypes
import core
import textInfos
import tones
import ui
import winUser
from NVDAObjects.IAccessible import getNVDAObjectFromEvent
from NVDAObjects.behaviors import EditableText  # noqa: F401  (Lister's object already is one)
from NVDAObjects.window import Window
from scriptHandler import script

from .tc import *  # noqa: F401,F403

addonHandler.initTranslation()

_AFTER_KEY_MS = 300
_FONT_SIZE_MS = 600
_WM_KEYDOWN = 0x0100
_WM_KEYUP = 0x0101
_VK_ADD = 0x6B
_VK_SUBTRACT = 0x6D
_user32.PostMessageW.argtypes = (wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
_user32.MapVirtualKeyW.argtypes = (wintypes.UINT, wintypes.UINT)
_OBJID_VSCROLL = -5
_GWL_STYLE = -16
_WS_MAXIMIZE = 0x01000000
_WS_CAPTION = 0x00C00000


def _modeName(key):
	"""Lister's display modes (its Options menu), in TC's words."""
	return {
		# Translators: Lister's display mode (key 1), TC's menu word.
		"1": _("Text only"),
		# Translators: Lister's display mode (key 2).
		"2": _("Binary (fixed line length)"),
		# Translators: Lister's display mode (key 3).
		"3": _("Hex"),
		# Translators: Lister's display mode (key 4).
		"4": _("Image/Multimedia"),
		# Translators: Lister's display mode (key 5).
		"5": _("HTML text (strip tags)"),
		# Translators: Lister's display mode (key 6).
		"6": _("Unicode"),
		# Translators: Lister's display mode (key 7).
		"7": _("UTF-8"),
		# Translators: Lister's display mode (key 8).
		"8": _("Explorer Preview"),
	}.get(key, "")


def _onOff(on):
	# NVDA's own words, from NVDA's translations.
	return builtins._("on") if on else builtins._("off")


def _shortTitle(title):
	"""'Lister - [c:\\folder\\file.txt]' -> 'Lister, file.txt': the folder is known from the panel
	(JAWS script, decision 2026-11-20). The word before the brackets is TC's own."""
	start = title.find("[")
	end = title.rfind("]")
	if start < 0 or end < start:
		return title
	prefix = title[:start].rstrip(" -")
	name = title[start + 1:end].replace("/", "\\").rsplit("\\", 1)[-1]
	return f"{prefix}, {name}" if prefix else name


def _style(hwnd):
	return _user32.GetWindowLongW(hwnd, _GWL_STYLE)


class ListerText(Window):
	"""Lister's window as NVDA reads it."""

	scriptCategory = CATEGORY

	def _get_name(self):
		return _shortTitle(super().name or "")

	def _top(self):
		return winUser.getAncestor(self.windowHandle, winUser.GA_ROOT)

	def _later(self, func, *args):
		core.callLater(_AFTER_KEY_MS, func, *args)

	@script(gestures=[f"kb:{n}" for n in range(1, 9)])
	def script_mode(self, gesture):
		gesture.send()
		name = _modeName(gesture.mainKeyName)
		if name:
			self._later(ui.message, name)

	@script(gesture="kb:f2")
	def script_reload(self, gesture):
		gesture.send()
		# Nothing to say: a short sound (JAWS script).
		_sound("reread")

	@script(gesture="kb:f6")
	def script_caret(self, gesture):
		gesture.send()

		def report():
			info = winUser.getGUIThreadInfo(winUser.getWindowThreadProcessID(self.windowHandle)[1])
			shown = bool(info.hwndCaret)
			# Translators: Lister's command (F6), TC's menu word; followed by NVDA's on or off.
			ui.message(f"{_('Show text cursor')} {_onOff(shown)}")
		self._later(report)

	@script(gesture="kb:f11")
	def script_maximize(self, gesture):
		hwnd = self._top()
		gesture.send()
		# Translators: Lister's maximized window (F11); followed by NVDA's on or off.
		self._later(lambda: ui.message(f"{_('Maximized window')} {_onOff(_style(hwnd) & _WS_MAXIMIZE)}"))

	@script(gesture="kb:alt+enter")
	def script_fullScreen(self, gesture):
		hwnd = self._top()
		gesture.send()
		# Full screen mode hides the title bar (JAWS script, style bits, 2026-11-20).
		# Translators: Lister's full screen mode (Alt+Enter); followed by NVDA's on or off.
		self._later(lambda: ui.message(f"{_('Full screen mode')} {_onOff(not _style(hwnd) & _WS_CAPTION)}"))

	@script(gesture="kb:escape")
	def script_escape(self, gesture):
		# Escape leaves full screen mode first; only then does it close Lister (author, 2026-11-28:
		# leaving full screen with Escape said nothing).
		hwnd = self._top()
		fullScreen = not _style(hwnd) & _WS_CAPTION
		gesture.send()
		if fullScreen:
			def report():
				if _user32.IsWindow(hwnd) and _style(hwnd) & _WS_CAPTION:
					ui.message(f"{_('Full screen mode')} {_onOff(False)}")
			self._later(report)

	# Lister changes the font size only on the numeric keypad's plus and minus (JAWS project,
	# 2026-11-20), and those are NVDA's own review commands. So the ordinary plus and minus are
	# taken here (NVDA names them "plus" and "-", measured 2026-11-28) and the keypad keys are
	# posted to Lister's window directly, past NVDA. The size changes about every second press:
	# Lister's steps are smaller than a point.
	@script(gestures=("kb:plus", "kb:-", "kb:control+0"))
	def script_fontSize(self, gesture):
		key = gesture.mainKeyName
		if key in ("plus", "-"):
			vk = _VK_ADD if key == "plus" else _VK_SUBTRACT
			hwnd = self._top()
			scan = _user32.MapVirtualKeyW(vk, 0)
			_user32.PostMessageW(hwnd, _WM_KEYDOWN, vk, 1 | (scan << 16))
			_user32.PostMessageW(hwnd, _WM_KEYUP, vk, 1 | (scan << 16) | (0xC0 << 24))
		else:
			gesture.send()
		_sound("zoomIn" if key == "plus" else "zoomOut" if key == "-" else "zoomReset")
		core.callLater(_FONT_SIZE_MS, self._reportFontSize)

	def _reportFontSize(self):
		# The size of the text at the top of the window, as NVDA's display model reports it
		# ("12 points" in NVDA's words; TC shows the size nowhere).
		# The display model keeps the old size until the text is drawn again (measured 2026-11-28).
		_user32.RedrawWindow(self._top(), None, None, _RDW_INVALIDATE | _RDW_UPDATENOW | _RDW_ALLCHILDREN)
		try:
			info = self.makeTextInfo(textInfos.POSITION_FIRST)
			info.expand(textInfos.UNIT_LINE)
			for field in info.getTextWithFields():
				if isinstance(field, textInfos.FieldCommand) and field.command == "formatChange":
					size = field.field.get("font-size")
					if size:
						ui.message(str(size))
						return
		except Exception:
			pass

	@script(gestures=("kb(desktop):NVDA+end", "kb(laptop):NVDA+shift+end"))
	def script_position(self, gesture):
		# Position in the file in percent: the value of Lister's vertical scroll bar (JAWS script).
		bar = getNVDAObjectFromEvent(self._top(), _OBJID_VSCROLL, 0)
		value = (bar.value if bar else "") or ""
		ui.message(f"{value} %" if value and not value.endswith("%") else value or _("Not available"))


__all__ = ["ListerText", "_shortTitle", "_modeName"]
