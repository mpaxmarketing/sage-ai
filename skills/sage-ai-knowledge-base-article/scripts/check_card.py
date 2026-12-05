#!/usr/bin/env python3
"""Checks one article card against the card template in the pasted KB Library Brief.

  python3 -I check_card.py CARD.html PACKAGE.json BRIEF.txt

It confirms that every placeholder is replaced, that each text is escaped and matches the package,
that the title element matches the headline, that the card holds no script, that the seven custom
properties hold the standing instruction values, and that no rule outside the seven custom properties
and the font import line changed. It warns when the headline passes about 90 characters or the subtext
about 80. The font import line is not judged: it is written as the standing instructions give it.

Exit status 0 when no FAIL, 1 when any FAIL, 2 when an input cannot be read.
"""
import argparse
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kb_brief  # noqa: E402
import build_card  # noqa: E402
from validate_package import Report  # noqa: E402

BAD_AMP = re.compile(r"&(?!(?:[a-zA-Z][a-zA-Z0-9]*|#\d+|#x[0-9a-fA-F]+);)")
PLACEHOLDERS = ["[Article title]", "[Hub name]", "[One line from the takeaway]", "[Publisher name]"]


def element(card, tag, cls=None):
    if cls:
        pat = r'<%s class="%s">(.*?)</%s>' % (tag, cls, tag)
    else:
        pat = r"<%s>(.*?)</%s>" % (tag, tag)
    return re.findall(pat, card, re.S)


def normalize(h, standing, has_import):
    """Blank the parts a session may set so the rest can be compared with the template."""
    h = re.sub(r"<title>.*?</title>", "<title>@T</title>", h, flags=re.S)
    for cls in ("eyebrow", "headline", "subtext", "watermark"):
        h = re.sub(r'(<div class="%s">).*?(</div>)' % cls, r"\1@%s\2" % cls, h, flags=re.S)
    for _, prop in kb_brief.CARD_PROPERTIES:
        h = re.sub(r"(%s:\s*)[^;]+;" % re.escape(prop), r"\1@V;", h)
    if has_import:
        line = standing["Card font import"]
        h = h.replace("  " + line, "  /*FONTIMPORT*/", 1)
    h = build_card.FONT_COMMENT_RE.sub("  /*FONTIMPORT*/", h)
    return h


def check(card, article, brief):
    rep = Report()
    standing = brief["standing"]
    tpl = build_card.template_html(brief["card_template_text"])

    for ph in PLACEHOLDERS:
        if ph in card:
            rep.fail("placeholder", "card", "%s is still in the card." % ph)

    texts = {}
    for name, found in (("title", element(card, "title")),
                        ("eyebrow", element(card, "div", "eyebrow")),
                        ("headline", element(card, "div", "headline")),
                        ("subtext", element(card, "div", "subtext")),
                        ("watermark", element(card, "div", "watermark"))):
        if len(found) != 1:
            rep.fail("element-count", name, "expected one %s, found %d." % (name, len(found)))
            continue
        raw = found[0]
        if "<" in raw:
            rep.fail("unescaped", name, "holds a raw less than sign. Write &lt;.")
        if BAD_AMP.search(raw):
            rep.fail("unescaped", name, "holds a raw ampersand. Write &amp;.")
        texts[name] = html.unescape(raw)

    hubs = {h["slug"]: h for h in brief["hubs"]}
    hub = hubs.get(article.get("hub"))
    if "headline" in texts and texts["headline"] != article.get("title"):
        rep.fail("headline", "headline", "%r is not the package title %r." % (texts["headline"], article.get("title")))
    if "title" in texts and "headline" in texts and texts["title"] != texts["headline"]:
        rep.fail("title-element", "title", "the title element does not match the headline.")
    if "eyebrow" in texts and hub and texts["eyebrow"] != hub["name"]:
        rep.fail("eyebrow", "eyebrow", "%r is not the hub name %r." % (texts["eyebrow"], hub["name"]))
    if "watermark" in texts and texts["watermark"] != brief["library"]["publisher"]:
        rep.fail("watermark", "watermark", "%r is not the publisher name %r." % (texts["watermark"], brief["library"]["publisher"]))
    if "subtext" in texts and not texts["subtext"].strip():
        rep.fail("subtext", "subtext", "is empty.")

    if re.search(r"(?i)<script|\son[a-z]+\s*=|javascript:", card):
        rep.fail("script", "card", "the card holds script. The card handler's policy refuses it.")

    for label, prop in kb_brief.CARD_PROPERTIES:
        m = re.search(r"%s:\s*([^;]+);" % re.escape(prop), card)
        want = standing.get(label)
        tm = re.search(r"%s:\s*([^;]+);" % re.escape(prop), tpl)
        if not m:
            rep.fail("property", prop, "is missing.")
        elif want and m.group(1).strip() != want.strip():
            rep.fail("property", prop, "is %r, the standing instructions give %r." % (m.group(1).strip(), want))
        elif not want and tm and m.group(1).strip() != tm.group(1).strip():
            rep.fail("property", prop, "is %r. The standing instructions do not name it, so it keeps the template value %r."
                     % (m.group(1).strip(), tm.group(1).strip()))

    imp = standing.get("Card font import")
    if imp and ("  " + imp) not in card:
        rep.fail("font-import", "card", "the font import line is not written exactly as the standing instructions give it.")
    if not imp and build_card.FONT_COMMENT_RE.search(tpl) and not build_card.FONT_COMMENT_RE.search(card):
        rep.fail("font-import", "card", "the standing instructions give no font import, so the FONT IMPORT comment stays.")

    a, b = normalize(tpl, standing, False), normalize(card, standing, bool(imp))
    if a != b:
        al, bl = a.splitlines(), b.splitlines()
        for i in range(max(len(al), len(bl))):
            x = al[i] if i < len(al) else "(missing)"
            y = bl[i] if i < len(bl) else "(missing)"
            if x != y:
                rep.fail("template-changed", "line %d" % (i + 1), "a rule outside the seven properties and the font import changed: template %r, card %r." % (x.strip()[:80], y.strip()[:80]))
                break

    if "headline" in texts and len(texts["headline"]) > 90:
        rep.warn("headline-long", "headline", "%d characters. The card holds about 90 over three lines. Check the capture." % len(texts["headline"]))
    if "subtext" in texts and len(texts["subtext"]) > 80:
        rep.warn("subtext-long", "subtext", "%d characters. About 80 sit on one line." % len(texts["subtext"]))
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("card")
    ap.add_argument("package")
    ap.add_argument("brief")
    a = ap.parse_args(argv)
    try:
        brief = kb_brief.read_brief(kb_brief.load(a.brief))
        with open(a.card, "rb") as f:
            card = f.read().decode("utf-8").replace("\r\n", "\n")
        with open(a.package, "rb") as f:
            pkg = json.loads(f.read().decode("utf-8"))
    except (kb_brief.BriefError, OSError, ValueError) as e:
        print("CARD CHECK PROBLEM: %s" % e)
        return 2
    rep = check(card, pkg.get("article") or {}, brief)
    print(rep.text())
    return 1 if rep.failures else 0


if __name__ == "__main__":
    sys.exit(main())
