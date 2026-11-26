# Total Commander add-on for NVDA: drive menu and drive box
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


# --- Drive menu (Alt+F1, Alt+F2) and the drive box of a panel --------------------------------

# TC's items are "[-c-]" for a drive, "[-+-]", "[-*-]" and "[-\-]" for This PC, Documents and
# Network; their labels are painted in a way screen readers cannot read (JAWS script,
# 2026-11-17). The names are asked from the Windows shell, as Explorer shows them.
_DRIVE_ITEM = re.compile(r"^\[-(.)-\]$")
_SHELL_FOLDERS = {"+": 17, "*": 5, "\\": 18}  # ssfDrives, ssfPersonal, ssfNetwork
_DRIVE_NAME_SECONDS = 30
_driveNames = {}


def _driveName(key):
	cached = _driveNames.get(key)
	if cached and time.monotonic() - cached[1] < _DRIVE_NAME_SECONDS:
		return cached[0]
	name = ""
	try:
		import comtypes.client
		shell = comtypes.client.CreateObject("Shell.Application", dynamic=True)
		if key in _SHELL_FOLDERS:
			name = shell.NameSpace(_SHELL_FOLDERS[key]).Title
		elif key.isalpha():
			item = shell.NameSpace(_SHELL_FOLDERS["+"]).ParseName(f"{key}:\\")
			label = item.Name if item else ""
			suffix = f" ({key.upper()}:)"
			if label.endswith(suffix):
				label = label[: -len(suffix)]
			name = f"{key} {label}" if label else key
	except Exception:
		name = ""
	_driveNames[key] = (name, time.monotonic())
	return name


def _driveText(raw):
	match = _DRIVE_ITEM.match((raw or "").strip())
	if not match:
		return None
	return _driveName(match.group(1)) or None


class DriveItem(IAccessible):
	"""An item of the drive menu: the drive letter and its label, or the special folder's name."""

	def _get_name(self):
		raw = super()._get_name()
		return _driveText(raw) or raw


class DriveBox(IAccessible):
	"""The drive box of a panel (Alt+F1 opens it): its value is the current drive."""

	def _get_value(self):
		raw = super()._get_value()
		return _driveText(raw) or raw



__all__ = ["DriveBox", "DriveItem", "_DRIVE_ITEM", "_DRIVE_NAME_SECONDS", "_SHELL_FOLDERS", "_driveName", "_driveNames", "_driveText"]
