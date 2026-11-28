# Total Commander add-on for NVDA: names for controls TC leaves without one, and the preview
# rows of Multi-Rename. Each rule is tied to a window class and the control's structure, as in
# the JAWS script (2026-11-22, 2026-11-23); rechecked with NVDA 2026-11-26.
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.

import ctypes
from ctypes import wintypes

import addonHandler
import controlTypes
import speech
import winUser
from NVDAObjects.IAccessible import IAccessible
from NVDAObjects.window import Window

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


_BROWSE_CAPTION = ">>"  # TC's caption of its browse buttons (not a word)
_QUICKSEARCH_CLASS = "TQUICKSEARCH"
_GET_COMMAND_LINE = 20  # WM_USER+50: the command line combo box (measured 2026-11-26)
# Where ">>" is not browsing (JAWS project: colours in Configuration; the attributes dialog).
_NOT_BROWSE_ROOTS = ("TATTRIBDLG", "TDLGCONFIGALL")


def _rect(hwnd):
	r = wintypes.RECT()
	ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(r))
	return r


def _allWindows(hwnd):
	result = []
	for child in _childWindows(hwnd):
		result.append(child)
		result.extend(_allWindows(child))
	return result


def _fieldBefore(button):
	"""The field to the left of a button in the same row: an edit field or a combo box."""
	b = _rect(button)
	middle = (b.top + b.bottom) // 2
	best, bestGap = 0, None
	for w in _allWindows(_root(button)):
		if winUser.getClassName(w) not in ("Edit", "LCLComboBox") or not winUser.isWindowVisible(w):
			continue
		r = _rect(w)
		if r.top <= middle <= r.bottom and r.right <= b.left + 4:
			gap = b.left - r.right
			if bestGap is None or gap < bestGap:
				best, bestGap = w, gap
	# An edit field inside a combo box is named by the combo box.
	if best and winUser.getClassName(winUser.getAncestor(best, winUser.GA_PARENT)) == "LCLComboBox":
		best = winUser.getAncestor(best, winUser.GA_PARENT)
	return best


def _browseLabel(button):
	from NVDAObjects.IAccessible import getNVDAObjectFromEvent
	field = _fieldBefore(button)
	name = ""
	if field:
		obj = getNVDAObjectFromEvent(field, winUser.OBJID_CLIENT, 0)
		name = (obj.name or "").strip() if obj else ""
	# Translators: TC's ">>" buttons that open a file or folder chooser; after the name of the
	# field beside it, e.g. "Search in, browse" (author, 2026-11-28).
	return f"{name}, {_('browse')}" if name else _("Browse")


def _droppedDown(combo):
	"""Whether a combo box's list is open (CB_GETDROPPEDSTATE)."""
	result = ctypes.c_size_t(0)
	ctypes.windll.user32.SendMessageTimeoutW(
		wintypes.HWND(combo), 0x0157, wintypes.WPARAM(0), wintypes.LPARAM(0), 0x2, 300, ctypes.byref(result),
	)
	return bool(result.value)


def controlLabel(obj):
	"""The name for a control TC leaves unnamed, or "" when the control is not one of them."""
	hwnd = obj.windowHandle
	cls = winUser.getClassName(hwnd)
	root = _rootClass(hwnd)
	text = winUser.getWindowText(hwnd)
	if root == _QUICKSEARCH_CLASS and cls == "Edit":
		# Translators: TC's quick search box (typing letters in a panel), JAWS script's word.
		return _("Quick search")
	if root == _MAIN_CLASS and cls == "Edit":
		# The command line: the edit field of the combo box TC names with WM_USER+50 (20). Only
		# the field, which has the focus; on the combo box too it was said twice (2026-11-28).
		combo = winUser.getAncestor(hwnd, winUser.GA_PARENT)
		main = _root(hwnd)
		if combo and combo == _tcGet(main, _GET_COMMAND_LINE):
			# With its list open (Alt+F8) it is the history (JAWS script, author 2026-11-28).
			if _droppedDown(combo):
				# Translators: TC's command line history (Alt+F8), JAWS script's word.
				return _("Command line history")
			# Translators: TC's command line, JAWS script's word.
			return _("Command line")
	if (
		cls == "Button" and text == _BROWSE_CAPTION and obj.role == controlTypes.Role.BUTTON
		and root not in _NOT_BROWSE_ROOTS
	):
		return _browseLabel(hwnd)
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



class BarButton(Window):
	"""A button of TC's button bars (Alt+Shift+F11, Alt+Shift+F12): MSAA gives its description
	but no role (NVDA said "unknown"). On entering a bar its kind is said first (JAWS script)."""

	role = controlTypes.Role.BUTTON

	def reportFocus(self):
		app = self.appModule
		if app._lastBar != self.windowHandle:
			app._lastBar = self.windowHandle
			r = _rect(self.windowHandle)
			if r.bottom - r.top > r.right - r.left:
				# Translators: TC's vertical button bar, said on entering it (JAWS script's word).
				speech.speakMessage(_("Vertical button bar"))
			else:
				# Translators: TC's button bar, said on entering it (JAWS script's word).
				speech.speakMessage(_("Button bar"))
		super().reportFocus()


def isBarButton(obj):
	"""The bar window holds the name of its bar file ("DEFAULT.BAR"): a file name, not a word."""
	return (
		obj.windowClassName == "Window"
		and winUser.getWindowText(obj.windowHandle).upper().endswith(".BAR")
	)


__all__ = ["BarButton", "isBarButton", "LabelledControl", "MultiRenameRow", "controlLabel", "isMultiRenameRow"]
