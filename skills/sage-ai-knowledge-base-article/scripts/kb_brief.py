#!/usr/bin/env python3
"""Reads a pasted KB Library Brief.

The brief is the skill's profile. This module splits it into its seven parts and pulls out what
the validator and the card builder need. It holds no library value and no copy of the kit.

  python3 -I kb_brief.py BRIEF.txt              prints what was read, as JSON, and an ASK line for each field to ask for
  python3 -I kb_brief.py BRIEF.txt --part N     prints part N of the brief whole (part 2 is the instruction set)

Exit status 0 when the brief is whole, 2 when it is not.
"""
import json
import re
import sys

PART_NAMES = {
    1: "THE LIBRARY",
    2: "THE INSTRUCTION SET",
    3: "THE DRAFTING PARAMETERS",
    4: "THE HUBS",
    5: "THE REGISTRIES",
    6: "THE TEMPLATES",
    7: "THE STANDING INSTRUCTIONS",
}

NOT_SET = "not set"

CARD_PROPERTIES = [
    ("Card ground", "--card-ground"),
    ("Card text", "--card-text"),
    ("Card muted text", "--card-muted"),
    ("Card accent", "--card-accent"),
    ("Card headline face", "--card-font-headline"),
    ("Card text face", "--card-font-text"),
    ("Card label face", "--card-font-label"),
]


class BriefError(Exception):
    """The brief cannot be used. The message says what to ask the Product Owner for."""


def split_parts(text):
    """Return {1: text, ..., 7: text}. Marker lines are PART 1. to PART 7., each once, in order."""
    marks = [(m.start(), m.end(), int(m.group(1)), m.group(2).strip())
             for m in re.finditer(r"(?m)^PART ([1-9][0-9]*)\.\s*(.*)$", text)]
    nums = [n for _, _, n, _ in marks]
    if nums != [1, 2, 3, 4, 5, 6, 7]:
        raise BriefError(
            "The brief does not carry the marker lines PART 1. to PART 7. once each and in order "
            "(found %s). Ask the Product Owner to paste the whole brief, not a summary." % (nums or "none"))
    parts = {}
    for i, (s, e, n, name) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        parts[n] = text[e:end].strip("\n")
    return parts


def field(part, label):
    m = re.search(r"(?mi)^\s*%s:[ \t]*(.*)$" % re.escape(label), part)
    return m.group(1).strip() if m else None


def read_library(part):
    lib = {"name": field(part, "Library name"), "kb_key": field(part, "kb_key"),
           "publisher": field(part, "Publisher name")}
    for k, v in lib.items():
        if not v or v.lower() == NOT_SET:
            raise BriefError("Part 1 gives no %s. Ask the Product Owner for it." % k)
    return lib


def read_drafting(part):
    """Topic, audience, tone, excluded terms, body length range. Excluded terms Not set means none."""
    out = {}
    excl = field(part, "Excluded terms")
    if excl is None:
        raise BriefError("Part 3 has no Excluded terms line.")
    if excl.lower() == NOT_SET or not excl.strip():
        out["excluded_terms"] = []
    else:
        out["excluded_terms"] = [t.strip() for t in re.split(r"[,;\n]", excl) if t.strip()]
    rng = field(part, "Body length range")
    m = re.search(r"(\d[\d,]*)\s*(?:and|to|-)\s*(\d[\d,]*)\s*words", rng or "", re.I)
    if not m:
        raise BriefError("Part 3 gives no usable Body length range (read: %r). Ask the Product Owner for it." % rng)
    out["words_min"] = int(m.group(1).replace(",", ""))
    out["words_max"] = int(m.group(2).replace(",", ""))
    unset = [lbl for lbl in ("Topic statement", "Audience statement", "Tone guidance")
             if (field(part, lbl) or "").lower() == NOT_SET]
    out["unset"] = unset
    return out


def read_hubs(part):
    hubs = []
    for m in re.finditer(r"(?m)^Hub\s+\d+:\s*(.+)$", part):
        start = m.end()
        nxt = re.search(r"(?m)^Hub\s+\d+:", part[start:])
        block = part[start:start + nxt.start()] if nxt else part[start:]
        hubs.append({
            "name": m.group(1).strip(),
            "slug": field(block, "Slug"),
            "head_term": field(block, "Head term"),
            "question": field(block, "Question"),
            "status": field(block, "Status"),
        })
    if not hubs:
        raise BriefError("Part 4 lists no hubs. An import never creates a hub, so there is nowhere to put the article.")
    return hubs


def read_registries(part):
    """Authors and sources. A record the library has retired carries Retired."""
    authors, sources, mode = [], [], None
    for line in part.splitlines():
        s = line.strip()
        if s == "Authors":
            mode = "a"
        elif s == "Sources":
            mode = "s"
        elif mode == "a":
            m = re.match(r"Author\s+\d+:\s*(.+?),\s*slug\s+(\S+?),\s*organization\s*(.*)$", s)
            if m:
                authors.append({"name": m.group(1), "slug": m.group(2).rstrip(","), "detail": m.group(3).strip(),
                                "retired": bool(re.search(r"\bRetired\b", s))})
        elif mode == "s":
            m = re.match(r"Source\s+\d+:\s*(.+?),\s*slug\s+(\S+?),\s*source type\s*(.*)$", s)
            if m:
                sources.append({"name": m.group(1), "slug": m.group(2).rstrip(","), "detail": m.group(3).strip(),
                                "retired": bool(re.search(r"\bRetired\b", s))})
    return {"authors": authors, "sources": sources}


def read_templates(part):
    """Return (article_template, card_template) found by their own headings."""
    lines = part.splitlines()
    idx = {}
    for i, ln in enumerate(lines):
        if ln.strip() == "The Article Template":
            idx["article"] = i
        elif ln.strip() == "The Card Template":
            idx["card"] = i
    if "article" not in idx or "card" not in idx:
        raise BriefError("Part 6 does not carry both templates under the headings The Article Template and "
                         "The Card Template. Ask the Product Owner for a fresh brief.")
    a, c = idx["article"], idx["card"]
    if a < c:
        art, card = lines[a + 1:c], lines[c + 1:]
    else:
        card, art = lines[c + 1:a], lines[a + 1:]
    return "\n".join(art).strip("\n"), "\n".join(card).strip("\n")


def read_standing(part):
    """The card values in the standing instructions, set where they name them, written as given."""
    values = {}
    for label, _ in CARD_PROPERTIES + [("Card font import", None)]:
        m = re.search(r"(?mi)^\s*[-*]?\s*%s:[ \t]*(.+?)[ \t]*$" % re.escape(label), part)
        if m:
            values[label] = m.group(1)
    return values


def parse_limit(limit_text):
    """('chars', n) for a varchar, ('bytes', n) for text columns, or None."""
    t = (limit_text or "").lower()
    m = re.search(r"var\s*char\s*(\d+)", t)
    if m:
        return ("chars", int(m.group(1)))
    if "mediumtext" in t:
        return ("bytes", 16777215)
    if re.search(r"\btext\b", t):
        return ("bytes", 65535)
    return None


def table_rows(block):
    rows = []
    for ln in block.splitlines():
        ln = ln.strip()
        if not ln.startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in ln.strip("|").split("|")]
        if len(cells) < 3 or set("".join(cells)) <= set("-: "):
            continue
        if cells[0].lower() == "key":
            continue
        rows.append(cells[:3])
    return rows


def read_article_template(text):
    """Pull the key tables out of the article template: envelope, article, sources, authors.

    Each entry is {key: {"holds": ..., "limit": ..., "limit_parsed": ..., "required": bool}}.
    The sources and authors sections hold two tables each, the reference keys then the keys of a new record.
    """
    def section(heading_re):
        m = re.search(heading_re, text, re.M)
        if not m:
            return ""
        rest = text[m.end():]
        nxt = re.search(r"(?m)^#{1,3} ", rest)
        return rest[:nxt.start()] if nxt else rest

    def keys(block, newrec=False):
        out = {}
        for k, holds, limit in table_rows(block):
            out[k] = {"holds": holds, "limit": limit, "limit_parsed": parse_limit(limit),
                      "required": "required" in (holds + " " + limit).lower(),
                      "optional": holds.lower().startswith("optional"),
                      "refused": limit.strip().lower() == "refused"}
        return out

    env = section(r"^## The Envelope\s*$")
    art = section(r"^## The Article\s*$")
    src = section(r"^### sources\s*$")
    aut = section(r"^### authors\s*$")
    # sources and authors each hold a reference table then a new record table; read both into one map
    tpl = {"envelope": keys(env), "article": keys(art), "sources": keys(src), "authors": keys(aut)}
    for name in ("envelope", "article", "sources", "authors"):
        if not tpl[name]:
            raise BriefError("The article template in the brief has no key table for %s. "
                             "Ask the Product Owner for a fresh brief." % name)
    tpl["schema_version"] = tpl["envelope"].get("schema_version", {}).get("limit", "").strip()
    d = re.search(r"Draft\s+([A-Z])\b", text)
    tpl["draft"] = d.group(1) if d else None
    return tpl


def read_brief(text):
    parts = split_parts(text)
    lib = read_library(parts[1])
    draft_m = re.search(r"Sage_AI KB Instruction Set Draft ([A-Z])|Knowledge Base Instruction Set\s+Draft ([A-Z])", parts[2])
    drafting = read_drafting(parts[3])
    art_text, card_text = read_templates(parts[6])
    brief = {
        "library": lib,
        "instruction_draft": (draft_m.group(1) or draft_m.group(2)) if draft_m else None,
        "drafting": drafting,
        "hubs": read_hubs(parts[4]),
        "registries": read_registries(parts[5]),
        "article_template": read_article_template(art_text),
        "article_template_text": art_text,
        "card_template_text": card_text,
        "standing": read_standing(parts[7]),
    }
    if not re.search(r"(?m)^PART 7\.", text):
        raise BriefError("The brief does not reach part 7.")
    return brief


def load(path):
    with open(path, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        raise BriefError("The brief file is not UTF-8 text.")
    return text.lstrip("﻿").replace("\r\n", "\n")


def asks(brief):
    """Fields that read Not set and need a value from the Product Owner. Excluded terms are not among them."""
    out = ["Part 3 %s reads Not set." % lbl for lbl in brief["drafting"]["unset"]]
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    part = None
    if len(args) == 3 and args[1] == "--part" and args[2].isdigit():
        part = int(args[2])
        args = args[:1]
    if len(args) != 1:
        print(__doc__)
        sys.exit(2)
    try:
        text = load(args[0])
        if part:
            print(split_parts(text).get(part, "").strip("\n"))
            sys.exit(0)
        b = read_brief(text)
    except BriefError as e:
        print("BRIEF PROBLEM: %s" % e)
        sys.exit(2)
    show = {k: v for k, v in b.items() if k not in ("article_template_text", "card_template_text", "article_template")}
    print(json.dumps(show, indent=1, ensure_ascii=False))
    for a in asks(b):
        print("ASK: %s Ask the Product Owner for the value. Do not supply one." % a)
