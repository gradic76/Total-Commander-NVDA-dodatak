# Total Commander add-on for NVDA: global part, the add-on's settings in NVDA's Settings dialog.
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.

import addonHandler
import globalPluginHandler
import gui
import wx
from gui import guiHelper
from gui.settingsDialogs import NVDASettingsDialog, SettingsPanel

from . import insertProfile

addonHandler.initTranslation()


class TotalCommanderSettingsPanel(SettingsPanel):
	# The program's name, not translated.
	title = "Total Commander"

	def makeSettings(self, settingsSizer):
		helper = guiHelper.BoxSizerHelper(self, sizer=settingsSizer)
		self._labels = {
			# Translators: a choice for the Insert key that marks items in Total Commander.
			insertProfile.EXTENDED: _("Extended Insert (the numeric Insert stays the NVDA key)"),
			# Translators: a choice for the Insert key that marks items in Total Commander.
			insertProfile.NUMPAD: _("Numeric Insert (the extended Insert stays the NVDA key)"),
			# Translators: a choice for the Insert key that marks items in Total Commander.
			insertProfile.BOTH: _("Both Inserts (Caps Lock becomes the NVDA key)"),
			# Translators: a choice for the Insert key that marks items in Total Commander.
			insertProfile.NEITHER: _("Neither (press the NVDA key twice quickly to mark)"),
		}
		self._insertChoice = helper.addLabeledControl(
			# Translators: label of the choice of the Insert key in the add-on settings.
			_("&Insert key that marks items in Total Commander:"),
			wx.Choice,
			choices=[self._labels[c] for c in insertProfile.CHOICES],
		)
		self._initialChoice = insertProfile.currentChoice()
		self._insertChoice.SetSelection(insertProfile.CHOICES.index(self._initialChoice))
		self._restoreButton = helper.addItem(
			# Translators: button in the add-on settings.
			wx.Button(self, label=_("&Restore the Total Commander profile to the add-on's defaults")),
		)
		self._restoreButton.Bind(wx.EVT_BUTTON, self._onRestore)

	def _onRestore(self, evt):
		answer = gui.messageBox(
			# Translators: question before the Total Commander profile is restored.
			_(
				"All settings in the Total Commander configuration profile will be replaced "
				"by the add-on's defaults. Continue?",
			),
			"Total Commander",
			wx.YES_NO | wx.ICON_QUESTION,
			self,
		)
		if answer != wx.YES:
			return
		insertProfile.restoreDefaults()
		self._initialChoice = insertProfile.DEFAULT_CHOICE
		self._insertChoice.SetSelection(insertProfile.CHOICES.index(self._initialChoice))

	def onSave(self):
		choice = insertProfile.CHOICES[self._insertChoice.GetSelection()]
		# Only a change is written: saving the dialog must not recreate a profile the user deleted.
		if choice != self._initialChoice:
			insertProfile.writeProfile(choice)
			self._initialChoice = choice


class GlobalPlugin(globalPluginHandler.GlobalPlugin):

	def __init__(self):
		super().__init__()
		NVDASettingsDialog.categoryClasses.append(TotalCommanderSettingsPanel)

	def terminate(self):
		try:
			NVDASettingsDialog.categoryClasses.remove(TotalCommanderSettingsPanel)
		except ValueError:
			pass
		super().terminate()
