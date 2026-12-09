# Total Commander add-on for NVDA: the button bar editor (TBUTTONCHANGEDLG, "Change button bar").
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Measured 2026-12-09 (tests\faza3\58): the list of buttons and the list of icons are pictures
# without text, so NVDA said only "list item". As in the JAWS script (2026-12-09): a button says
# its tooltip (the lowest edit field of the dialog), or else its command (the highest one), or
# "space" for an empty button, then its position; an icon says only its position.

import ctypes
from ctypes import wintypes

import addonHandler
import controlTypes
import core
import winUser
from NVDAObjects.IAccessible import IAccessible

from .tc import *  # noqa: F401,F403
from .compare import _editText

addonHandler.initTranslation()

BUTTON_BAR_EDITOR_CLASS = "TBUTTONCHANGEDLG"
_FIELDS_SETTLE_MS = 80  # after the focus moves, before the fields hold the new button


def _top(hwnd):
	r = wintypes.RECT()
	ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(r))
	return r.top


def isButtonBarItem(obj):
	if not isinstance(obj, IAccessible) or obj.windowClassName != _LIST_CLASS or not obj.IAccessibleChildID:
		return False
	root = winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT)
	return winUser.getClassName(root) == BUTTON_BAR_EDITOR_CLASS


def _isButtonList(listHwnd):
	"""The list of buttons is the upper of the dialog's two lists; the other one holds the icons."""
	root = winUser.getAncestor(listHwnd, winUser.GA_ROOT)
	lists = [w for w in _childWindows(root) if winUser.getClassName(w) == _LIST_CLASS and winUser.isWindowVisible(w)]
	return bool(lists) and min(lists, key=_top) == listHwnd


def _buttonText(listHwnd):
	"""The selected button's tooltip, or its command, from the dialog's own edit fields."""
	root = winUser.getAncestor(listHwnd, winUser.GA_ROOT)
	edits = sorted(
		(w for w in _childWindows(root) if winUser.getClassName(w) == "Edit" and winUser.isWindowVisible(w)),
		key=_top,
	)
	if not edits:
		return ""
	tooltip = _editText(edits[-1]).strip()
	command = _editText(edits[0]).strip()
	return tooltip or command


def itemText(listHwnd, child):
	"""What is said for a button or an icon of the editor: text and position."""
	try:
		from NVDAObjects.IAccessible import getNVDAObjectFromEvent
		count = getNVDAObjectFromEvent(listHwnd, winUser.OBJID_CLIENT, 0).IAccessibleObject.accChildCount
	except Exception:
		count = 0
	# Translators: a position in a list, e.g. "3 of 40" (an icon in the button bar editor).
	position = _("{number} of {count}").format(number=child, count=count) if count else ""
	if not _isButtonList(listHwnd):
		return position
	# Translators: an empty button (a gap) in the button bar editor.
	text = _buttonText(listHwnd) or _("space")
	return f"{text}, {position}" if position else text


class ButtonBarItem(IAccessible):

	def _get_name(self):
		return itemText(self.windowHandle, self.IAccessibleChildID)

	def _get_role(self):
		# The position is in the name; NVDA's "list item" for a picture added nothing.
		return controlTypes.Role.STATICTEXT

	def _get_states(self):
		return set(super()._get_states()) - {controlTypes.State.SELECTED, controlTypes.State.SELECTABLE}

	def reportFocus(self):
		# Said once (TC raised the focus twice); TC fills the fields only after the focus has
		# moved. TC does report the focus on every arrow here (measured 2026-12-09).
		if self.appModule._isDuplicateFocus((self.windowHandle, self.IAccessibleChildID, "buttonbar")):
			return
		core.callLater(_FIELDS_SETTLE_MS, super(ButtonBarItem, self).reportFocus)


__all__ = ["BUTTON_BAR_EDITOR_CLASS", "ButtonBarItem", "isButtonBarItem"]
