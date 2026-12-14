#!/usr/bin/env python3
"""Validate a ProductSage content import file for the Sage_AI KB Showcase Page Posts skill.

Usage:
  python3 -I validate_import.py FILE --cta-file CTA.txt [options]

The file holds one post, or a batch of up to 60 posts, each made from one Knowledge Base article. Each
body has six elements in this order: Hook, Curated From, Commentary, Key Points, Credit, Call to Action.
The Call to Action must equal the text in CTA.txt, which holds the Call to Action text from the Content
Profile. No body holds an @ sign. The Credit carries no tag.

Exit status: 0 when nothing failed, 1 when one or more checks failed, 2 when the file could not be read.
The script only reads the file. It never changes it.

Failures stop delivery. Warnings are read and judged.

Options:
  --sentence-limit N      A body sentence with N or more words fails. Default 0, which is off. A sentence
                          of 40 words or more warns whatever this is set to.
  --allow-tell WORD       A word or phrase from the tells list that the Product Owner really uses. Repeat as needed.
  --forbid TEXT           A name or word that must not appear in a title, body, or notes. Use it for each name
                          the Product Owner asked to keep out. Repeat as needed.
  --cta-file PATH         The Call to Action text from the Content Profile. Required.
  --max-items N           Fail when the file holds more than N items. Default 60, the host's limit.
  --existing-titles PATH  A text file with one title per line, the titles already on the property. Fail
                          when a post repeats one, because a duplicate title refuses the whole file.
  --max-bytes N           Fail when the file is longer than N bytes. Default 240000, the host's limit.
"""
import argparse
import json
import re
import sys
import unicodedata
from datetime import date

SCHEMA_VERSION = "1.0"
MAX_ITEMS = 60
MAX_BYTES = 240000
HOST_REFUSES = "@import"
CONTENT_TYPES = {"Article", "Carousel", "Post", "Thread", "Video", "Other"}
ENVELOPE_FIELDS = {
    "schema_version", "account_id", "property", "step", "content_type", "project_number",
    "item_count", "generated_on", "generated_by", "items",
}
ENVELOPE_REQUIRED = ["schema_version", "account_id", "property", "step", "content_type", "item_count", "items"]
ITEM_FIELDS = {
    "item_ref", "title", "body", "notes", "media_source_url", "media_url", "media_source_code",
    "schedule_date", "posted_date", "posted_url",
}
URL_FIELDS = ["media_source_url", "media_url", "posted_url"]
DATE_FIELDS = ["schedule_date", "posted_date"]

# Length and shape limits for a body. LinkedIn allows 3000 characters.
BODY_MAX_CHARS = 3000
BODY_WARN_HIGH = 2200
BODY_WARN_LOW = 250
HOOK_MAX_CHARS = 180
SENTENCE_WARN_WORDS = 40
# Batch overlap: two posts that share a run of this many words, or that open or close alike.
OVERLAP_RUN = 8
LEAD_WORDS = 4

# The character library. Keep this in step with references/style-guide.md.
CHARACTER_LIBRARY = set(
    "→←↑↓↔↩↪⇨⇒◦▸□▷"
    "✦✧✩✶✱―─═✓✔✗✘○"
    "◉●◎⚪⚫▹▻⋆➤"
)
LIST_SYMBOLS = CHARACTER_LIBRARY - {"―", "─", "═"}
CURLY_QUOTES = set("‘’“”")
EM_EN = (chr(0x2014), chr(0x2013))

EMOTICON = re.compile(r"(?<!\w)[:;=8][\-o^']?[)(DPpOo/\\|](?!\w)")
HTML_TAG = re.compile(r"</?[A-Za-z][^>]*>|<!--|<!DOCTYPE", re.I)
HEADING = re.compile(r"^\s{0,3}#{1,6}\s", re.M)
HYPHEN_LIST = re.compile(r"^\s*[-+]\s+\S", re.M)
NUMBER_LIST = re.compile(r"^\s*\d+[.)]\s+\S", re.M)

CTA_PHRASES = [
    "let me know", "what do you think", "what's your experience", "what is your experience",
    "drop a comment", "comment below", "comments below", "in the comments", "share your thoughts",
    "tell me in the comments", "tag someone", "tag a ", "dm me", "follow me", "like and share",
    "like if you", "repost if", "sound off", "what would you add", "thoughts?", "agree?",
    "do you agree", "who else", "click the link", "link in the comments", "link in comments",
]

TELL_WORDS = [
    "additionally", "align with", "aligns with", "aligned with", "bolster", "crucial", "deep dive",
    "delve", "delves", "delving", "enduring", "enhance", "enhances", "enhancing", "garner",
    "garnered", "interplay", "intricate", "intricacies", "landscape", "meticulous", "meticulously",
    "pivotal", "quietly", "robust", "showcase", "showcases", "showcasing", "tapestry", "testament",
    "underscore", "underscores", "underscoring", "vibrant", "navigate the", "in today's fast-paced",
    "game-changer", "game-changing", "game changer", "revolutionary", "cutting-edge", "cutting edge",
    "supercharge", "seamless", "seamlessly", "world-class", "best-in-class", "next level",
    "unlock the", "unleash",
]
TELL_PHRASES = [
    r"let'?s dive in", r"let'?s explore", r"let'?s break (this|it) down", r"here'?s what you need to know",
    r"here'?s the thing", r"the thing is,", r"let'?s be honest", r"real talk", r"\bhonestly\?",
    r"without further ado", r"don'?t get me wrong", r"to be clear,", r"i'?m not saying",
    r"this is not to say", r"read that again", r"let that sink in", r"the real question is",
    r"at its core", r"what really matters", r"the heart of the matter", r"the deeper issue",
    r"stands? as a testament", r"a pivotal moment", r"plays? a (key|crucial|vital) role",
    r"indelible mark", r"the future looks bright", r"exciting times (lie )?ahead",
    r"a step in the right direction", r"i hope this helps", r"great question", r"as an ai\b",
    r"feel free to", r"certainly!", r"\bi'?d be happy to\b", r"in conclusion", r"in summary,",
    r"take (it|your \w+) to the next level",
    # not X but Y
    r"\bnot (just|only|merely|simply)\b[^.!?\n]{0,80}\bbut\b",
    r"\bit'?s not\b[^.!?\n]{0,60}[,;] ?it'?s\b",
    r"\bit is not\b[^.!?\n]{0,60}[,;] ?it is\b",
    r"\b(this|that) (does not|doesn'?t) mean\b",
    r"\bisn'?t (just|only|about)\b[^.!?\n]{0,60}[,;.] ?(it'?s|it is)\b",
    # trailing -ing riders
    r", (highlighting|underscoring|emphasizing|ensuring|reflecting|symbolizing|contributing to|cultivating|fostering|encompassing|showcasing)\b",
]
TELL_PHRASE_RES = [re.compile(p, re.I) for p in TELL_PHRASES]

NOTES_LABELS = [
    ("Image headline:", "Image headline"),
    ("Image subtext:", "Image subtext"),
]


class Report:
    def __init__(self):
        self.fails = []
        self.warns = []

    def fail(self, where, msg):
        self.fails.append((where, msg))

    def warn(self, where, msg):
        self.warns.append((where, msg))


def iter_strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from iter_strings(k, path + "<key>")
            yield from iter_strings(v, path + "." + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from iter_strings(v, path + "[" + str(i) + "]")
    elif isinstance(obj, str):
        yield path, obj


def split_units(text, symbols=LIST_SYMBOLS):
    """Split a body into the sentences the sentence length check reads."""
    units = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line[0] in symbols or line[0] in CHARACTER_LIBRARY:
            line = line[1:].strip()
        parts = re.split(r"(?<=[.!?])\s+", line)
        units.extend(p for p in parts if p.strip())
    return units


def word_count(sentence):
    return sum(1 for t in sentence.split() if re.search(r"[A-Za-z0-9]", t))


def bad_symbol(ch):
    if ch in CHARACTER_LIBRARY or ch in CURLY_QUOTES or ch in "\n\t":
        return False
    if ord(ch) < 128:
        return False
    cat = unicodedata.category(ch)
    if cat[0] in ("L", "M", "N", "Z"):
        return False
    if ch in EM_EN:
        return False  # reported by the dash check
    return True


def first_line(body):
    for line in body.split("\n"):
        if line.strip():
            return line.strip()
    return ""


def last_line(body):
    for line in reversed(body.split("\n")):
        if line.strip():
            return line.strip()
    return ""


def norm_words(text):
    """Lower case words with the punctuation taken off, for comparing posts with each other."""
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower().replace("\u2019", "'"))


QUOTED_RE = re.compile(r'"[^"\n]{1,160}"|\u201c[^\u201d\n]{1,160}\u201d')


def find_tells(text, allowed):
    """Return (kind, text) for each writing tell in text. allowed is a list of lower case words to skip."""
    low = text.lower()
    hits = []
    for w in TELL_WORDS:
        if w in allowed:
            continue
        if re.search(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", low):
            hits.append(("word", w))
    for rx in TELL_PHRASE_RES:
        m = rx.search(text)
        if m and m.group(0).lower() not in allowed:
            hits.append(("phrase", m.group(0)))
    return hits


def check_text_field(rep, ref, field, text, args, check_symbols=True):
    where = "[%s] %s" % (ref, field)
    if HOST_REFUSES in text.lower():
        rep.fail(where, "contains @import. The host refuses any post that carries that token.")
    for d in EM_EN:
        if d in text:
            rep.fail(where, "contains %s (%s). Use separate short sentences." % (
                "an em dash" if d == EM_EN[0] else "an en dash", "U+%04X" % ord(d)))
    if check_symbols:
        seen = sorted({c for c in text if bad_symbol(c)})
        if seen:
            rep.fail(where, "symbol not in the character library: " + " ".join("%s (U+%04X)" % (c, ord(c)) for c in seen))
        if EMOTICON.search(text):
            rep.fail(where, "looks like an emoticon: %r" % EMOTICON.search(text).group(0))
        if re.search(r"%[A-Za-z_][A-Za-z0-9_]*%", text):
            rep.fail(where, "leftover template variable marker between percent signs")
        if "((" in text or "))" in text:
            rep.fail(where, "leftover template note in double parentheses")
        low = text.lower()
        for phrase in CTA_PHRASES:
            if phrase in low:
                rep.fail(where, "engagement call to action: %r" % phrase)
        low_allowed = [a.lower() for a in args.allow_tell]
        # A banned word inside quotation marks is allowed where it is the subject of the advice,
        # such as "skip platitudes such as 'revolutionary'". It warns, so the word is read.
        masked = QUOTED_RE.sub(lambda m: " " * len(m.group(0)), text)
        hard = find_tells(masked, low_allowed)
        for kind, t in hard:
            rep.fail(where, "writing tell, %s: %r" % (kind, t))
        for kind, t in find_tells(text, low_allowed):
            if (kind, t) not in set(hard):
                rep.warn(where, "quoted writing tell, %s: %r. Allowed only where the quoted word is the subject of the advice." % (kind, t))
        for f in args.forbid:
            if re.search(r"\b" + re.escape(f) + r"\b", text, re.I):
                rep.fail(where, "forbidden word or name: %r" % f)


def check_body(rep, ref, body, args):
    where = "[%s] body" % ref
    if not body.strip():
        rep.fail(where, "body is empty")
        return
    if HTML_TAG.search(body):
        rep.fail(where, "contains HTML. The importer escapes it and LinkedIn would show the tags.")
    if "*" in body or "__" in body:
        rep.fail(where, "contains asterisk or underscore emphasis. LinkedIn renders no Markdown.")
    if HEADING.search(body):
        rep.fail(where, "contains a Markdown heading")
    if HYPHEN_LIST.search(body):
        rep.fail(where, "a list line starts with a hyphen. Start it with a character from the library.")
    if NUMBER_LIST.search(body):
        rep.fail(where, "a list line starts with a number. Start it with a character from the library.")
    if "\n\n\n" in body:
        rep.warn(where, "three or more line breaks in a row")
    if "```" in body or re.search(r"\[[^\]]+\]\([^)]+\)", body):
        rep.fail(where, "contains a code fence or link markup. Write a bare URL.")
    if body.rstrip().endswith("?"):
        rep.warn(where, "the post ends with a question. Check that it is not an engagement question.")
    n_chars = len(body)
    if n_chars > BODY_MAX_CHARS:
        rep.fail(where, "body is %d characters, over the %d character limit of LinkedIn" % (n_chars, BODY_MAX_CHARS))
    elif n_chars > BODY_WARN_HIGH:
        rep.warn(where, "body is %d characters, over %d characters. Check that the story needs the length." % (n_chars, BODY_WARN_HIGH))
    elif n_chars < BODY_WARN_LOW:
        rep.warn(where, "body is %d characters, under %d characters. Check that the story is told." % (n_chars, BODY_WARN_LOW))
    first = first_line(body)
    if first:
        if len(first) > HOOK_MAX_CHARS:
            rep.warn(where, "the first line is %d characters, over %d. A hook is short." % (len(first), HOOK_MAX_CHARS))
        if first.rstrip("\"\u201d\u2019' ").endswith("?"):
            rep.warn(where, "the first line ends with a question mark. A hook is a true detail, not a staged question.")
    for unit in split_units(body):
        n = word_count(unit)
        if args.sentence_limit and n >= args.sentence_limit:
            rep.fail(where, "sentence of %d words (limit is under %d): %s" % (n, args.sentence_limit, unit))
        elif n >= SENTENCE_WARN_WORDS:
            rep.warn(where, "sentence of %d words. A sentence of %d words or more is hard to follow: %s" % (n, SENTENCE_WARN_WORDS, unit))


def check_notes(rep, ref, notes, args):
    where = "[%s] notes" % ref
    if notes is None or not str(notes).strip():
        rep.fail(where, "notes is empty. It must hold the image headline and the image subtext.")
        return
    last = -1
    for label, name in NOTES_LABELS:
        i = notes.find(label)
        if i < 0:
            rep.fail(where, "missing %s (write %r)" % (name, label))
        elif i < last:
            rep.fail(where, "%s is out of order. The order is Image headline, Image subtext." % name)
        else:
            last = i
    for gone in ("Hook 2:", "Hook 3:", "Share text:"):
        if gone in notes:
            rep.fail(where, "notes holds %r. A showcase post has no alternate hooks and no share text." % gone)
    if "Credit tags:" in notes:
        rep.fail(where, "notes holds 'Credit tags:'. The skill no longer tags the source or the author. Drop the entry.")


MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
CREDIT_END_RE = re.compile(r"\(updated (?:%s) \d{4}\)\.$" % MONTHS)
CREDIT_PARTS_RE = re.compile(r'^Credit: (?P<source>.+?), with thanks to (?P<authors>.+?) for ["“]')
LINK_RE = re.compile(r"https?://|www\.|\b[a-z0-9-]+\.(?:com|org|net|io|co|ai|edu|gov)\b", re.I)
LEAD_RE = re.compile(r"^(An?|The)\s+(?:[A-Za-z-]+\s+){1,3}from\s+.+, summarized here\.$")
REVIEW_RE = re.compile(
    r"\b(?:the|this) (?:authors?|article|writers?|piece|guide|essay|post|source|report|study) "
    r"(?:says|argues|writes|notes|claims|explains|finds|found|states|suggests|recommends|shows|points out|warns|believes|makes the case)\b"
    r"|\baccording to the (?:authors?|article|source)\b", re.I)


def norm_text(t):
    return t.replace("\r\n", "\n").strip()


def split_blocks(body):
    return [b for b in re.split(r"\n\s*\n", norm_text(body)) if b.strip()]


def core_blocks(body, cta):
    """The blocks a batch check compares: Hook, Commentary, and Key Points. The Curated From line, the
    Credit, and the Call to Action are the same shape in every post, so they are left out."""
    text = norm_text(body)
    c = norm_text(cta or "")
    if c and text.endswith(c):
        text = text[: len(text) - len(c)]
    blocks = split_blocks(text)
    if blocks and blocks[-1].startswith("Credit: "):
        blocks = blocks[:-1]
    if len(blocks) > 1 and LEAD_RE.match(blocks[1]):
        blocks = blocks[:1] + blocks[2:]
    return blocks


def check_showcase(rep, ref, body, notes, args):
    """The six elements, in order, and the rules that belong to a showcase post."""
    where = "[%s] body" % ref
    if "@" in body:
        rep.fail(where, "the body holds an @ sign. The skill does not tag the source or the author, so no @ appears anywhere in the body.")
    cta = norm_text(args.cta or "")
    if not cta:
        rep.fail(where, "no Call to Action text was given. Pass --cta-file with the text from the Content Profile.")
        return body
    text = norm_text(body)
    if not text.endswith(cta):
        rep.fail(where, "the body does not end with the Call to Action from the Content Profile, word for word")
        rest = text
    else:
        rest = text[: len(text) - len(cta)]
        if rest and not rest.endswith("\n\n"):
            rep.fail(where, "the Call to Action must be its own block with a blank line before it")
    blocks = split_blocks(rest)
    # Hook, Curated From, Commentary (one or more), Key Points, Credit
    if len(blocks) < 6:
        rep.fail(where, "the body must hold Hook, Curated From, Commentary, Key Points, Credit, then the Call to Action. Found %d blocks before the Call to Action." % len(blocks))
    else:
        hook, cur = blocks[0], blocks[1]
        credit = blocks[-1]
        # Walk back from the Credit over the list blocks to the "Key points:" label.
        j = len(blocks) - 2
        lines = []
        while j >= 2 and all(l.strip() and l.strip()[0] in LIST_SYMBOLS for l in blocks[j].split("\n")):
            lines = [l for l in blocks[j].split("\n") if l.strip()] + lines
            j -= 1
        if j < 2 or blocks[j].strip() != "Key points:":
            rep.fail(where, "the Key Points are missing. After the Commentary write the label 'Key points:' and then the list lines, each starting with a library character, before the Credit.")
            commentary = blocks[2:-1]
        else:
            commentary = blocks[2:j]
            if not 3 <= len(lines) <= 6:
                rep.fail(where, "the Key Points hold %d lines. Write 3 to 6." % len(lines))
        if "\n" in hook:
            rep.fail(where, "the Hook must be one line")
        if not LEAD_RE.match(cur) or "\n" in cur:
            rep.fail(where, "the second block must be the Curated From line, one short line in the form 'An article from SOURCE, summarized here.' (or 'A guide from', 'An essay from')")
        if not commentary:
            rep.fail(where, "the Commentary is missing")
        elif len(commentary) != 3:
            rep.warn(where, "the Commentary holds %d paragraphs. Write three short ones: the strongest concrete detail, the idea, then the method or order." % len(commentary))
        for c in commentary:
            if all(l.strip() and l.strip()[0] in LIST_SYMBOLS for l in c.split("\n")):
                rep.fail(where, "a list block sits where the Commentary should be. Key Points come after the Commentary.")
        if not credit.startswith("Credit: "):
            rep.fail(where, "the Credit block is missing. It starts with 'Credit: ' and comes after the Key Points.")
        else:
            if "with thanks to" not in credit:
                rep.fail(where, "the Credit must name the authors with 'with thanks to'")
            if '"' not in credit and "“" not in credit:
                rep.fail(where, "the Credit must name the article title in quotation marks")
            if "(updated " not in credit:
                rep.fail(where, "the Credit must give the date of the article as '(updated MONTH YEAR)'")
            elif not CREDIT_END_RE.search(credit.strip()):
                rep.fail(where, "the Credit must end with '(updated MONTH YEAR).' It carries no tag and no sentence after it.")
            # Voice: a standalone digest. The source is named in Curated From and the Credit only,
            # and the author is named in the Credit only.
            parts = CREDIT_PARTS_RE.match(credit)
            voice = [hook] + commentary + ([] if j < 2 else blocks[j:-1])
            vtext = "\n".join(voice)
            if parts:
                source = parts.group("source").strip()
                if source and re.search(r"(?<!\w)" + re.escape(source) + r"(?!\w)", vtext, re.I):
                    rep.warn(where, "the source %r is named outside Curated From and the Credit. Name it in those two places only." % source)
                for name in re.split(r"\s*,\s*(?:and\s+)?|\s+and\s+|\s*&\s*", parts.group("authors")):
                    name = name.strip()
                    if len(name.split()) < 2 or name.lower().startswith("the ") or source.lower() in name.lower():
                        continue
                    if re.search(r"(?<!\w)" + re.escape(name) + r"(?!\w)", vtext, re.I):
                        rep.warn(where, "the author %r is named outside the Credit. Name the author once, in the Credit." % name)
            m = REVIEW_RE.search(vtext)
            if m:
                rep.warn(where, "review voice: %r. State the idea directly. The post is a digest and not a review of the source." % m.group(0))
    # rules for the whole body, the Call to Action text excluded
    if LINK_RE.search(rest):
        rep.fail(where, "the body holds a link or a web address: %r. A showcase post carries no link of any kind." % LINK_RE.search(rest).group(0))
    if re.search(r"\[[^\]]+\]\([^)]+\)", rest):
        rep.fail(where, "the body holds link markup")
    if LINK_RE.search(cta):
        rep.fail(where, "the Call to Action text holds a link. The Call to Action is plain text.")
    return rest


def check_media_code(rep, ref, code):
    where = "[%s] media_source_code" % ref
    flat = re.sub(r"\s+", "", code)
    if not code.lstrip().lower().startswith("<!doctype html"):
        rep.fail(where, "does not start with <!DOCTYPE html>")
    if "width:1080px" not in flat or "height:1350px" not in flat:
        rep.fail(where, "html and body are not locked to 1080px by 1350px")
    if "overflow:hidden" not in flat:
        rep.fail(where, "missing overflow:hidden on html and body")
    for d in EM_EN:
        if d in code:
            rep.fail(where, "contains an %s dash" % ("em" if d == EM_EN[0] else "en"))
    if re.search(r"<script", code, re.I):
        rep.fail(where, "contains a script tag")
    if HOST_REFUSES in code.lower():
        rep.fail(where, "contains @import. The host refuses any post that carries that token. Load fonts with a link tag.")
    if "%" in re.sub(r"[0-9.]+%", "", code):
        rep.warn(where, "contains a percent sign that is not a CSS percentage. Check for a leftover template marker.")
    link = re.search(r'<link[^>]+href="([^"]+)"', code)
    heading = re.search(r"h1\{[^}]*font-weight:(\d+)", code)
    if link and heading:
        seg = re.search(r"wght@([^&\"]+)", link.group(1))
        if seg:
            nums = [int(n) for n in re.findall(r"(?<!\d)([1-9]00)(?!\d)", seg.group(1))]
            loaded = set(range(min(nums), max(nums) + 1, 100)) if ".." in seg.group(1) and nums else set(nums)
            if loaded and int(heading.group(1)) not in loaded:
                rep.warn(where, "the heading weight %s is not a weight the font link loads (%s). The browser will fake the weight." % (
                    heading.group(1), ", ".join(str(n) for n in sorted(loaded))))


def check_batch(rep, items, cta=""):
    """Warn where posts in one batch repeat each other: a long shared run, the same opening, the same closing.
    The Curated From line, the Credit, and the Call to Action have one shape in every post, so they are exempt."""
    posts = []
    for i, it in enumerate(items):
        if isinstance(it, dict) and isinstance(it.get("body"), str) and it["body"].strip():
            ref = it.get("item_ref") if isinstance(it.get("item_ref"), str) else "item %d" % (i + 1)
            blocks = core_blocks(it["body"], cta)
            if blocks:
                posts.append((ref, blocks))
    grams = []
    for ref, blocks in posts:
        w = norm_words("\n".join(blocks))
        grams.append({tuple(w[k:k + OVERLAP_RUN]) for k in range(len(w) - OVERLAP_RUN + 1)})
    for a in range(len(posts)):
        for b in range(a + 1, len(posts)):
            shared = grams[a] & grams[b]
            if shared:
                sample = " ".join(sorted(shared)[0])
                rep.warn("batch", "posts %s and %s share a run of %d or more words (%d overlapping runs), for example: %r" % (
                    posts[a][0], posts[b][0], OVERLAP_RUN, len(shared), sample))
    for label, pick in (("open", lambda bl: bl[0].split("\n")[0]), ("close", lambda bl: bl[-1].split("\n")[-1])):
        groups = {}
        for ref, blocks in posts:
            key = " ".join(norm_words(pick(blocks))[:LEAD_WORDS])
            if key:
                groups.setdefault(key, []).append(ref)
        for key, refs in groups.items():
            if len(refs) > 1:
                names = ", ".join(refs[:-1]) + " and " + refs[-1]
                rep.warn("batch", "posts %s %s with the same four words: %r" % (names, label, key))


def valid_date(s):
    try:
        y, m, d = (int(p) for p in s.split("-"))
        date(y, m, d)
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", s))
    except Exception:
        return False


def validate(raw_bytes, text, args):
    rep = Report()
    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        rep.fail("file", "starts with a byte order mark. The file must be UTF-8 with no BOM.")
    if len(raw_bytes) > args.max_bytes:
        rep.fail("file", "%d bytes, over the %d byte limit of the host" % (len(raw_bytes), args.max_bytes))
    try:
        doc = json.loads(text.lstrip("﻿"))
    except json.JSONDecodeError as e:
        rep.fail("file", "not valid JSON: %s at line %d column %d" % (e.msg, e.lineno, e.colno))
        return rep
    if not isinstance(doc, dict):
        rep.fail("file", "the top level is not an object")
        return rep

    for k in doc:
        if k not in ENVELOPE_FIELDS:
            rep.fail("envelope", "unknown field %r" % k)
    for k in ENVELOPE_REQUIRED:
        if k not in doc or doc[k] is None:
            rep.fail("envelope", "missing required field %r" % k)
    if doc.get("schema_version") != SCHEMA_VERSION:
        rep.fail("envelope", "schema_version is %r, expected %r" % (doc.get("schema_version"), SCHEMA_VERSION))
    if "account_id" in doc and (not isinstance(doc["account_id"], int) or isinstance(doc["account_id"], bool)):
        rep.fail("envelope", "account_id must be an integer")
    for k in ("property", "step"):
        if k in doc and not (isinstance(doc[k], str) and doc[k].strip()):
            rep.fail("envelope", "%s must be a non-empty string" % k)
    ct = doc.get("content_type")
    if ct is not None and (not isinstance(ct, str) or ct.strip().lower() not in {c.lower() for c in CONTENT_TYPES}):
        rep.fail("envelope", "content_type %r is not one of %s" % (ct, ", ".join(sorted(CONTENT_TYPES))))
    pn = doc.get("project_number")
    if pn is not None and not isinstance(pn, str):
        rep.fail("envelope", "project_number must be a string such as \"0.3.6\", or null")
    go = doc.get("generated_on")
    if go is not None and not (isinstance(go, str) and valid_date(go)):
        rep.fail("envelope", "generated_on must be YYYY-MM-DD")
    for k in ("generated_by", "property", "step"):
        if isinstance(doc.get(k), str):
            for d in EM_EN:
                if d in doc[k]:
                    rep.fail("envelope", "%s contains an %s dash" % (k, "em" if d == EM_EN[0] else "en"))

    items = doc.get("items")
    if not isinstance(items, list) or not items:
        rep.fail("envelope", "items must be a non-empty array")
        return rep
    if len(items) > args.max_items:
        rep.fail("envelope", "items holds %d, over the %d item limit of the host" % (len(items), args.max_items))
    ic = doc.get("item_count")
    if isinstance(ic, int) and ic != len(items):
        rep.fail("envelope", "item_count is %d but items holds %d" % (ic, len(items)))
    elif "item_count" in doc and not isinstance(ic, int):
        rep.fail("envelope", "item_count must be an integer")

    refs, titles = {}, {}
    for i, it in enumerate(items):
        ref = it.get("item_ref") if isinstance(it, dict) and isinstance(it.get("item_ref"), str) else "item %d" % (i + 1)
        if not isinstance(it, dict):
            rep.fail(ref, "item is not an object")
            continue
        for k in it:
            if k not in ITEM_FIELDS:
                rep.fail("[%s]" % ref, "unknown field %r" % k)
        if not isinstance(it.get("item_ref"), str) or not it.get("item_ref", "").strip():
            rep.fail("[%s]" % ref, "item_ref is missing")
        else:
            if it["item_ref"] in refs:
                rep.fail("[%s]" % ref, "item_ref repeats item %d" % refs[it["item_ref"]])
            refs[it["item_ref"]] = i + 1
        title = it.get("title")
        if not isinstance(title, str) or not title.strip():
            rep.fail("[%s] title" % ref, "title is missing")
        else:
            if len(title) > 255:
                rep.fail("[%s] title" % ref, "title is %d characters, the limit is 255" % len(title))
            key = title.strip().casefold()
            if key in titles:
                rep.fail("[%s] title" % ref, "title repeats item %d. A duplicate title refuses the whole file." % titles[key])
            titles[key] = i + 1
            if key in {t.strip().casefold() for t in getattr(args, "existing_titles", [])}:
                rep.fail("[%s] title" % ref, "title already exists on the property. A duplicate title refuses the whole file.")
            if len(title.split()) < 3:
                rep.warn("[%s] title" % ref, "title is very short. It must tell this post from the other %d." % (len(items) - 1))
            check_text_field(rep, ref, "title", title, args)
        for f in DATE_FIELDS:
            v = it.get(f)
            if v is not None and not (isinstance(v, str) and valid_date(v)):
                rep.fail("[%s] %s" % (ref, f), "must be YYYY-MM-DD or null")
        for f in URL_FIELDS:
            v = it.get(f)
            if v is not None:
                if not isinstance(v, str) or len(v) > 255:
                    rep.fail("[%s] %s" % (ref, f), "must be a string of 255 characters or less, or null")
                else:
                    rep.warn("[%s] %s" % (ref, f), "a URL is present. Confirm that the Product Owner supplied it.")
        body = it.get("body")
        if not isinstance(body, str):
            rep.fail("[%s] body" % ref, "body is missing")
        else:
            notes_for_check = it.get("notes") if isinstance(it.get("notes"), str) else ""
            rest = check_showcase(rep, ref, body, notes_for_check, args)
            # The Call to Action is the Product Owner's own text. The style rules read the rest.
            check_text_field(rep, ref, "body", rest, args)
            check_body(rep, ref, rest, args)
            if len(body) > BODY_MAX_CHARS:
                rep.fail("[%s] body" % ref, "the whole body, Call to Action included, is %d characters, over the %d character limit of LinkedIn" % (len(body), BODY_MAX_CHARS))
        notes = it.get("notes")
        if notes is not None and not isinstance(notes, str):
            rep.fail("[%s] notes" % ref, "notes must be a string")
        else:
            check_notes(rep, ref, notes, args)
            if isinstance(notes, str):
                check_text_field(rep, ref, "notes", notes, args)
        code = it.get("media_source_code")
        if code is None:
            rep.fail("[%s] media_source_code" % ref, "the image card is missing")
        elif not isinstance(code, str):
            rep.fail("[%s] media_source_code" % ref, "must be a string")
        else:
            check_media_code(rep, ref, code)
    check_batch(rep, items, args.cta)
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--cta-file", required=True)
    ap.add_argument("--sentence-limit", type=int, default=0)
    ap.add_argument("--allow-tell", action="append", default=[])
    ap.add_argument("--forbid", action="append", default=["interviewer"])
    ap.add_argument("--max-items", type=int, default=MAX_ITEMS)
    ap.add_argument("--max-bytes", type=int, default=MAX_BYTES)
    ap.add_argument("--existing-titles", dest="existing_titles_file", default=None)
    args = ap.parse_args(argv)
    args.existing_titles = []
    try:
        raw = open(args.file, "rb").read()
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError) as e:
        print("FAIL file: cannot read as UTF-8: %s" % e)
        return 2
    try:
        args.cta = open(args.cta_file, "rb").read().decode("utf-8")
    except (OSError, UnicodeDecodeError) as e:
        print("FAIL file: cannot read the Call to Action file as UTF-8: %s" % e)
        return 2
    if args.existing_titles_file:
        try:
            args.existing_titles = [l for l in open(args.existing_titles_file, "rb").read().decode("utf-8").splitlines() if l.strip()]
        except (OSError, UnicodeDecodeError) as e:
            print("FAIL file: cannot read the existing titles file as UTF-8: %s" % e)
            return 2
    rep = validate(raw, text, args)
    for where, msg in rep.fails:
        print("FAIL %s: %s" % (where, msg))
    for where, msg in rep.warns:
        print("WARN %s: %s" % (where, msg))
    print("%d failed, %d warnings, %d bytes" % (len(rep.fails), len(rep.warns), len(raw)))
    return 1 if rep.fails else 0


if __name__ == "__main__":
    sys.exit(main())
