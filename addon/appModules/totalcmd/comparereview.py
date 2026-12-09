# Total Commander add-on for NVDA: the review of Compare by content (Alt+Shift+V).
# Design and project: Nemoguća vizija. Code: Claude (Anthropic). GPL-2.0, see LICENSE.txt.
#
# TC decides what differs (with its options: ignore spaces, frequent lines, case); the add-on only
# reads what TC shows (author, 2026-11-29). Measured 2026-11-29 (tests\faza3\34, 35): the panes
# hold "number:text" rows; TC paints the number of a differing row and the changed characters in
# its difference colour (red), which NVDA's display model keeps. The display model holds only the
# visible rows, so the left pane is scrolled page by page with WM_VSCROLL (the right one follows)
# and put back where it was; the current difference does not move. Rows are paired by height on
# the screen, because TC aligns the panes and leaves a side empty for inserted lines.

import ctypes
import html
import re
from ctypes import wintypes

import addonHandler
import core
import textInfos
import ui
import winUser
from NVDAObjects.window import Window
from displayModel import DisplayModelTextInfo

from .tc import *  # noqa: F401,F403
from .compare import _compareParts, _editText

addonHandler.initTranslation()

_WM_VSCROLL = 0x0115
_SB_LINEDOWN, _SB_PAGEDOWN, _SB_TOP, _SB_ENDSCROLL = 1, 3, 6, 8
_SCROLL_MS = 100  # after a scroll, before drawing again
_PAINT_MS = 150  # after drawing, before reading the display model
_MAX_PAGES = 400  # a limit for very long files; the review says when it was reached
_ROW = re.compile(r"^\s*(\d+):(.*)$")
# A row of TC's binary view: "040: 00 09 70 48 59 73 00 00 |..pHYs.." (the part after the number).
_HEX = re.compile(r"^\s*[0-9A-F]{2}( [0-9A-F]{2})* *\|")


class _SCROLLINFO(ctypes.Structure):
	_fields_ = [("cbSize", wintypes.UINT), ("fMask", wintypes.UINT), ("nMin", ctypes.c_int), ("nMax", ctypes.c_int),
		("nPage", wintypes.UINT), ("nPos", ctypes.c_int), ("nTrackPos", ctypes.c_int)]


def _scrollPos(hwnd):
	si = _SCROLLINFO(ctypes.sizeof(_SCROLLINFO), 0x17)
	ctypes.windll.user32.GetScrollInfo(hwnd, 1, ctypes.byref(si))
	return si.nPos


class _AllFormats(dict):
	"""Format settings for the display model: only the colour is wanted."""

	def __missing__(self, key):
		return False


def _paneRows(pane):
	"""[(top, number, text, numberColour, [(colour, chunk)])] of the pane's visible rows."""
	formats = _AllFormats(reportColor=True)
	rows = []
	try:
		obj = Window(windowHandle=pane)  # kept alive: the TextInfo holds a weak reference
		info = DisplayModelTextInfo(obj, textInfos.POSITION_FIRST)
		for _i in range(500):
			line = info.copy()
			line.expand(textInfos.UNIT_LINE)
			chunks = []
			colour = None
			for item in line.getTextWithFields(formats):
				if isinstance(item, textInfos.FieldCommand) and item.command == "formatChange":
					colour = str(item.field.get("color"))
				elif isinstance(item, str) and item.strip("\r\n"):
					chunks.append((colour, item.strip("\r\n")))
			match = _ROW.match("".join(c for _colour, c in chunks))
			if match:
				try:
					top = line.boundingRects[0].top
				except Exception:
					top = len(rows)
				numberColour = next((col for col, c in chunks if c.strip()), None)
				rows.append((top, int(match.group(1)), match.group(2), numberColour, chunks))
			if not info.move(textInfos.UNIT_LINE, 1):
				break
	except Exception:
		pass
	return rows


def _fileLines(path):
	"""The lines of a file on disk, decoded as TC shows it (BOM, else UTF-8, else the Windows
	code page); [] when it cannot be read (FTP, archives). The panes are only as wide as the
	window, so a long line was cut there (measured 2026-11-29): TC numbers the lines of the
	files, and the add-on takes the whole line from the file by that number."""
	try:
		with open(path, "rb") as f:
			data = f.read(50 * 1024 * 1024)
	except (OSError, ValueError):
		return []
	for bom, codec in ((b"\xef\xbb\xbf", "utf-8"), (b"\xff\xfe", "utf-16-le"), (b"\xfe\xff", "utf-16-be")):
		if data.startswith(bom):
			return data[len(bom):].decode(codec, "replace").splitlines()
	try:
		return data.decode("utf-8").splitlines()
	except UnicodeDecodeError:
		return data.decode("mbcs", "replace").splitlines()


class _Collector:
	"""Scrolls the panes from the top to the end, collects the differing rows, puts the panes
	back and shows the review."""

	def __init__(self, root):
		self.root = root
		panes, _diff, status, edits = _compareParts(root)
		self.left, self.right = (panes + [0, 0])[:2]
		self.status = winUser.getWindowText(status).strip() if status else ""
		self.paths = [_editText(e) for e in edits[:2]]
		self.start = _scrollPos(self.left) if self.left else 0
		self.rows = {}  # (left number, right number) -> row pair
		self.pages = 0
		self.lastPos = None
		self.complete = True
		self.binary = False

	def run(self):
		if not self.left or not self.right:
			return False
		winUser.sendMessage(self.left, _WM_VSCROLL, _SB_TOP, 0)
		core.callLater(_SCROLL_MS, self._paint)
		return True

	def _paint(self):
		for w in (self.left, self.right):
			_user32.RedrawWindow(w, None, None, _RDW_INVALIDATE | _RDW_UPDATENOW | _RDW_ALLCHILDREN)
		core.callLater(_PAINT_MS, self._read)

	def _read(self):
		self._collect()
		pos = _scrollPos(self.left)
		self.pages += 1
		if self.binary or pos == self.lastPos or self.pages >= _MAX_PAGES:
			self.complete = pos == self.lastPos
			self._finish()
			return
		self.lastPos = pos
		winUser.sendMessage(self.left, _WM_VSCROLL, _SB_PAGEDOWN, 0)
		core.callLater(_SCROLL_MS, self._paint)

	def _collect(self):
		left, right = _paneRows(self.left), _paneRows(self.right)
		if left and sum(bool(_HEX.match(r[2])) for r in left) * 2 > len(left):
			# Binary files (images, Word, archives): TC shows bytes in hex, which tell a listener
			# nothing (measured 2026-11-29); the review gives only TC's count.
			self.binary = True
			return
		colours = [r[3] for r in left + right]
		if not colours:
			return
		# The ordinary colour of the row numbers is the most common one; any other is TC's
		# difference colour (red by default, but TC lets the user choose).
		ordinary = max(set(colours), key=colours.count)
		height = max(1, min((b[0] - a[0] for a, b in zip(left, left[1:]) if b[0] > a[0]), default=16))
		for top in sorted({r[0] for r in left + right}):
			l = next((r for r in left if abs(r[0] - top) < height / 2), None)
			r = next((r for r in right if abs(r[0] - top) < height / 2), None)
			if (l and l[0] != top) or (not l and r and r[0] != top):
				continue  # the same row, already taken at the other side's height
			if not any(x and x[3] != ordinary for x in (l, r)):
				continue
			key = (l[1] if l else None, r[1] if r else None)
			if key in self.rows:
				continue
			diff = next(x[3] for x in (l, r) if x and x[3] != ordinary)
			self.rows[key] = (
				(l[1], l[2], None) if l else None,
				(r[1], r[2], None) if r else None,
			)

	def _finish(self):
		winUser.sendMessage(self.left, _WM_VSCROLL, _SB_TOP, 0)
		for _i in range(self.start):
			winUser.sendMessage(self.left, _WM_VSCROLL, _SB_LINEDOWN, 0)
		winUser.sendMessage(self.left, _WM_VSCROLL, _SB_ENDSCROLL, 0)
		_showReview(self)


def _groups(rows):
	"""Consecutive differing rows as one difference, as TC counts them."""
	groups = []
	previous = None
	for key in sorted(rows, key=lambda k: (k[0] if k[0] is not None else k[1], k[1] or 0)):
		follows = previous and any(
			a is not None and b is not None and a == b + 1 for a, b in zip(key, previous))
		if not follows:
			groups.append([])
		groups[-1].append(rows[key])
		previous = key
	return groups


def _fullText(row, lines):
	"""The whole line from the file, or the pane's (possibly cut) text when the file is not
	readable."""
	number, text, _parts = row
	# A row changed in Edit mode (Copy <- or ->) has the number 0 and is not saved yet: the pane's
	# text then (measured 2026-11-29, tests\faza3\39).
	if lines and number > 0:
		return lines[number - 1] if number <= len(lines) else ""
	return text


def _side(label, row, lines):
	if not row:
		return f"<p>{html.escape(label)}: {html.escape(_nvdaBlank())}</p>"
	text = _fullText(row, lines)
	if row[0] == 0:
		# Translators: a side of the compare review whose row was changed in Edit mode and not saved yet.
		label = _("{side}, changed").format(side=label)
		return f"<p>{html.escape(label)}: {html.escape(text.strip() or _nvdaBlank())}</p>"
	return f"<p>{html.escape(label)} {row[0]}: {html.escape(text.strip() or _nvdaBlank())}</p>"


_TOKEN = re.compile(r"\w+|[^\w\s]")


def _changes(leftText, rightText):
	"""What differs within a row TC marked, always said (author, 2026-11-29: always or never,
	no rules; case and punctuation are what the ear misses). TC decides which rows differ; here
	only words and signs of the two lines are compared, spaces left out."""
	import difflib
	lt, rt = list(_TOKEN.finditer(leftText)), list(_TOKEN.finditer(rightText))

	def span(text, tokens, i, j):
		return text[tokens[i].start():tokens[j - 1].end()] if j > i else ""

	parts = []
	matcher = difflib.SequenceMatcher(None, [t.group() for t in lt], [t.group() for t in rt], autojunk=False)
	for op, i1, i2, j1, j2 in matcher.get_opcodes():
		old, new = span(leftText, lt, i1, i2), span(rightText, rt, j1, j2)
		if op == "replace":
			# Translators: one change within a row, e.g. "brod, to: nova rijec".
			parts.append(_("{old}, to: {new}").format(old=old, new=new))
		elif op == "insert":
			# Translators: words only in the right line, e.g. "only on the right: ali drukcije".
			parts.append(_("only on the right: {words}").format(words=new))
		elif op == "delete":
			# Translators: words only in the left line.
			parts.append(_("only on the left: {words}").format(words=old))
	if not parts:
		# Translators: a row TC marks although its words and signs are the same.
		parts.append(_("spaces only"))
	# Translators: the differences within a row, e.g. "Difference: brod, to: nova rijec" (author, 2026-12-09: "Difference", not "Changed", as in the JAWS script).
	return _("Difference: {changes}").format(changes="; ".join(parts))


def _showReview(collector):
	title = winUser.getWindowText(collector.root).strip()
	body = f"<h1>{html.escape(title)}</h1>"
	if len(collector.paths) == 2:
		# Translators: the full paths of the two sides, at the top of the review.
		body += f"<p>{html.escape(_('Left: {path}').format(path=collector.paths[0]))}</p>"
		body += f"<p>{html.escape(_('Right: {path}').format(path=collector.paths[1]))}</p>"
	if collector.status:
		body += f"<p>{html.escape(collector.status)}</p>"
	# Translators: under the count of the compare review: the rows are read from TC's panes.
	body += f"<p>{html.escape(_('The differences are the ones Total Commander marks, with its options.'))}</p>"
	if collector.binary:
		# Translators: the compare review of binary files (images, documents, archives).
		body += f"<p>{html.escape(_('Binary files: Total Commander compares them byte by byte; the differences are not shown here.'))}</p>"
		ui.browseableMessage(body, title, isHtml=True)
		return
	if not collector.complete:
		# Translators: when the file was too long to be read to the end.
		body += f"<p>{html.escape(_('Only the beginning of the files was read.'))}</p>"
	# Translators: the sides in the compare review.
	leftLabel, rightLabel = _("Left"), _("Right")
	leftLines, rightLines = (_fileLines(p) for p in (collector.paths + ["", ""])[:2])
	# Rows empty on both sides (the empty line TC shows after the last one) are no difference.
	rows = {
		key: pair for key, pair in collector.rows.items()
		if (pair[0] and _fullText(pair[0], leftLines).strip()) or (pair[1] and _fullText(pair[1], rightLines).strip())
	}
	for n, group in enumerate(_groups(rows), 1):
		numbers = [row[0][0] if row[0] else row[1][0] for row in group]
		# Translators: a heading of the compare review, e.g. "Difference 2, line 45" or "lines 45 to 47".
		where = _("line {n}").format(n=numbers[0]) if len(numbers) == 1 else _("lines {first} to {last}").format(
			first=numbers[0], last=numbers[-1])
		body += f"<h2>{html.escape(_('Difference {n}, {where}').format(n=n, where=where))}</h2>"
		for leftRow, rightRow in group:
			body += _side(leftLabel, leftRow, leftLines) + _side(rightLabel, rightRow, rightLines)
			bothTexts = leftRow and rightRow and _fullText(leftRow, leftLines).strip() and _fullText(rightRow, rightLines).strip()
			# The same text on both sides after Copy in Edit mode: TC marks the row until the next
			# comparison, but nothing differs any more.
			same = bothTexts and _fullText(leftRow, leftLines) == _fullText(rightRow, rightLines)
			change = _changes(_fullText(leftRow, leftLines), _fullText(rightRow, rightLines)) if bothTexts and not same else ""
			if change:
				body += f"<p>{html.escape(change)}</p>"
	ui.browseableMessage(body, title, isHtml=True)


def compareReview(root):
	"""Starts reading the panes; the review opens when they have been read."""
	return _Collector(root).run()


__all__ = ["compareReview"]
