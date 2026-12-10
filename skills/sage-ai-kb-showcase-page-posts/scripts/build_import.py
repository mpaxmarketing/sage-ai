#!/usr/bin/env python3
"""Build the two artifacts for one showcase post: the ProductSage import file and the image HTML.

  python3 -I build_import.py SPEC.json OUTDIR [--date YYYY-MM-DD]

SPEC.json holds two objects. "profile" holds the values read from the Content Profile Showcase section:
account_id, property, step, project_number, generated_by, file_prefix, cta, and brand (background, accent,
text, muted, watermark_color, watermark_text, heading_font, body_font, font_import). "post" holds the
written post: title, hook, curated_from, commentary (a list of paragraphs), key_points (a list of lines),
credit (source, authors, article_title, updated, note, tags), image_headline, image_subtext, and optionally
marker (a library character, default an arrow) and headline_emphasis (one word to colour in the headline).
Each tag is {name, address, status}. The address is a LinkedIn address or "none". The status is
confirmed or unconfirmed.

The script writes the file with json.dump, UTF-8 with no byte order mark. Run validate_import.py on the
result. Nothing here judges the writing.
"""
import argparse
import html
import json
import os
import sys
from datetime import date


def compose_credit(c):
    parts = ["Credit: %s, with thanks to %s for \"%s\" (updated %s)." % (
        c["source"], c["authors"], c["article_title"], c["updated"])]
    if c.get("note"):
        parts.append(c["note"].strip())
    parts.append(" ".join("@" + t["name"].lstrip("@") for t in c["tags"]))
    return " ".join(parts)


def compose_body(post, cta):
    marker = post.get("marker", "→")
    blocks = [post["hook"], post["curated_from"]]
    blocks.extend(post["commentary"])
    blocks.append("Key points:")
    blocks.extend("%s %s" % (marker, k) for k in post["key_points"])
    blocks.append(compose_credit(post["credit"]))
    blocks.append(cta.replace("\r\n", "\n").strip())
    return "\n\n".join(blocks)


def compose_notes(post):
    tags = "; ".join("%s, %s, %s" % (t["name"].lstrip("@"), t["address"], t["status"]) for t in post["credit"]["tags"])
    return "Image headline: %s Image subtext: %s Credit tags: %s" % (
        post["image_headline"].strip(), post["image_subtext"].strip(), tags)


def esc(s):
    return html.escape(s, quote=False)


def build_card(brand, post):
    head = esc(post["image_headline"])
    word = post.get("headline_emphasis")
    if word and esc(word) in head:
        head = head.replace(esc(word), "<em>%s</em>" % esc(word), 1)
    font = brand.get("font_import", "")
    link = '<link rel="stylesheet" href="%s">\n' % font if font.startswith("https://") else ""
    return (
        '<!DOCTYPE html>\n<html lang="en"><head><meta charset="UTF-8">\n' + link +
        "<style>\n*{margin:0;padding:0;box-sizing:border-box}\n"
        "html,body{width:1080px;height:1350px;overflow:hidden;background:%(background)s}\n"
        ".bar{position:absolute;left:0;width:1080px;height:10px;background:%(accent)s}\n"
        ".top{top:0}.bottom{bottom:0}\n"
        ".wrap{position:absolute;left:90px;right:90px;top:180px}\n"
        "h1{font-family:%(heading_font)s;font-weight:900;font-size:104px;line-height:1.02;letter-spacing:-0.02em;color:%(text)s}\n"
        "h1 em{font-style:normal;color:%(accent)s}\n"
        "p{margin-top:48px;font-family:%(body_font)s;font-size:40px;line-height:1.35;color:%(muted)s}\n"
        ".mark{position:absolute;bottom:48px;left:0;width:1080px;text-align:center;font-family:%(body_font)s;font-weight:500;"
        "font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:%(watermark_color)s}\n"
        "</style></head><body>\n<div class=\"bar top\"></div>\n"
        "<div class=\"wrap\"><h1>" % brand + head + "</h1><p>" + esc(post["image_subtext"]) + "</p></div>\n"
        "<div class=\"mark\">" + esc(brand["watermark_text"]) + "</div>\n<div class=\"bar bottom\"></div>\n</body></html>\n")


def build_doc(spec, today):
    prof, post = spec["profile"], spec["post"]
    card = build_card(prof["brand"], post)
    return {
        "schema_version": "1.0",
        "account_id": prof["account_id"],
        "property": prof["property"],
        "step": prof["step"],
        "content_type": "Post",
        "project_number": prof.get("project_number"),
        "item_count": 1,
        "generated_on": today,
        "generated_by": prof["generated_by"],
        "items": [{
            "item_ref": "a1",
            "title": post["title"],
            "body": compose_body(post, prof["cta"]),
            "notes": compose_notes(post),
            "media_source_url": None, "media_url": None,
            "media_source_code": card,
            "posted_url": None, "schedule_date": None, "posted_date": None,
        }],
    }, card


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("outdir")
    ap.add_argument("--date", default=date.today().isoformat())
    a = ap.parse_args(argv)
    try:
        with open(a.spec, "rb") as f:
            spec = json.loads(f.read().decode("utf-8"))
        doc, card = build_doc(spec, a.date)
    except (OSError, ValueError, KeyError) as e:
        print("BUILD PROBLEM: %r" % e)
        return 2
    os.makedirs(a.outdir, exist_ok=True)
    stamp = a.date.replace("-", "")
    prefix = spec["profile"].get("file_prefix") or spec["profile"]["property"]
    jpath = os.path.join(a.outdir, "%s_Import_%s.json" % (prefix, stamp))
    hpath = os.path.join(a.outdir, "%s_Card_%s.html" % (prefix, stamp))
    cta_path = os.path.join(a.outdir, "%s_CTA_%s.txt" % (prefix, stamp))
    with open(jpath, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    with open(hpath, "w", encoding="utf-8", newline="\n") as f:
        f.write(card)
    with open(cta_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(spec["profile"]["cta"].replace("\r\n", "\n").strip())
    print("wrote %s (%d bytes)" % (jpath, os.path.getsize(jpath)))
    print("wrote %s (%d bytes)" % (hpath, os.path.getsize(hpath)))
    print("wrote %s (the Call to Action text for the validator)" % cta_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
