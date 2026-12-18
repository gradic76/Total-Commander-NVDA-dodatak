# Blind Commander by Nemoviz

JAWS scripts and an NVDA add-on for Total Commander. README, shared by both projects. Translated from the Croatian original, docs\readme-hr.md.

## What it is

Scripts for JAWS and an add-on for NVDA that make Total Commander fully usable with a screen reader. They work with Total Commander in any interface language and with its factory settings. They do not change Total Commander's settings.

The scripts and the add-on work the same way and use the same keys. Where the keys differ, the manual gives them separately for each screen reader.

## What it brings

- File panels: the arrow keys read only the item name, the other data are on Alt+1 to Alt+9. Marking is always heard.
- Folder tabs, the list of tabs and the folder history: you always know which tab you are on and where.
- Total Commander's dialogs: questions and confirmations are heard as soon as they open, and a whole dialog can be read with one shortcut.
- Copying, moving and deleting: progress on request and every 25 seconds, without constant percentages.
- Lister (F3): view mode, searching and the position in the file.
- Compare by content, synchronize dirs and multi-rename: readable, and each has a review of the whole result in a virtual window (Alt+Shift+V).
- Unnamed controls now have their proper names, with a few exceptions.

## What you need

- Total Commander 11, 64-bit. The scripts and the add-on were made on it; try earlier versions at your own risk.
- If you use JAWS: JAWS 2025 or later.
- If you use NVDA: NVDA 2026.1 or later; older versions at your own risk. The add-on also works with 32-bit Total Commander.

## Installation

There is no installer yet. The plan is that it offers three check boxes: JAWS, NVDA and the recommended Total Commander settings, and installs one, two or all of them. For JAWS it finds the installed versions of JAWS 2025 and later and puts the scripts into each. For NVDA it hands the add-on to NVDA, which installs it the usual way. The recommended settings are optional: a list of the changes is shown first, and the existing settings file is saved as a copy.

If you use NVDA: the add-on cannot work together with other Total Commander add-ons. Disable or remove them before installing.

## Language

What the screen reader says that comes from Total Commander follows Total Commander's language. The scripts' and the add-on's own messages exist in 21 languages: the 19 that come with Total Commander, plus Croatian and Serbian.

- If you use JAWS: you choose the language of the messages in Quick Settings (Insert+V).
- If you use NVDA: the messages follow NVDA's language.

## Help

- If you use JAWS: Insert+F1 gives help for the place you are in, Insert+H the list of script keys, and Insert+F1 pressed twice quickly general help.
- If you use NVDA: the add-on's help is in the add-on manager, and the keys can be changed in NVDA under Preferences, Input gestures, category Total Commander.

The whole manual: [manual-en.md](manual-en.md).

## Let us know

The dialogs of Total Commander plugins are mostly ordinary Windows dialogs, which the screen reader reads by itself. If you come across a part of Total Commander or of a plugin that is not read, [let us know](mailto:support@nemoviz.org).

## Authors and licence

Design and project: Nemoguća vizija. Coding: Claude (Anthropic).

JAWS scripts: MIT licence. NVDA add-on: GPL-2.0 licence.
