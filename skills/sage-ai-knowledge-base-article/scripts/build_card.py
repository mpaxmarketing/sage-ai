#!/usr/bin/env python3
"""Builds the article card from the card template in the pasted KB Library Brief.

  python3 -I build_card.py PACKAGE.json BRIEF.txt OUT.html --subtext "One line from the takeaway"

The card changes four texts and the title element, and sets the seven custom properties and the font
import line from the standing instructions where they name them. Every text is escaped. The font import
line is written exactly as the standing instructions give it and is never rewritten. Everything else in
the template stays as it is. Run check_card.py on the result.
"""
import argparse
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kb_brief  # noqa: E402

FONT_COMMENT_RE = re.compile(r"(?m)^[ \t]*/\* FONT IMPORT\..*?\*/[ \t]*$")


def template_html(card_template_text):
    m = re.search(r"```html\n(.*?)```", card_template_text, re.S)
    if not m:
        raise kb_brief.BriefError("The card template in the brief holds no html block. Ask for a fresh brief.")
    return m.group(1)


def esc(s):
    return html.escape(s, quote=False)


def build(brief, article, subtext):
    tpl = template_html(brief["card_template_text"])
    hubs = {h["slug"]: h for h in brief["hubs"]}
    hub = hubs.get(article.get("hub"))
    if not hub:
        raise kb_brief.BriefError("The package names a hub that is not in the brief.")
    title = article.get("title")
    if not title:
        raise kb_brief.BriefError("The package has no title.")
    out = tpl
    swaps = [
        ("<title>[Article title]</title>", "<title>%s</title>" % esc(title)),
        ('<div class="eyebrow">[Hub name]</div>', '<div class="eyebrow">%s</div>' % esc(hub["name"])),
        ('<div class="headline">[Article title]</div>', '<div class="headline">%s</div>' % esc(title)),
        ('<div class="subtext">[One line from the takeaway]</div>', '<div class="subtext">%s</div>' % esc(subtext)),
        ('<div class="watermark">[Publisher name]</div>', '<div class="watermark">%s</div>' % esc(brief["library"]["publisher"])),
    ]
    for old, new in swaps:
        if old not in out:
            raise kb_brief.BriefError("The card template no longer holds %r. Ask for a fresh brief." % old)
        out = out.replace(old, new, 1)
    for label, prop in kb_brief.CARD_PROPERTIES:
        val = brief["standing"].get(label)
        if val:
            pat = re.compile(r"(%s:\s*)[^;]+;" % re.escape(prop))
            if not pat.search(out):
                raise kb_brief.BriefError("The card template has no %s. Ask for a fresh brief." % prop)
            out = pat.sub(lambda m: m.group(1) + val + ";", out, count=1)
    imp = brief["standing"].get("Card font import")
    if imp:
        if not FONT_COMMENT_RE.search(out):
            raise kb_brief.BriefError("The card template has no FONT IMPORT comment to replace. Ask for a fresh brief.")
        out = FONT_COMMENT_RE.sub(lambda m: "  " + imp, out, count=1)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("package")
    ap.add_argument("brief")
    ap.add_argument("out")
    ap.add_argument("--subtext", required=True)
    a = ap.parse_args(argv)
    try:
        brief = kb_brief.read_brief(kb_brief.load(a.brief))
        with open(a.package, "rb") as f:
            pkg = json.loads(f.read().decode("utf-8"))
        card = build(brief, pkg.get("article") or {}, a.subtext)
    except (kb_brief.BriefError, OSError, ValueError) as e:
        print("CARD PROBLEM: %s" % e)
        return 2
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(card)
    print("wrote %s (%d bytes)" % (a.out, len(card.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
