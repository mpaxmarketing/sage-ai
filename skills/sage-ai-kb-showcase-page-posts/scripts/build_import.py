#!/usr/bin/env python3
"""Build the ProductSage import file for a run of showcase posts. One file holds every post of the run.

  python3 -I build_import.py SPEC.json OUTDIR [--date YYYY-MM-DD] [--suffix TEXT]

SPEC.json holds a "profile" object and either one "post" object or a "posts" list of post objects.
"profile" holds the values read from the Content Profile Showcase section: account_id, property, step,
project_number, generated_by, file_prefix, cta, and brand (background, accent, text, muted,
watermark_color, watermark_text, heading_font, body_font, font_import).
A post holds: title, story (a list of paragraphs, the first one opens the post), lesson, steps_lead, steps
(3 to 6 lines), optionally close, credit (source, article_title, updated, thanks), image_headline, image_subtext, and optionally marker
(a library character, default an arrow) and headline_emphasis (one word to colour in the headline).

The Credit carries no @ tag and no note. A credit with a "tags" or "note" field is refused.

The script numbers item_ref a1, a2, and so on, and sets item_count to the number of posts. The image card
stays inside each item as media_source_code. No separate card file is written. The heading weight of a
card is the heaviest weight that the font link loads, so the card never asks for a weight the link lacks.

Files written to OUTDIR:
  PREFIX_Import_YYYYMMDD[_SUFFIX].json   the import file, the one file delivered
  PREFIX_CTA_YYYYMMDD.txt                the Call to Action text for the validator, a working file

The script writes the file with json.dump, UTF-8 with no byte order mark. Run validate_import.py on the
result. Nothing here judges the writing.
"""
import argparse
import html
import json
import os
import re
import sys
from datetime import date

RETIRED_CREDIT_FIELDS = ("tags", "note")


def compose_credit(c):
    for k in RETIRED_CREDIT_FIELDS:
        if k in c:
            raise ValueError("credit.%s is retired. The Credit carries no tag and no extra sentence." % k)
    return 'Credit: %s, "%s" (updated %s), with thanks to %s for the spark.' % (
        c["source"], c["article_title"], c["updated"], c["thanks"])


def compose_body(post, cta):
    """The notebook entry: story, lesson, a lead line, the steps, an optional close, Credit, Call to Action."""
    marker = post.get("marker", "→")
    blocks = list(post["story"])
    blocks.append(post["lesson"])
    blocks.append(post["steps_lead"])
    blocks.extend("%s %s" % (marker, k) for k in post["steps"])
    if post.get("close"):
        blocks.append(post["close"])
    blocks.append(compose_credit(post["credit"]))
    blocks.append(cta.replace("\r\n", "\n").strip())
    return "\n\n".join(blocks)


def compose_notes(post):
    return "Image headline: %s Image subtext: %s" % (post["image_headline"].strip(), post["image_subtext"].strip())


def esc(s):
    return html.escape(s, quote=False)


def font_weights(font_import):
    """The weights a Google Fonts link loads, as a sorted list. Empty when the link names none."""
    m = re.search(r"wght@([^&\"']+)", font_import or "")
    if not m:
        return []
    return sorted({int(n) for n in re.findall(r"(?<!\d)([1-9]00)(?!\d)", m.group(1))})


def pick_weights(font_import):
    """Return (heading weight, watermark weight). The heading takes the heaviest loaded weight and the
    watermark the loaded weight nearest 500. With no weights named, 900 and 500."""
    w = font_weights(font_import)
    if not w:
        return 900, 500
    return max(w), min(w, key=lambda x: (abs(x - 500), x))


def build_card(brand, post):
    head = esc(post["image_headline"])
    word = post.get("headline_emphasis")
    if word and esc(word) in head:
        head = head.replace(esc(word), "<em>%s</em>" % esc(word), 1)
    font = brand.get("font_import", "")
    link = '<link rel="stylesheet" href="%s">\n' % font if font.startswith("https://") else ""
    hw, mw = pick_weights(font if link else "")
    fields = dict(brand, head_weight=hw, mark_weight=mw)
    return (
        '<!DOCTYPE html>\n<html lang="en"><head><meta charset="UTF-8">\n' + link +
        "<style>\n*{margin:0;padding:0;box-sizing:border-box}\n"
        "html,body{width:1080px;height:1350px;overflow:hidden;background:%(background)s}\n"
        ".bar{position:absolute;left:0;width:1080px;height:10px;background:%(accent)s}\n"
        ".top{top:0}.bottom{bottom:0}\n"
        ".wrap{position:absolute;left:90px;right:90px;top:180px}\n"
        "h1{font-family:%(heading_font)s;font-weight:%(head_weight)d;font-size:104px;line-height:1.02;letter-spacing:-0.02em;color:%(text)s}\n"
        "h1 em{font-style:normal;color:%(accent)s}\n"
        "p{margin-top:48px;font-family:%(body_font)s;font-size:40px;line-height:1.35;color:%(muted)s}\n"
        ".mark{position:absolute;bottom:48px;left:0;width:1080px;text-align:center;font-family:%(body_font)s;font-weight:%(mark_weight)d;"
        "font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:%(watermark_color)s}\n"
        "</style></head><body>\n<div class=\"bar top\"></div>\n"
        "<div class=\"wrap\"><h1>" % fields + head + "</h1><p>" + esc(post["image_subtext"]) + "</p></div>\n"
        "<div class=\"mark\">" + esc(brand["watermark_text"]) + "</div>\n<div class=\"bar bottom\"></div>\n</body></html>\n")


def spec_posts(spec):
    if "posts" in spec:
        posts = spec["posts"]
        if not isinstance(posts, list) or not posts:
            raise ValueError("posts must be a non-empty list")
        return posts
    return [spec["post"]]


def build_doc(spec, today):
    prof = spec["profile"]
    items = []
    for n, post in enumerate(spec_posts(spec), 1):
        items.append({
            "item_ref": "a%d" % n,
            "title": post["title"],
            "body": compose_body(post, prof["cta"]),
            "notes": compose_notes(post),
            "media_source_url": None, "media_url": None,
            "media_source_code": build_card(prof["brand"], post),
            "posted_url": None, "schedule_date": None, "posted_date": None,
        })
    return {
        "schema_version": "1.0",
        "account_id": prof["account_id"],
        "property": prof["property"],
        "step": prof["step"],
        "content_type": "Post",
        "project_number": prof.get("project_number"),
        "item_count": len(items),
        "generated_on": today,
        "generated_by": prof["generated_by"],
        "items": items,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("outdir")
    ap.add_argument("--date", default=date.today().isoformat())
    ap.add_argument("--suffix", default="", help="text added to the import file name, such as Standalone")
    a = ap.parse_args(argv)
    try:
        with open(a.spec, "rb") as f:
            spec = json.loads(f.read().decode("utf-8"))
        doc = build_doc(spec, a.date)
    except (OSError, ValueError, KeyError) as e:
        print("BUILD PROBLEM: %r" % e)
        return 2
    os.makedirs(a.outdir, exist_ok=True)
    stamp = a.date.replace("-", "")
    prefix = spec["profile"].get("file_prefix") or spec["profile"]["property"]
    tail = ("_" + a.suffix.strip("_")) if a.suffix.strip("_") else ""
    jpath = os.path.join(a.outdir, "%s_Import_%s%s.json" % (prefix, stamp, tail))
    cta_path = os.path.join(a.outdir, "%s_CTA_%s.txt" % (prefix, stamp))
    with open(jpath, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    with open(cta_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(spec["profile"]["cta"].replace("\r\n", "\n").strip())
    print("wrote %s (%d posts, %d bytes)" % (jpath, len(doc["items"]), os.path.getsize(jpath)))
    print("wrote %s (the Call to Action text for the validator, not delivered)" % cta_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
