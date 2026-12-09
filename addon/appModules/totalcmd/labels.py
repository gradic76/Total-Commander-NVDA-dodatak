# Total Commander add-on for NVDA: names for controls TC leaves without one, and the preview
# rows of Multi-Rename. Each rule is tied to a window class and the control's structure, as in
# the JAWS script (2026-11-22, 2026-11-23); rechecked with NVDA 2026-11-26.
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.

import ctypes
import re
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
# Where ">>" is not browsing although a field is beside it (the attributes dialog); in
# Configuration the colour buttons have no field beside them and get the label beside them.
_NOT_BROWSE_ROOTS = ("TATTRIBDLG",)


_TOUCH_GAP = 4  # a button "touching" the field on its left: at most this many pixels between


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
		# A combo box without an edit field is a list of choices (the colours in Configuration),
		# not a path: no browsing beside it (2026-11-28).
		if winUser.getClassName(w) == "LCLComboBox" and not any(
			winUser.getClassName(c) == "Edit" for c in _childWindows(w)
		):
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
	if not field:
		# No path field beside it (the colours in Configuration): not browsing. The name of the
		# choice box to its left ("Boja slova"); the painted sample between them said "zadano".
		b = _rect(button)
		middle = (b.top + b.bottom) // 2
		best, bestGap = 0, None
		for w in _allWindows(_root(button)):
			if winUser.getClassName(w) == "LCLComboBox" and winUser.isWindowVisible(w):
				r = _rect(w)
				if r.top <= middle <= r.bottom and r.right <= b.left + 4:
					gap = b.left - r.right
					if bestGap is None or gap < bestGap:
						best, bestGap = w, gap
		if best:
			obj = getNVDAObjectFromEvent(best, winUser.OBJID_CLIENT, 0)
			if obj and (obj.name or "").strip():
				return obj.name.strip()
		return _labelAt(button, _root(button))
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
		cls == "Button" and text.replace("&", "") == _BROWSE_CAPTION and obj.role == controlTypes.Role.BUTTON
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
	return _layoutLabel(obj, hwnd, cls, root, text)


# --- Labels by position, the general rule for TC's dialogs (JAWS script, 2026-11-24/25) ------

_LAYOUT_LEFT_GAP = 300  # px: how far to the left a label may be
_LAYOUT_ABOVE_GAP = 28  # px: how far above
_LAYOUT_ROW_SLACK = 4
_chunkCache = {}
_NOT_LABEL_CLASSES = ("LCLListBox", "Edit", "LCLComboBox", "ScrollBar", "msctls_progress32", "ComboLBox", "Button")


def _paintedChunks(root):
	"""[((left, top, right, bottom), text)] of the painted text of a dialog, from NVDA's display
	model; cached for a moment, as every control of the dialog asks for it."""
	import time
	cached = _chunkCache.get(root)
	if cached and time.monotonic() - cached[0] < 2:
		return cached[1]
	import textInfos
	from NVDAObjects.window import Window as _Window
	from displayModel import DisplayModelTextInfo
	# The model keeps text of pages no longer shown until the area is drawn again.
	_user32.RedrawWindow(root, None, None, _RDW_INVALIDATE | _RDW_UPDATENOW | _RDW_ALLCHILDREN)
	chunks = []
	try:
		window = _Window(windowHandle=root)  # kept alive: the TextInfo holds a weak reference
		info = DisplayModelTextInfo(window, textInfos.POSITION_ALL)
		offset = 0
		visible = True
		for field in info.getTextWithFields():
			if isinstance(field, textInfos.FieldCommand) and field.command == "formatChange":
				# The model keeps the text of pages no longer shown (Configuration); only text of
				# visible windows counts (2026-11-28).
				window_ = field.field.get("hwnd")
				if window_:
					# Only text of visible windows, and not the text inside lists and fields: the
					# page list of Configuration lies beside the fields ("Datoteka zapisnika" was
					# taken as the label of "32x32", 2026-11-28).
					visible = bool(winUser.isWindowVisible(window_)) and winUser.getClassName(window_) not in _NOT_LABEL_CLASSES
				continue
			if not isinstance(field, str):
				continue
			text = " ".join(field.split())
			if text and visible:
				start = offset + len(field) - len(field.lstrip())
				end = offset + len(field.rstrip()) - 1
				try:
					a = info._getBoundingRectFromOffset(start)
					b = info._getBoundingRectFromOffset(end)
					chunks.append(((a.left, min(a.top, b.top), b.right, max(a.bottom, b.bottom)), text))
				except Exception:
					pass
			offset += len(field)
	except Exception:
		chunks = []
	_chunkCache[root] = (time.monotonic(), chunks)
	return chunks


def _labelCandidates(root):
	"""Check boxes and option buttons (their captions label the field after them), and painted
	texts."""
	result = []
	for w in _allWindows(root):
		if winUser.getClassName(w) == "Button" and winUser.isWindowVisible(w):
			caption = winUser.getWindowText(w).replace("&", "").strip()
			if caption and caption != _BROWSE_CAPTION and not _childWindows(w):
				r = _rect(w)
				result.append(((r.left, r.top, r.right, r.bottom), caption))
	return result + _paintedChunks(root)


def _groupCaption(hwnd):
	"""The caption of the group box (a Button window with children) around a control."""
	parent = winUser.getAncestor(hwnd, winUser.GA_PARENT)
	for _i in range(10):
		if not parent:
			break
		if winUser.getClassName(parent) == "Button":
			caption = winUser.getWindowText(parent).replace("&", "").strip()
			if caption:
				return caption
		parent = winUser.getAncestor(parent, winUser.GA_PARENT)
	return ""


def _previousInTabOrder(target):
	"""The visible sibling window before a control in the tab order (z-order), or 0."""
	w = _user32.GetWindow(target, _GW_HWNDPREV)
	for _i in range(20):
		if not w:
			return 0
		if winUser.isWindowVisible(w):
			return w
		w = _user32.GetWindow(w, _GW_HWNDPREV)
	return 0


def _labelAt(target, root):
	t = _rect(target)
	middle = (t.top + t.bottom) // 2
	# First the check box or option button just before the field in the tab order, in its row
	# (JAWS script's rule). Geometry alone failed on the author's screen at 150 %: the check box
	# "Dodatni redci ispod kursora:" reaches under the field, and another one was taken (2026-11-28).
	previous = _previousInTabOrder(target)
	if previous and winUser.getClassName(previous) == "Button" and not _childWindows(previous):
		caption = winUser.getWindowText(previous).replace("&", "").strip()
		p = _rect(previous)
		if caption and caption != _BROWSE_CAPTION and p.top - _LAYOUT_ROW_SLACK <= middle <= p.bottom + _LAYOUT_ROW_SLACK:
			return caption
	candidates = _labelCandidates(root)
	best = None
	for (left, top, right, bottom), text in candidates:
		if (left, top, right, bottom) == (t.left, t.top, t.right, t.bottom):
			continue
		# Left of the field in its row; a label reaching under the field counts as touching it.
		if top - _LAYOUT_ROW_SLACK <= middle <= bottom + _LAYOUT_ROW_SLACK and left < t.left:
			gap = max(0, t.left - right)
			if gap <= _LAYOUT_LEFT_GAP and (best is None or gap < best[0]):
				best = (gap, text)
	if best:
		return best[1]
	for (left, top, right, bottom), text in candidates:
		if bottom <= t.top + 2 and t.top - bottom <= _LAYOUT_ABOVE_GAP and left < t.right and right > t.left:
			gap = t.top - bottom
			if best is None or gap < best[0]:
				best = (gap, text)
	if best:
		return best[1]
	return _groupCaption(target)


_TIME_FORMAT = re.compile(r"\bhh\b.*:")


def _labelRight(target, root):
	t = _rect(target)
	middle = (t.top + t.bottom) // 2
	best = None
	for (left, top, right, bottom), text in _labelCandidates(root):
		if top - _LAYOUT_ROW_SLACK <= middle <= bottom + _LAYOUT_ROW_SLACK and left >= t.right - 2:
			gap = left - t.right
			if gap <= _LAYOUT_LEFT_GAP and (best is None or gap < best[0]):
				best = (gap, text)
	return best[1] if best else ""


def _layoutLabel(obj, hwnd, cls, root, text):
	"""A label from the layout for a control of a TC dialog without a usable name: an edit field,
	a combo box, a check box or button without text, or one with a single sign ("s", "-": the
	units painted after the field)."""
	if not root or root in (_MAIN_CLASS, _QUICKSEARCH_CLASS) or not root.startswith("T"):
		return ""
	if cls not in ("Edit", "LCLComboBox", "Button"):
		return ""
	try:
		raw = (obj.IAccessibleObject.accName(obj.IAccessibleChildID) or "").strip()
	except Exception:
		raw = ""
	if len(raw) > 1:
		return ""
	target = hwnd
	if cls == "LCLComboBox":
		# The focus is in its edit field when it has one; that field is labelled instead.
		if any(winUser.getClassName(w) == "Edit" for w in _childWindows(hwnd)):
			return ""
	elif cls == "Edit":
		parent = winUser.getAncestor(hwnd, winUser.GA_PARENT)
		if winUser.getClassName(parent) == "LCLComboBox":
			target = parent
	elif cls == "Button" and text not in ("", "+"):
		return ""
	if cls == "Button" and not text and not _childWindows(hwnd):
		field = _fieldBefore(hwnd)
		if field and winUser.getClassName(field) == "Edit" and _rect(hwnd).left - _rect(field).right <= _TOUCH_GAP:
			# The picture button touching a Command field (Start menu, button bar) opens TC's
			# Choose command dialog, but has no name (JAWS script, 2026-12-09; measured here
			# 2026-12-09: NVDA said only "button"). TC's own title of that dialog.
			# Translators: the picture button beside a Command field; TC's title of the dialog it opens.
			return _("Choose command")
	if cls == "LCLComboBox" and _TIME_FORMAT.search(obj.value or ""):
		# Configuration, Columns: the time format box ("hh:mm") beside an unrelated check box
		# (JAWS script, 2026-11-25).
		# Translators: Configuration, Columns: the time format box.
		return _("Time format")
	if obj.role == controlTypes.Role.CHECKBOX and not text:
		# A check box without a caption switches the button beside it on its right ("Odredi boju
		# prema vrsti datoteke...", Colours; 2026-11-28).
		label = _labelRight(target, _root(hwnd))
		if label:
			return label
	label = _labelAt(target, _root(hwnd))
	if cls == "Button" and text == "+" and label:
		return f"{label} +"
	return label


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



# --- Colour boxes of Configuration (Colours, Custom view) -------------------------------------

# TC's colour combo boxes give a screen reader only the item number. Item 0 is the default,
# painted as a word in TC's language ("zadano"); items 1 to 16 are the standard colours, below
# (measured from outside for the JAWS script, 2026-11-25); the last item paints nothing (the place
# for a colour of one's own). NVDA names the colours in its own language.
_PALETTE = (
	(255, 255, 255), (192, 192, 192), (128, 128, 128), (0, 0, 0), (255, 0, 0), (128, 0, 0),
	(0, 255, 0), (0, 128, 0), (0, 0, 255), (0, 0, 128), (255, 255, 0), (128, 128, 0),
	(0, 255, 255), (0, 128, 128), (255, 0, 255), (128, 0, 128),
)


def _colorName(number, defaultWord):
	import colors
	if number == 0:
		return defaultWord or str(number)
	if 1 <= number <= len(_PALETTE):
		return colors.RGB(*_PALETTE[number - 1]).name
	return _nvdaBlank()


def isColorBox(obj):
	"""A colour box: a combo box without an edit field whose painted text is not its number (an
	ordinary number box such as the DPI one paints its number, "144")."""
	hwnd = obj.windowHandle
	if winUser.getClassName(hwnd) != "LCLComboBox" or any(
		winUser.getClassName(c) == "Edit" for c in _childWindows(hwnd)
	):
		return False
	value = (obj.value or "").strip()
	if not value.isdigit():
		return False
	return value not in " ".join(_windowLines(hwnd, redraw=True)).split()


class ColorBox(IAccessible):

	def _get_value(self):
		raw = (super().value or "").strip()
		if not raw.isdigit():
			return raw
		painted = " ".join(_windowLines(self.windowHandle, redraw=True))
		if raw == "0" and painted:
			# The default word, as TC paints it; remembered for the open list.
			self.appModule._colorDefaultWord = painted
		self.appModule._colorBox = self.windowHandle
		return _colorName(int(raw), painted if raw == "0" else self.appModule._colorDefaultWord)


class ColorItem(IAccessible):
	"""An item of a colour box's open list: the same names."""

	def _get_name(self):
		raw = (super().name or "").strip()
		if not raw.isdigit():
			return raw
		return _colorName(int(raw), self.appModule._colorDefaultWord)


def isColorItem(obj, app):
	if obj.role != controlTypes.Role.LISTITEM or not app._colorBox:
		return False
	if not (obj.name or "").strip().isdigit():
		return False
	# The open list belongs to the colour box last read (its drop-down list).
	return _user32.IsWindow(app._colorBox) and winUser.isWindowVisible(app._colorBox) and _droppedDown(app._colorBox)


__all__ = ["ColorBox", "ColorItem", "isColorBox", "isColorItem", "BarButton", "isBarButton", "LabelledControl", "MultiRenameRow", "controlLabel", "isMultiRenameRow"]
