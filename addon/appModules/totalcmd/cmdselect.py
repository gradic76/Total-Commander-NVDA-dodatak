# Total Commander add-on for NVDA: the Choose command dialog (TCmdSelForm), opened by the picture
# button beside a Command field (Start menu, button bar).
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Measured 2026-12-09 (tests\faza3\56, 57): two lists, Category and Command (LCLListBox), and the
# Filter field. TC refills the command list on every change of category and raises a focus event
# for it; in NVDA the focus stayed in the categories (JAWS lost it). NVDA said an item twice on
# entering a list, a command as "cm_LeftComments<tab>100<tab>Lijevo: Prikaži komentare", no
# position, and nothing at the edges. As in the JAWS script (2026-12-09): the command and its
# description without TC's internal number, the position, the edge sound.

import winUser
from NVDAObjects.IAccessible import IAccessible
from scriptHandler import script

from .tc import *  # noqa: F401,F403

CMD_SELECT_CLASS = "TCmdSelForm"


def isCmdSelectItem(obj):
	if not isinstance(obj, IAccessible) or obj.windowClassName != _LIST_CLASS or not obj.IAccessibleChildID:
		return False
	root = winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT)
	return winUser.getClassName(root) == CMD_SELECT_CLASS


class CmdSelectItem(IAccessible):

	def _get_name(self):
		raw = super()._get_name() or ""
		parts = raw.split("\t")
		if len(parts) >= 3:
			# "cm_Name<tab>number<tab>description": the command and its description.
			return f"{parts[0]}, {parts[2]}"
		return raw.replace("\t", ", ")

	def _get_positionInfo(self):
		try:
			count = self.IAccessibleObject.accChildCount
		except Exception:
			return {}
		if count < 1 or self.IAccessibleChildID < 1:
			return {}
		return {"indexInGroup": self.IAccessibleChildID, "similarItemsInGroup": count}

	def reportFocus(self):
		if self.appModule._isDuplicateFocus((self.windowHandle, self.IAccessibleChildID, self.name)):
			return
		super().reportFocus()

	def _atEdge(self, toEnd):
		try:
			count = self.IAccessibleObject.accChildCount
		except Exception:
			return False
		index = self.IAccessibleChildID
		return index >= count if toEnd else index <= 1

	@script(gestures=("kb:downArrow", "kb:end", "kb:pageDown"))
	def script_toEnd(self, gesture):
		if self._atEdge(True):
			_sound("edge")
			return
		gesture.send()

	@script(gestures=("kb:upArrow", "kb:home", "kb:pageUp"))
	def script_toStart(self, gesture):
		if self._atEdge(False):
			_sound("edge")
			return
		gesture.send()


__all__ = ["CMD_SELECT_CLASS", "CmdSelectItem", "isCmdSelectItem"]
