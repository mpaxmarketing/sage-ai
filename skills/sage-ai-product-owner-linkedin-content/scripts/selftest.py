#!/usr/bin/env python3
"""Self test for validate_import.py. Run it after any change to the validator.

  python3 -I selftest.py [--controls DIR]

It builds one clean import file in memory and confirms the validator passes it with no failure and
no warning. Then it breaks the file one way at a time. Each break records the reason it was built
to produce, and the test compares that reason with the validator's own. A break meant to fail must
fail for that reason. A break meant to warn must warn for that reason and must not fail.
Exit status 0 means every case behaved.

--controls DIR names a folder of .txt files. Each file holds the body of one approved post. The
test checks that each passes with no failure and carries no Template label. The skill ships no
controls, because approved posts belong to one Product Owner. Use the voice anchors in the profile.
"""
import argparse
import copy
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate_import as v  # noqa: E402

CARD = (
    "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"UTF-8\">\n<style>\n"
    "html, body { width:1080px; height:1350px; overflow:hidden; background:#112233; }\n"
    "</style>\n</head>\n<body><div>Card</div></body>\n</html>"
)

# Three clean bodies that share no run of words, no opening, and no closing line.
BODIES = [
    "I ran this shop alone for six years.\n\n"
    "The first hire was a part time assembler. She started on a Tuesday and found three mistakes "
    "in my build notes before lunch.\n\n"
    "I had written those notes myself, years earlier, and read them a hundred times. I never saw "
    "the missing step.\n\n"
    "Now every new person gets one job on day one: read the notes and mark what confuses them.",

    "The test fixture took eleven weeks.\n\n"
    "Nobody warned me that a product with no test points needs a fixture before it needs a design "
    "review.\n\n"
    "We built three versions. The second one worked on the bench and failed on the line, because "
    "the line has vibration and the bench does not.\n\n"
    "→ Version one measured the wrong pin\n→ Version two shook loose\n"
    "→ Version three is still in use\n\n"
    "It looks rough. It ships every week.",

    "A customer called on a Friday afternoon with a cracked housing.\n\n"
    "He was calm about it. I was not.\n\n"
    "We sent a new part by courier and he was back at his bench by Monday. He never mentioned it "
    "again, and I never forgot the call.\n\n"
    "That housing is a different material now. The old one sits in a drawer in my office.\n\n"
    "I keep it there on purpose.",
]


def notes():
    return ("Hook 2: The first hire changed my day. Hook 3: Nobody warns you about this part. "
            "Image headline: The hard part was the notes. Image subtext: I could not see them. "
            "Share text: I ran this alone for years. Then I hired one person.")


def clean_item(n):
    return {
        "item_ref": "a%d" % n,
        "title": "Hiring the first employee and what changed %d" % n,
        "body": BODIES[(n - 1) % len(BODIES)],
        "notes": notes(),
        "schedule_date": None,
        "media_source_url": None,
        "media_url": None,
        "media_source_code": CARD,
    }


def clean_doc():
    items = [clean_item(1), clean_item(2)]
    return {
        "schema_version": "1.0", "account_id": 1, "property": "TEST_PROP", "step": "Draft",
        "content_type": "Post", "project_number": "1.2.3", "item_count": 2,
        "generated_on": "2026-11-17", "generated_by": "Selftest", "items": items,
    }


def args(**extra):
    ns = argparse.Namespace(sentence_limit=0, allow_tell=[], forbid=["interviewer"],
                            max_items=60, max_bytes=240000)
    for k, val in extra.items():
        setattr(ns, k, val)
    return ns


def run(doc_or_text, extra=None):
    text = doc_or_text if isinstance(doc_or_text, str) else json.dumps(doc_or_text, ensure_ascii=False, indent=2)
    return v.validate(text.encode("utf-8"), text, args(**(extra or {})))


def set_body(d, s, i=0):
    d["items"][i]["body"] = s
    return d


def add_third(d):
    d["items"].append(clean_item(3))
    d["item_count"] = 3
    return d


# Each case: a name, the reason it must produce, what it must produce (fail or warn), the break, and
# any validator options the case needs.
CASES = []


def case(name, expect, level="fail", extra=None):
    def deco(fn):
        CASES.append((name, expect, level, extra, fn))
        return fn
    return deco


# ---- Failures that held in version 2 and still hold.
@case("em dash in body", "em dash")
def _(d): return set_body(d, "I ran it alone " + chr(0x2014) + " for years.")
@case("en dash in title", "en dash")
def _(d): d["items"][0]["title"] = "Hiring " + chr(0x2013) + " the first employee"; return d
@case("em dash in generated_by", "em dash")
def _(d): d["generated_by"] = "Sage_AI " + chr(0x2014) + " session"; return d
@case("em dash in notes", "em dash")
def _(d): d["items"][1]["notes"] += " Extra " + chr(0x2014) + " text."; return d
@case("duplicate title", "title repeats")
def _(d): d["items"][1]["title"] = d["items"][0]["title"]; return d
@case("duplicate title, different case", "title repeats")
def _(d): d["items"][1]["title"] = d["items"][0]["title"].upper(); return d
@case("duplicate item_ref", "item_ref repeats")
def _(d): d["items"][1]["item_ref"] = "a1"; return d
@case("item_count mismatch", "item_count is")
def _(d): d["item_count"] = 15; return d
@case("unknown item field", "unknown field")
def _(d): d["items"][0]["hooks"] = "x"; return d
@case("unknown envelope field", "unknown field")
def _(d): d["author"] = "x"; return d
@case("title over 255 characters", "title is 256")
def _(d): d["items"][0]["title"] = "T" * 256; return d
@case("emoji in body", "not in the character library")
def _(d): return set_body(d, "I ran it alone \U0001F600")
@case("bullet dot not in library", "not in the character library")
def _(d): return set_body(d, "• A list line")
@case("emoticon", "emoticon")
def _(d): return set_body(d, "That went well :)")
@case("HTML in body", "contains HTML")
def _(d): return set_body(d, "I ran it <b>alone</b>.")
@case("asterisk emphasis", "asterisk")
def _(d): return set_body(d, "I ran it *alone*.")
@case("heading in body", "heading")
def _(d): return set_body(d, "# A heading\n\nText.")
@case("hyphen list", "hyphen")
def _(d): return set_body(d, "Items:\n\n- one\n- two")
@case("numbered list", "starts with a number")
def _(d): return set_body(d, "Items:\n\n1. one\n2. two")
@case("engagement call to action", "call to action")
def _(d): return set_body(d, "I ran it alone. Let me know in the comments.")
@case("template variable left in", "template variable")
def _(d): return set_body(d, "I ran %topic% alone.")
@case("template note left in", "double parentheses")
def _(d): return set_body(d, "I ran it alone. ((note))")
@case("interviewer named", "forbidden")
def _(d): return set_body(d, "The interviewer asked me about it.")
@case("a name to keep out", "forbidden", extra={"forbid": ["interviewer", "Pat Example"]})
def _(d): return set_body(d, "I ran it alone until Pat Example joined.")
@case("tell: stock word", "writing tell")
def _(d): return set_body(d, "This was a pivotal week for us.")
@case("tell: not X but Y", "writing tell")
def _(d): return set_body(d, "It is not just a hire, but a change.")
@case("tell: staged opener", "writing tell")
def _(d): return set_body(d, "Let's dive in.")
@case("tell: trailing -ing rider", "writing tell")
def _(d): return set_body(d, "We hired fast, highlighting our need.")
@case("notes missing hook 3", "missing Hook 3")
def _(d): d["items"][0]["notes"] = notes().replace("Hook 3:", "Hook three:"); return d
@case("notes missing share text", "missing Share text")
def _(d): d["items"][0]["notes"] = notes().replace("Share text:", "Share:"); return d
@case("notes missing image text", "missing Image headline")
def _(d): d["items"][0]["notes"] = notes().replace("Image headline:", "Headline:"); return d
@case("notes empty", "notes is empty")
def _(d): d["items"][0]["notes"] = ""; return d
@case("card missing", "image card is missing")
def _(d): d["items"][0]["media_source_code"] = None; return d
@case("card not locked to size", "1080px")
def _(d): d["items"][0]["media_source_code"] = CARD.replace("1350px", "900px"); return d
@case("card has em dash", "dash")
def _(d): d["items"][0]["media_source_code"] = CARD.replace("Card", "Card " + chr(0x2014) + " x"); return d
@case("card has script", "script tag")
def _(d): d["items"][0]["media_source_code"] = CARD.replace("<body>", "<body><script>1</script>"); return d
@case("bad schedule date", "YYYY-MM-DD")
def _(d): d["items"][0]["schedule_date"] = "11/17/2026"; return d
@case("bad schema version", "schema_version")
def _(d): d["schema_version"] = "2.0"; return d
@case("bad content type", "content_type")
def _(d): d["content_type"] = "Tweet"; return d
@case("account_id as string", "account_id")
def _(d): d["account_id"] = "6"; return d
@case("url over 255 characters", "255 characters")
def _(d): d["items"][0]["media_url"] = "https://x.example/" + "a" * 260; return d
@case("@import in a card", "contains @import")
def _(d): d["items"][0]["media_source_code"] = CARD.replace("<style>", "<style>\n@import url('https://fonts.googleapis.com/css2?family=Inter');"); return d
@case("@import in a card, upper case", "contains @import")
def _(d): d["items"][0]["media_source_code"] = CARD.replace("<style>", "<style>\n@IMPORT url(x);"); return d
@case("@import in a body", "contains @import")
def _(d): return set_body(d, "Write @import to load fonts.")
@case("more than 60 items", "60 item limit")
def _(d):
    d["items"] = [clean_item(n) for n in range(1, 62)]
    d["item_count"] = 61
    return d
@case("file over 240,000 bytes", "240000 byte limit")
def _(d): d["items"][0]["media_source_code"] = CARD.replace("</style>", "</style><!-- " + "x" * 241000 + " -->"); return d

# ---- Version 3 checks that fail.
@case("a body of 3,100 characters", "over the 3000 character limit")
def _(d):
    para = "The fixture failed on the line again and we measured every pin by hand."
    body = BODIES[0]
    while len(body) < 3100:
        body += "\n\n" + para
    return set_body(d, body)
@case("a sentence over the profile limit", "sentence of 10 words", extra={"sentence_limit": 10})
def _(d): return set_body(d, BODIES[0] + "\n\nOne two three four five six seven eight nine ten.")

# ---- Version 3 checks that warn.
@case("a body of 3,000 characters is not a failure", "over 2200 characters", level="warn")
def _(d):
    para = "The fixture failed on the line again and we measured every pin by hand."
    body = BODIES[0]
    while len(body) < 3000:
        body += "\n\n" + para
    return set_body(d, body[:3000])
@case("a body of 2,300 characters", "over 2200 characters", level="warn")
def _(d):
    para = "The fixture failed on the line again and we measured every pin by hand."
    body = BODIES[0]
    while len(body) < 2300:
        body += "\n\n" + para
    return set_body(d, body)
@case("a body of 100 characters", "under 250 characters", level="warn")
def _(d): return set_body(d, "I ran this shop alone for six years.\n\nThen I hired one person and it changed.")
@case("a question as the first line", "first line ends with a question mark", level="warn")
def _(d): return set_body(d, "Ever hired your first employee?\n\n" + BODIES[0].split("\n\n", 1)[1])
@case("a first line over 140 characters", "first line is", level="warn")
def _(d):
    first = ("I ran this shop alone for six years and I never once asked anyone to read my build notes "
             "until the day a part time assembler found three mistakes before lunch.")
    return set_body(d, first + "\n\n" + BODIES[0].split("\n\n", 1)[1])
@case("a sentence of 40 words", "40 words or more", level="warn")
def _(d):
    long = " ".join(["word"] * 41) + "."
    return set_body(d, BODIES[0] + "\n\n" + long)
@case("two posts sharing a paragraph", "share a run of", level="warn")
def _(d): return set_body(d, BODIES[1] + "\n\n" + BODIES[0].split("\n\n")[1], i=1)
@case("two posts opening with the same four words", "open with the same four words", level="warn")
def _(d): return set_body(d, "I ran this shop and then something changed.\n\n" + BODIES[1].split("\n\n", 1)[1], i=1)
@case("three posts ending on the same line", "close with the same four words", level="warn")
def _(d):
    add_third(d)
    for i in range(3):
        d["items"][i]["body"] += "\n\nThat is the whole story."
    return d
@case("a Template label is not required", "no label needed", level="none")
def _(d): return d
@case("a Template label with any value is accepted", "any value", level="none")
def _(d): d["items"][0]["notes"] = "Template: Example_Tag. " + notes(); return d


def controls(folder):
    out = []
    for path in sorted(glob.glob(os.path.join(folder, "*.txt"))):
        out.append((os.path.basename(path), open(path, encoding="utf-8").read().strip()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--controls", default=None)
    opts = ap.parse_args()
    bad = 0

    def check(label, ok, detail=""):
        nonlocal bad
        print(("ok    " if ok else "WRONG ") + label + (("  " + detail) if detail else ""))
        if not ok:
            bad += 1

    rep = run(clean_doc())
    check("clean file passes with no failure", not rep.fails, "; ".join(m for _, m in rep.fails[:3]))
    check("clean file passes with no warning", not rep.warns, "; ".join(m for _, m in rep.warns[:3]))

    for name, expect, level, extra, fn in CASES:
        d = fn(copy.deepcopy(clean_doc()))
        rep = run(d, extra)
        if level == "fail":
            hit = any(expect.lower() in m.lower() for _, m in rep.fails)
            got = [m for _, m in rep.fails][:2]
            check("fails: " + name, hit, "" if hit else "no failure containing %r; got %s" % (expect, got))
        elif level == "warn":
            hit = any(expect.lower() in m.lower() for _, m in rep.warns)
            got = [m for _, m in rep.warns][:2]
            ok = hit and not rep.fails
            detail = "" if ok else "wanted a warning containing %r and no failure; warnings %s, failures %s" % (
                expect, got, [m for _, m in rep.fails][:2])
            check("warns: " + name, ok, detail)
        else:
            check("passes: " + name, not rep.fails, "; ".join(m for _, m in rep.fails[:2]))

    text = json.dumps(clean_doc(), indent=2)[:-3]
    check("fails: truncated JSON", any("not valid JSON" in m for _, m in run(text).fails))
    text = json.dumps(clean_doc(), indent=2).replace('"Hiring the first', '"Hiring\nthe first', 1)
    check("fails: literal line break in a string", any("not valid JSON" in m for _, m in run(text).fails))
    text = json.dumps(clean_doc(), indent=2).rstrip("}") + ",}"
    check("fails: trailing comma", any("not valid JSON" in m for _, m in run(text).fails))
    rep = v.validate(b"\xef\xbb\xbf" + json.dumps(clean_doc()).encode(), json.dumps(clean_doc()), args())
    check("fails: byte order mark", any("byte order mark" in m for _, m in rep.fails))

    # Options and defaults that must loosen a check.
    d = clean_doc()
    d["items"][0]["media_source_code"] = CARD.replace("<style>", "<link rel=\"stylesheet\" href=\"https://fonts.googleapis.com/css2?family=Inter\">\n<style>")
    check("a card with a font link tag passes", not run(d).fails)
    d = clean_doc()
    d["items"] = [clean_item(n) for n in range(1, 61)]
    d["item_count"] = 60
    check("60 items pass", not run(d).fails)
    d = set_body(clean_doc(), BODIES[0] + "\n\nOne two three four five six seven eight nine ten.")
    check("no sentence cap by default", not run(d).fails)
    d = set_body(clean_doc(), "This was a pivotal week for us.")
    check("a tell can be allowed", not run(d, {"allow_tell": ["pivotal"]}).fails)
    d = set_body(clean_doc(), BODIES[0] + "\n\nWhat did I learn?")
    rep = run(d)
    check("a closing question warns and does not fail",
          not rep.fails and any("ends with a question" in m for _, m in rep.warns))

    # Controls: approved posts supplied by the Product Owner.
    if opts.controls:
        found = controls(opts.controls)
        if not found:
            check("controls folder holds at least one .txt file", False, opts.controls)
        for fname, body in found:
            d = clean_doc()
            d["items"] = [clean_item(1)]
            d["item_count"] = 1
            d["items"][0]["body"] = body
            rep = run(d)
            ok = not rep.fails and "Template:" not in d["items"][0]["notes"]
            warned = ("  (%d warning%s: %s)" % (len(rep.warns), "" if len(rep.warns) == 1 else "s",
                                               "; ".join(m for _, m in rep.warns[:2]))) if rep.warns else ""
            check("control passes with no Template label: " + fname,
                  ok, ("; ".join(m for _, m in rep.fails[:2]) if not ok else "") + warned)
    else:
        print("note  no --controls folder given, so no approved post was run as a passing control")

    print("\n%s" % ("All cases behaved." if not bad else "%d case(s) did not behave." % bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
