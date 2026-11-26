# Total Commander add-on for NVDA: names for controls TC leaves without one, and the preview
# rows of Multi-Rename. Each rule is tied to a window class and the control's structure, as in
# the JAWS script (2026-11-22, 2026-11-23); rechecked with NVDA 2026-11-26.
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.

import ctypes
from ctypes import wintypes

import addonHandler
import controlTypes
import winUser
from NVDAObjects.IAccessible import IAccessible

from .tc import *  # noqa: F401,F403

addonHandler.initTranslation()

_MULTIRENAME_CLASS = "TMultiRename"
_SYNC_FORM_CLASS = "TCmpForm"
_SYNC_FILTER_CAPTION = "1x"  # TC's caption of the file filter button (not a word)


def _root(hwnd):
	return winUser.getAncestor(hwnd, winUser.GA_ROOT)


def _rootClass(hwnd):
	root = _root(hwnd)
	return winUser.getClassName(root) if root else ""


def _left(hwnd):
	r = wintypes.RECT()
	ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(r))
	return r.left


def controlLabel(obj):
	"""The name for a control TC leaves unnamed, or "" when the control is not one of them."""
	hwnd = obj.windowHandle
	cls = winUser.getClassName(hwnd)
	root = _rootClass(hwnd)
	text = winUser.getWindowText(hwnd)
	if root == _MULTIRENAME_CLASS and cls == "Button" and not text and obj.role == controlTypes.Role.BUTTON:
		# The only button without text: the picture button with the names menu (load from a
		# file, edit, configure the editor).
		# Translators: Multi-Rename, the picture button with the names menu.
		return _("Load or edit names")
	if root == _SYNC_FORM_CLASS and cls == "Button" and obj.role == controlTypes.Role.BUTTON:
		if not text:
			# Translators: Synchronize dirs, the picture button with saved comparisons.
			return _("Saved comparisons")
		if text == _SYNC_FILTER_CAPTION:
			# Translators: Synchronize dirs, the "1x" button: the file filter.
			return _("File filter")
	if root == _SYNC_FORM_CLASS and cls == "Edit":
		parent = winUser.getAncestor(hwnd, winUser.GA_PARENT)
		if winUser.getClassName(parent) == "LCLComboBox":
			# Translators: Synchronize dirs, the file mask field.
			return _("File mask")
		siblings = [
			w for w in _childWindows(parent)
			if winUser.getClassName(w) == "Edit" and winUser.isWindowVisible(w)
		]
		if len(siblings) == 2:
			if hwnd == min(siblings, key=_left):
				# Translators: Synchronize dirs, the left folder field.
				return _("Left folder")
			# Translators: Synchronize dirs, the right folder field.
			return _("Right folder")
	return ""


class LabelledControl(IAccessible):

	def _get_name(self):
		return controlLabel(self) or super().name


class MultiRenameRow(IAccessible):
	"""A preview row of Multi-Rename: the old and the new name in full, which the screen
	shortens (JAWS script, 2026-11-22); the size, date and folder are on NVDA+Up Arrow."""

	def _get_name(self):
		columns = (super().name or "").split("\t")
		return ", ".join(c for c in columns[:2] if c)

	def _get_states(self):
		return set(super()._get_states()) - {controlTypes.State.SELECTED, controlTypes.State.SELECTABLE}

	def reportFocus(self):
		# TC raises focus twice for the same row (measured 2026-11-26).
		if self.appModule._isDuplicateFocus((self.windowHandle, self.IAccessibleChildID, self.name)):
			return
		super().reportFocus()


def isMultiRenameRow(obj):
	return (
		obj.windowClassName == _LIST_CLASS and obj.role == controlTypes.Role.LISTITEM
		and _rootClass(obj.windowHandle) == _MULTIRENAME_CLASS
	)


__all__ = ["LabelledControl", "MultiRenameRow", "controlLabel", "isMultiRenameRow"]
