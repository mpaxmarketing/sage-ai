#!/usr/bin/env python3
"""Warns on writing that reads as machine writing, in an article package.

  python3 -I check_writing.py PACKAGE.json

It only warns. The rules are in references/writing.md. Exit status 0, or 2 when the file cannot be read.
"""
import json
import re
import sys

SENTENCE_WARN_WORDS = 30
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


def check_text(text):
    """Return a list of warnings for one piece of text."""
    plain = text.replace("\u2019", "'")
    out = []
    for w in TELL_WORDS:
        if re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(w), plain, re.I):
            out.append("stock word or phrase: %s" % w)
    for p in TELL_PHRASES:
        m = re.search(p, plain, re.I)
        if m:
            out.append("machine writing shape: %r" % m.group(0))
    if chr(0x2014) in plain or chr(0x2013) in plain:
        out.append("holds an em dash or an en dash")
    for part in re.split(r"(?<=[.!?])\s+|\n+", plain):
        if len(part.split()) > SENTENCE_WARN_WORDS:
            out.append("long sentence, %d words: %r" % (len(part.split()), part[:60]))
    return out


def walk(obj, path):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if not k.endswith(("url", "slug")) and k != "target_keyword":
                yield from walk(v, path + "." + k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, "%s[%d]" % (path, i))
    elif isinstance(obj, str):
        yield path, obj


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(sys.argv[1], "rb") as f:
            article = json.loads(f.read().decode("utf-8")).get("article") or {}
    except (OSError, ValueError) as e:
        print("PROBLEM: %s" % e)
        return 2
    n = 0
    for path, text in walk(article, "article"):
        for msg in check_text(text):
            print("WARN %s: %s" % (path, msg))
            n += 1
    print("%d warning(s)" % n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
