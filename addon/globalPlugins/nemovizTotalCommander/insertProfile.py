# Total Commander add-on for NVDA: the configuration profile that NVDA switches on in TC.
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# Insert marks files in TC, but both Inserts are NVDA keys by default. In the profile, the Insert
# that marks is not an NVDA key, so it reaches TC (measured 2026-11-26). The profile holds only
# what the add-on puts there; everything else comes from the user's own settings. The user may
# change or delete it; the add-on settings can restore it (author, 2026-11-26).

import os

import config
import globalVars
from logHandler import log

PROFILE_NAME = "Total Commander"
TRIGGERS = ("app:totalcmd64", "app:totalcmd")
_MARKER = "nemovizTotalCommander-profile.done"

CAPS_LOCK = 1
NUMPAD_INSERT = 2
EXTENDED_INSERT = 4

# Which Insert marks items in TC, as in the JAWS script's Quick Settings.
EXTENDED, NUMPAD, BOTH, NEITHER = "extended", "numpad", "both", "neither"
CHOICES = (EXTENDED, NUMPAD, BOTH, NEITHER)
# Space is the usual way to mark; Insert is an advanced choice, off by default (JAWS script,
# author 2026-12-01). A choice the user saved stays: it is read from the profile.
DEFAULT_CHOICE = NEITHER


def _configPath():
	return globalVars.appArgs.configPath


def profileFile():
	return os.path.join(_configPath(), "profiles", PROFILE_NAME + ".ini")


def profileExists():
	return os.path.exists(profileFile())


def _baseKeys():
	"""The user's own NVDA keys (base configuration), as a bit mask."""
	base = config.conf.profiles[0]
	try:
		return int(base.get("keyboard", {}).get("NVDAModifierKeys", 6))
	except (TypeError, ValueError):
		return 6


def keysFor(choice):
	"""NVDA keys in TC for a choice, starting from the user's own; never none at all."""
	base = _baseKeys()
	if choice == NUMPAD:
		keys = base & ~NUMPAD_INSERT
		return keys or EXTENDED_INSERT
	if choice == BOTH:
		return CAPS_LOCK
	if choice == NEITHER:
		return base | NUMPAD_INSERT | EXTENDED_INSERT
	keys = base & ~EXTENDED_INSERT
	return keys or NUMPAD_INSERT


def _readKeys():
	"""NVDA keys set in the profile, or None (no profile, or the profile does not set them)."""
	if not profileExists():
		return None
	profile = _cachedProfile()
	try:
		if profile is None:
			from configobj import ConfigObj
			profile = ConfigObj(profileFile(), encoding="UTF-8")
		value = profile.get("keyboard", {}).get("NVDAModifierKeys")
		return int(value) if value is not None else None
	except Exception:
		log.debugWarning("Total Commander add-on: could not read the profile", exc_info=True)
		return None


def currentChoice():
	"""The choice the profile now reflects; the default when there is no profile."""
	keys = _readKeys()
	if keys is None:
		return DEFAULT_CHOICE
	extendedFree = not keys & EXTENDED_INSERT
	numpadFree = not keys & NUMPAD_INSERT
	if extendedFree and numpadFree:
		return BOTH
	if numpadFree:
		return NUMPAD
	if extendedFree:
		return EXTENDED
	return NEITHER


def _cachedProfile():
	"""NVDA's loaded copy of the profile, if any: changing only the file would let NVDA
	keep and later save its stale copy."""
	cache = getattr(config.conf, "_profileCache", None)
	if cache is None:
		return None
	return cache.get(PROFILE_NAME)


def _ensureTriggers():
	triggers = config.conf.triggersToProfiles
	changed = False
	for trigger in TRIGGERS:
		if trigger not in triggers:  # a trigger of the user's own stays as it is
			triggers[trigger] = PROFILE_NAME
			changed = True
	if changed:
		config.conf.saveProfileTriggers()


def writeProfile(choice, replaceAll=False):
	"""Puts the keys for a choice into the profile; replaceAll empties the profile first
	(restoring the add-on's defaults). Creates the profile and its triggers when missing."""
	keys = keysFor(choice)
	path = profileFile()
	profile = _cachedProfile() if os.path.exists(path) else None
	if profile is not None:
		if replaceAll:
			for key in list(profile.keys()):
				if key != "schemaVersion":
					del profile[key]
		if "keyboard" not in profile:
			profile["keyboard"] = {}
		profile["keyboard"]["NVDAModifierKeys"] = keys
		profile.write()
		# If the profile is active now, NVDA must re-read the merged settings.
		if any(p is profile for p in config.conf.profiles):
			config.conf._handleProfileSwitch()
	elif os.path.exists(path) and not replaceAll:
		from configobj import ConfigObj
		profile = ConfigObj(path, encoding="UTF-8")
		if "keyboard" not in profile:
			profile["keyboard"] = {}
		profile["keyboard"]["NVDAModifierKeys"] = keys
		profile.write()
	else:
		os.makedirs(os.path.dirname(path), exist_ok=True)
		with open(path, "w", encoding="utf-8") as f:
			f.write(f"[keyboard]\n\tNVDAModifierKeys = {keys}\n")
	_ensureTriggers()
	log.info(f"Total Commander add-on: profile {PROFILE_NAME!r} set to {choice} (NVDA keys {keys})")


def restoreDefaults():
	writeProfile(DEFAULT_CHOICE, replaceAll=True)


def ensureOnFirstRun():
	"""Creates the profile the first time TC is used. Never again after that, so a profile the
	user deleted stays deleted until restored from the add-on settings. A profile of the same
	name, or the user's own trigger for TC, is left alone."""
	try:
		marker = os.path.join(_configPath(), _MARKER)
		if os.path.exists(marker):
			return
		triggers = config.conf.triggersToProfiles
		if not profileExists() and not any(t in triggers for t in TRIGGERS):
			writeProfile(DEFAULT_CHOICE)
		with open(marker, "w", encoding="utf-8") as f:
			f.write("The Total Commander add-on created or found its configuration profile.\n")
	except Exception:
		log.error("Total Commander add-on: could not create the configuration profile", exc_info=True)
