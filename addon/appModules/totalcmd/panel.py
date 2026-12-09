# Total Commander add-on for NVDA: file panel rows and lists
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


_STATE_SYSTEM_SELECTED = 0x2
_SPACE_REPORT_MS = 150  # after Space, before reading the item's new state


def _stateWord(marked):
	"""NVDA's own words for a marked or unmarked item ("odabrano", "nije odabrano")."""
	state = controlTypes.State.SELECTED
	if marked:
		return state.displayString
	negative = getattr(state, "negativeDisplayString", "")
	if negative:
		return negative
	import builtins
	return builtins._("not selected")


def _isMarkedNow(pending):
	try:
		acc = getNVDAObjectFromEvent(pending["hwnd"], winUser.OBJID_CLIENT, 0).IAccessibleObject
		return bool(acc.accState(pending["child"]) & _STATE_SYSTEM_SELECTED)
	except Exception:
		return None


def markReport(pending):
	"""What is said for an item just marked or unmarked (as the JAWS script, author 2026-12-01):
	Insert: the item, then its new state, so the state is not heard as belonging to the next item;
	Space: the state, then the item, as on any marked item."""
	marked = _isMarkedNow(pending)
	if marked is None:
		return pending["name"]
	if marked == pending["was"]:
		# Nothing changed: Space typed into TC's command line (text already there), or Insert on
		# the last item that was already handled. Silence then, not a wrong state.
		return ""
	word = _stateWord(marked)
	return f"{pending['name']} {word}" if pending["kind"] == "insert" else f"{word} {pending['name']}"


class FileItem(IAccessible):
	"""A row in a file panel: TC gives the columns separated by tabs."""

	scriptCategory = CATEGORY

	def _get_row(self):
		return super()._get_name() or ""

	def _get_columns(self):
		return self.row.split("\t")

	def _get_isUpDir(self):
		return self.columns[0] == ".."

	def _get_values(self):
		"""The columns after the name, without TC's angle brackets ("<DIR>" was read as
		"less than DIR greater than", author 2026-11-26)."""
		return [_plain(v) for v in self.columns[1:]]

	def _get_isMarked(self):
		return controlTypes.State.SELECTED in super()._get_states()

	def _get_name(self):
		first = self.columns[0]
		if first == "..":
			main = _mainWindow(self.windowHandle)
			target = _parentName(_panelPath(main, _panelIndex(self.windowHandle)))
			return f".. {target}" if target else ".."
		# A marked item starts with NVDA's own word for the state, before the name (author,
		# 2026-11-26: the state at the end, after the name and before the position, came too late).
		if self.isMarked:
			return f"{controlTypes.State.SELECTED.displayString} {first}"
		return first

	def _get_states(self):
		# TC's marked files come as MSAA "selected", which NVDA does not say on the focused row,
		# while every unmarked row gets "not selected". The name carries the marking instead.
		states = set(super()._get_states())
		states -= {controlTypes.State.SELECTED, controlTypes.State.SELECTABLE}
		return states

	def _hasUpDir(self):
		try:
			first = self.IAccessibleObject.accName(1) or ""
		except Exception:
			return False
		return first.split("\t")[0] == ".."

	def _get_positionInfo(self):
		# Position without '..', like the JAWS script.
		if self.isUpDir:
			return {}
		try:
			count = self.IAccessibleObject.accChildCount
		except Exception:
			return {}
		offset = 1 if self._hasUpDir() else 0
		index = self.IAccessibleChildID - offset
		total = count - offset
		if index < 1 or total < 1:
			return {}
		return {"indexInGroup": index, "similarItemsInGroup": total}

	def reportFocus(self):
		app = self.appModule
		if app._isDuplicateFocus((self.windowHandle, self.IAccessibleChildID, self.row)):
			return
		main = _mainWindow(self.windowHandle)
		panel = _panelIndex(self.windowHandle)
		path = _panelPath(main, panel)
		previous = app._lastPath.get(self.windowHandle)
		app._lastPath[self.windowHandle] = path
		if app._inViewQuiet():
			app._lastList = self.windowHandle
			return
		# A new folder in the same panel: its path first. Entering a panel says only the row.
		if path and previous is not None and previous != path and app._lastList == self.windowHandle:
			speech.speakMessage(path)
		app._lastList = self.windowHandle
		# After Insert: the item just marked and its new state, then the item TC moved to; no
		# counts from the status bar and no waiting for it (JAWS script, author 2026-12-01: that
		# slowed down runs of 30 Inserts; the counts stay on NVDA+End). TC first raises focus again
		# on the item it just marked (measured 2026-11-26); that one is not said.
		pending = app._pendingMark
		if pending and pending["hwnd"] == self.windowHandle:
			if self.IAccessibleChildID == pending["child"] or pending["kind"] == "space":
				return
			app._pendingMark = None
			text = markReport(pending)
			if text:
				speech.speakMessage(text)
		super().reportFocus()

	def _isPendingMark(self):
		pending = self.appModule._pendingMark
		return bool(pending) and pending["hwnd"] == self.windowHandle

	def event_nameChange(self):
		# The item just marked changes its name (the state word); the add-on says the item and
		# its state itself. A folder whose size TC computes on Space changes its name too.
		if self._isPendingMark():
			return
		super().event_nameChange()

	def event_stateChange(self):
		if self._isPendingMark():
			return
		super().event_stateChange()

	def _startMark(self, kind, gesture):
		app = self.appModule
		if self.isUpDir:
			# ".." is never marked: only the item TC moves to is said.
			gesture.send()
			return
		app._pendingMark = {
			"hwnd": self.windowHandle, "child": self.IAccessibleChildID, "name": self.columns[0], "kind": kind,
			"was": self.isMarked,
		}
		gesture.send()
		# Space does not move; Insert on the last item does not either: said after a moment.
		delay = _SPACE_REPORT_MS if kind == "space" else _MARK_COUNT_FALLBACK_MS
		core.callLater(delay, app._endPendingMark, self.windowHandle)

	@script(
		# Translators: input help for Insert in a file panel (pressed twice quickly, NVDA passes it to TC).
		description=_("Pressed twice quickly, marks the item and moves to the next one, saying the item and its new state"),
		gestures=("kb:insert", "kb:numpadInsert"),
	)
	def script_markAndMove(self, gesture):
		# Both Inserts stay NVDA keys; NVDA passes a double press to TC, and the script still runs
		# then (measured 2026-12-06, tests\faza3\46). No setting and no configuration profile any
		# more (author, 2026-12-06: the same for both screen readers). With another NVDA key
		# (Caps Lock only), a single Insert reaches TC and is handled here too.
		self._startMark("insert", gesture)

	@script(gesture="kb:space")
	def script_markSpace(self, gesture):
		# Space marks without moving (the usual way, author 2026-12-01): the state and the item;
		# without the position, and "not selected" when the mark is removed (it was silent).
		self._startMark("space", gesture)

	def _atEdge(self, toEnd):
		try:
			count = self.IAccessibleObject.accChildCount
		except Exception:
			return False
		index = self.IAccessibleChildID
		return index >= count if toEnd else index <= 1

	# At the first or last item TC raised focus on the same item again and NVDA repeated its name
	# (author, 2026-11-28); JAWS plays a sound there instead.
	@script(gesture="kb:downArrow")
	def script_nextItem(self, gesture):
		if self._atEdge(True):
			_sound("edge")
			return
		gesture.send()

	@script(gesture="kb:upArrow")
	def script_previousItem(self, gesture):
		if self._atEdge(False):
			_sound("edge")
			return
		gesture.send()

	@script(
		# Translators: input help for NVDA+up arrow in a file panel.
		description=_("Reports the whole row of the focused item and its position"),
		gestures=("kb(desktop):NVDA+upArrow", "kb(laptop):NVDA+l"),
	)
	def script_reportRow(self, gesture):
		values = [v for v in [self.columns[0]] + self.values if v]
		seq = [", ".join(values)]
		# getPropertiesSpeech takes the position as positionInfo_<key> arguments.
		position = {f"positionInfo_{k}": v for k, v in self.positionInfo.items()}
		seq.extend(speech.getPropertiesSpeech(reason=controlTypes.OutputReason.QUERY, **position))
		speech.speak(seq)

	@script(
		# Translators: input help for Alt+1 to Alt+9 in a file panel.
		description=_("Reports a column after the name (Alt+1 to Alt+9); pressed twice, shows all columns"),
		gestures=[f"kb:alt+{n}" for n in range(1, 10)],
	)
	def script_reportColumn(self, gesture):
		number = int(gesture.mainKeyName)
		values = self.values
		columns = [self.columns[0]] + values
		main = _mainWindow(self.windowHandle)
		titles = _headerTitles(main, _panelIndex(self.windowHandle))
		# The name column may hold the extension too, so titles are matched from the right.
		titles = titles[-len(values):] if values and len(titles) >= len(values) else [""] * len(values)
		if scriptHandler.getLastScriptRepeatCount() == 1:
			allTitles = [""] + titles
			lines = [f"{t}: {v}" if t else v for t, v in zip(allTitles, columns)]
			ui.browseableMessage("\n".join(lines), CATEGORY)
			return
		if number > len(values):
			# Translators: when there is nothing to report, e.g. no such column.
			ui.message(_("Not available"))
			return
		title = titles[number - 1]
		value = values[number - 1]
		# A column that exists but holds no letter or digit ("----" for a folder's attributes)
		# was silent, which could mean anything (author, 2026-11-26): NVDA's own word for blank.
		if not any(c.isalnum() for c in value):
			value = _nvdaBlank()
		ui.message(f"{title}: {value}" if title else value)


class PanelList(IAccessible):
	"""A panel's list itself ("LEFT list"): quiet right after a view change, like its items.
	With more than one folder tab, the active tab after TC's panel name ("DESNO, Tab 2"), so moving
	between the panels tells which tab is there (author, 2026-12-09)."""

	def _get_name(self):
		name = super()._get_name() or ""
		from .tabs import panelTabs, tabNumber
		main = _mainWindow(self.windowHandle)
		count, current, locked = panelTabs(main, _panelIndex(self.windowHandle)) if main else (1, 0, False)
		return f"{name.strip()}, {tabNumber(current + 1, locked)}" if count > 1 and name else name

	def reportFocus(self):
		if self.appModule._inViewQuiet():
			return
		super().reportFocus()

	def _get_isPresentableFocusAncestor(self):
		# NVDA says the list as the new item's ancestor ("LEFT list") when TC rebuilds it.
		if self.appModule._inViewQuiet():
			return False
		return super().isPresentableFocusAncestor



__all__ = ["FileItem", "PanelList", "markReport"]
