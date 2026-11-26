# Total Commander add-on for NVDA: folder tree (Ctrl+F8 and the Alt+F10 window)
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.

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

from .tc import *  # noqa: F401,F403


def _isTreeRow(row):
	"""The folder tree (Ctrl+F8) shows full paths ("C:", "C:\\Program Files", "\\\\Desktop")
	without columns; file names cannot hold "\\" or ":" (JAWS script, measured 2026-11-21)."""
	return "\t" not in row and ("\\" in row or row.endswith(":"))


def _treeParts(path):
	"""Path segments without empty ones (the leading "\\\\" of virtual folders, a trailing "\\")."""
	return [p for p in path.split("\\") if p]


def _treeParent(path):
	cut = path.rstrip("\\").rfind("\\")
	return path[:cut] if cut > 0 else ""


def _hasSubfolders(path):
	"""Through the file system; virtual and network paths ("\\\\...") are not checked."""
	if path.startswith("\\\\"):
		return False
	if path.endswith(":"):
		path += "\\"
	try:
		with os.scandir(path) as entries:
			return any(e.is_dir(follow_symlinks=False) for e in entries)
	except OSError:
		return False


class TreeItem(IAccessible):
	"""A folder in TC's tree. TC exposes no branch state, so open branches are learned from what
	is seen and pressed, as in the JAWS script: the parents of a visible item are open; an item
	followed directly by its subfolder is open; moving down to an item that is not its subfolder
	means it is closed; Right Arrow on a branch opens it, Left Arrow on an open branch closes it."""

	role = controlTypes.Role.TREEVIEWITEM

	def _get_path(self):
		raw = (super()._get_name() or "").strip()
		# In the Alt+F10 dialog only the first row is a drive ("C:\"); the others are relative to
		# it ("app\proba\lijevo", measured 2026-11-26).
		if self._inTreeDialog and ":" not in raw and not raw.startswith("\\\\"):
			try:
				root = (self.IAccessibleObject.accName(1) or "").strip()
			except Exception:
				root = ""
			if root:
				return root.rstrip("\\") + "\\" + raw
		return raw

	def _get__inTreeDialog(self):
		root = winUser.getAncestor(self.windowHandle, winUser.GA_ROOT)
		return bool(root) and winUser.getClassName(root) == _TREE_DIALOG_CLASS

	def _get__openSet(self):
		return self.appModule._treeOpen.setdefault(self.windowHandle, set())

	def _get_name(self):
		parts = _treeParts(self.path)
		return parts[-1] if parts else self.path

	def _get_states(self):
		states = set(super()._get_states())
		states -= {controlTypes.State.SELECTED, controlTypes.State.SELECTABLE}
		# In the Alt+F10 dialog every branch stays open and the arrows only move (author,
		# 2026-11-26: "collapsed" was said, Left Arrow changed nothing): no branch state there.
		path = self.path
		if self._inTreeDialog or not _isTreeRow(path):
			return states
		if path in self._openSet:
			states.add(controlTypes.State.EXPANDED)
		elif _hasSubfolders(path):
			states.add(controlTypes.State.COLLAPSED)
		return states

	def _get_positionInfo(self):
		# Virtual folders below the desktop have only a name, so no level.
		if not _isTreeRow(self.path):
			return {}
		level = len(_treeParts(self.path))
		return {"level": level} if level else {}

	def _learn(self):
		app = self.appModule
		path = self.path
		index = self.IAccessibleChildID
		parent = _treeParent(path)
		while parent:
			self._openSet.add(parent)
			parent = _treeParent(parent)
		previous, previousIndex = app._treePrevious.get(self.windowHandle, ("", -1))
		if previous and previous != path:
			if _treeParent(path) == previous:
				self._openSet.add(previous)
			elif index == previousIndex + 1:
				# The next line is not its subfolder: the previous item is closed (or a leaf).
				self._openSet.discard(previous)
		app._treePrevious[self.windowHandle] = (path, index)

	def reportFocus(self):
		app = self.appModule
		if app._isDuplicateFocus((self.windowHandle, self.IAccessibleChildID, self.path)):
			return
		key = app._treeKey
		# Right Arrow on a closed branch opens it and moves to its first subfolder at once
		# (JAWS script, 2026-11-21): the opening is said first.
		if (
			key and key[1] and time.monotonic() - key[3] < _TREE_KEY_SECONDS
			and _treeParent(self.path) == key[0] and key[0] not in self._openSet
		):
			parts = _treeParts(key[0])
			speech.speakMessage(f"{parts[-1] if parts else key[0]} {controlTypes.State.EXPANDED.displayString}")
		self._learn()
		if app._inViewQuiet():
			return
		super().reportFocus()

	def _treeKeyScript(self, gesture, opening):
		app = self.appModule
		if self._inTreeDialog:
			gesture.send()
			return
		app._treeKey = (self.path, opening, self.IAccessibleChildID, time.monotonic())
		gesture.send()
		core.callLater(_TREE_KEY_CHECK_MS, app._afterTreeKey, self.windowHandle)

	@script(gesture="kb:rightArrow")
	def script_treeOpen(self, gesture):
		self._treeKeyScript(gesture, True)

	@script(gesture="kb:leftArrow")
	def script_treeClose(self, gesture):
		self._treeKeyScript(gesture, False)



__all__ = ["TreeItem", "_hasSubfolders", "_isTreeRow", "_treeParent", "_treeParts"]
