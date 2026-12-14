#!/usr/bin/env python3
"""Self test for validate_import.py and build_import.py. Run it after any change to either script.

  python3 -I -B selftest.py

It builds the prototype post from fixtures/prototype.json and confirms the validator passes it with no
failure and no warning. That is the passing control. A batch of two posts, with the same source and the
same Call to Action, is a second passing control. Then it breaks the post one way at a time. Each break
records the reason it was built to produce, and the test compares that reason with the validator's own.
A break meant to fail must fail with that reason. A break meant to warn must warn with that reason and
must not fail. The last group tests the build script: the batch numbering, the retired Credit fields,
and the heading weight that follows the font link.
Exit status 0 means every case behaved.
"""
import argparse
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_import as b  # noqa: E402
import validate_import as v  # noqa: E402

with open(os.path.join(HERE, "..", "fixtures", "prototype.json"), "rb") as fh:
    SPEC = json.loads(fh.read().decode("utf-8"))
CTA = SPEC["profile"]["cta"]
DOC = b.build_doc(SPEC, "2026-12-14")
BODY = DOC["items"][0]["body"]
CARD = DOC["items"][0]["media_source_code"]
TITLE = DOC["items"][0]["title"]

POST2 = copy.deepcopy(SPEC["post"])
POST2.update(
    title="A supplier audit and the repeat findings",
    hook="A supplier audit found 12 open corrective actions after one quarter. Nine were repeats.",
    commentary=[
        "The audit team logged each open item on a shared tracker. By the third week the tracker held more repeats than new findings.",
        "Repeats pointed to the same root cause. Two shifts used different setup sheets for the same machine, and neither sheet matched the drawing.",
        "Closing the gap took one change. The plant kept a single controlled setup sheet and retired every other copy.",
    ],
    key_points=["Count repeats before you count findings.", "One controlled document beats two good ones.",
                "Retire old copies the day the new one ships."],
    image_headline="Nine of twelve were repeats", image_subtext="What a supplier audit really found",
    headline_emphasis="repeats")
POST2["credit"] = dict(SPEC["post"]["credit"], article_title="Supplier Audit Notes", updated="January 2026")


def args(cta=CTA, **extra):
    ns = argparse.Namespace(sentence_limit=0, allow_tell=[], forbid=["interviewer"], max_items=60,
                            max_bytes=240000, cta=cta, existing_titles=[])
    for k, val in extra.items():
        setattr(ns, k, val)
    return ns


def run(doc, **extra):
    text = doc if isinstance(doc, str) else json.dumps(doc, ensure_ascii=False, indent=2)
    return v.validate(text.encode("utf-8"), text, args(**extra))


def fresh():
    return copy.deepcopy(DOC)


def body(d, s):
    d["items"][0]["body"] = s
    return d


def sub(old, new):
    assert old in BODY, old
    return lambda d: body(d, BODY.replace(old, new, 1))


def notes(d, s):
    d["items"][0]["notes"] = s
    return d


def batch_doc(post2=None, **spec_extra):
    spec = copy.deepcopy(SPEC)
    spec.pop("post")
    spec["posts"] = [copy.deepcopy(SPEC["post"]), copy.deepcopy(post2 or POST2)]
    spec.update(spec_extra)
    return b.build_doc(spec, "2026-12-14")


NOTES = DOC["items"][0]["notes"]
CASES = []


def case(name, expect, level="fail", extra=None):
    def deco(fn):
        CASES.append((name, expect, level, extra or {}, fn))
        return fn
    return deco


# ---- Structure and order
case("the Call to Action is missing", "does not end with the Call to Action")(
    lambda d: body(d, BODY[: BODY.index("Need an outside")].rstrip()))
case("the Call to Action text was changed", "does not end with the Call to Action")(
    sub("We take on", "They take on"))
case("the Call to Action shares a block with the Credit", "own block")(
    sub("2026).\n\nNeed", "2026).\nNeed"))
case("the Credit comes after the Call to Action", "does not end with the Call to Action")(
    lambda d: body(d, BODY[: BODY.index("Credit:")] + CTA + "\n\n" + BODY[BODY.index("Credit:"): BODY.index("Need an outside")].rstrip()))
case("the Curated From line is missing", "Curated From")(
    sub("An article from FixturFab, summarized here.\n\n", ""))
case("the Curated From line has the review form", "Curated From")(
    sub("An article from FixturFab, summarized here.", "An article from FixturFab compares the cost of DIY test fixtures versus custom-built."))
case("the Curated From line runs two sentences", "Curated From")(
    sub("summarized here.", "summarized here. It is worth a read."))
case("the Commentary is missing", "Commentary is missing")(
    lambda d: body(d, "\n\n".join(BODY.split("\n\n")[:2] + BODY.split("\n\n")[5:])))
case("the Key points label is missing", "Key Points are missing")(sub("Key points:\n\n", ""))
case("the Credit is missing", "Credit block is missing")(
    lambda d: body(d, BODY[: BODY.index("Credit:")] + CTA))
case("the Hook runs over two lines", "Hook must be one line")(
    sub("The parts are the small number.", "\nThe parts are the small number."))
case("two Key Points only", "Key Points hold 2")(
    lambda d: body(d, "\n\n".join(p for p in BODY.split("\n\n") if not p.startswith(("→ Warning", "→ Buying", "→ Before")))))
case("seven Key Points", "Key Points hold 7")(
    sub("Credit:", "→ One more point.\n\n→ Another point.\n\nCredit:"))
case("a Key Point starts with a hyphen", "Key Points are missing")(sub("→ Price the hours", "- Price the hours"))
case("the original prototype with hyphen markers", "hyphen")(
    lambda d: body(d, BODY.replace("→ ", "- ")))
case("a Key Point starts with a number", "Key Points are missing")(sub("→ Price the hours", "1. Price the hours"))
case("a Key Point starts with a bullet dot", "not in the character library")(sub("→ Price the hours", "• Price the hours"))

# ---- Credit and the retired tags
case("the Credit has no thanks line", "with thanks to")(sub("with thanks to the FixturFab Team", "by the FixturFab Team"))
case("the Credit has no quoted title", "quotation marks")(sub('"Test Fixture: Build vs. Buy Decision Guide"', "the guide"))
case("the Credit has no date", "(updated")(sub("(updated February 2026)", "(February 2026)"))
case("the Credit date is not a full month", "must end with")(sub("(updated February 2026)", "(updated Feb 2026)"))
case("a sentence follows the Credit", "must end with")(
    sub("(updated February 2026).", "(updated February 2026). The figures above are the author's own."))
case("a tag follows the Credit", "@ sign")(sub("(updated February 2026).", "(updated February 2026). @FixturFab"))
case("an at sign in the Commentary", "@ sign")(sub("A simple fixture", "Thanks @Someone. A simple fixture"))
case("an at sign in the Call to Action", "@ sign", extra={"cta": CTA + " Email @me."})(
    lambda d: body(d, BODY + " Email @me."))
case("the notes still hold Credit tags", "Credit tags")(
    lambda d: notes(d, NOTES + " Credit tags: FixturFab, none, unconfirmed"))

# ---- Voice: a standalone digest
case("the source is named in the Commentary", "named outside Curated From and the Credit", level="warn")(
    sub("A simple fixture takes", "FixturFab says a simple fixture takes"))
case("the author is named in the Commentary", "named outside the Credit", level="warn")(
    lambda d: body(d, BODY.replace("the FixturFab Team", "Jane Doe").replace("A simple fixture takes", "Jane Doe says a simple fixture takes")))
case("a review phrase in the Commentary", "review voice", level="warn")(
    sub("A simple fixture takes", "The author says a simple fixture takes"))
case("a review phrase in a Key Point", "review voice", level="warn")(
    sub("→ Price the hours, not the parts.", "→ The article argues that hours matter more than parts."))
case("four Commentary paragraphs", "Commentary holds 4", level="warn")(
    sub("Building still makes sense", "One more paragraph holds one more idea.\n\nBuilding still makes sense"))

# ---- Links
case("a web address in the Commentary", "link or a web address")(sub("A simple fixture", "See https://example.org. A simple fixture"))
case("a bare domain in the Commentary", "link or a web address")(sub("A simple fixture", "See dirksinstruments.com. A simple fixture"))
case("link markup in the Commentary", "link")(sub("A simple fixture", "[here](x) A simple fixture"))
case("a link in the Call to Action text", "Call to Action text holds a link",
     extra={"cta": CTA + " Visit dirksinstruments.com."})(
    lambda d: body(d, BODY + " Visit dirksinstruments.com."))

# ---- Style rules
case("an em dash", "em dash")(sub("The parts are", "The parts " + chr(0x2014) + " are"))
case("an en dash in the title", "en dash")(lambda d: d["items"][0].update(title="Build " + chr(0x2013) + " or buy a fixture") or d)
case("an emoji", "not in the character library")(sub("The hours are the big one.", "The hours are the big one \U0001F600"))
case("HTML in the body", "contains HTML")(sub("big one.", "<b>big</b> one."))
case("asterisk emphasis", "asterisk")(sub("big one.", "*big* one."))
case("an engagement phrase", "call to action")(sub("Before you build,", "Let me know in the comments. Before you build,"))
case("a writing tell word", "writing tell, word")(sub("The cause was three misaligned probes.", "The cause was pivotal."))
case("a banned word outside quotation marks", "writing tell, word")(
    sub("→ Price the hours, not the parts.", "→ Skip revolutionary ideas and price the hours."))
case("a banned word in quotation marks is the subject of the advice", "quoted writing tell", level="warn")(
    sub("→ Price the hours, not the parts.", '→ Skip platitudes such as "revolutionary" and price the hours.'))
case("a name to keep out", "forbidden", extra={"forbid": ["interviewer", "Dirks Instruments"]})(
    sub("A simple fixture", "Dirks Instruments says a simple fixture"))
case("@import in the body", "@ sign")(sub("A simple fixture", "@import. A simple fixture"))
case("a bracket template note", "double parentheses")(sub("A simple fixture", "((note)) A simple fixture"))
case("a template variable left in", "template variable")(sub("A simple fixture", "%topic% A simple fixture"))

# ---- Notes
case("notes hold Hook 2", "Hook 2")(lambda d: notes(d, "Hook 2: x. " + NOTES))
case("notes hold Share text", "Share text")(lambda d: notes(d, NOTES + " Share text: x"))
case("notes miss the image headline", "missing Image headline")(lambda d: notes(d, NOTES.replace("Image headline:", "Headline:")))
case("notes miss the image subtext", "missing Image subtext")(lambda d: notes(d, NOTES.replace("Image subtext:", "Subtext:")))
case("notes out of order", "out of order")(lambda d: notes(d, "Image subtext: y Image headline: x"))
case("notes empty", "notes is empty")(lambda d: notes(d, ""))

# ---- Envelope and file
case("item_count mismatch", "item_count is")(lambda d: d.update(item_count=2) or d)
case("two items over a limit of one", "over the 1 item limit", extra={"max_items": 1})(
    lambda d: batch_doc())
case("two items with one title", "title repeats")(
    lambda d: batch_doc(post2=dict(POST2, title=TITLE)))
case("a title already on the property", "already exists on the property", extra={"existing_titles": [TITLE.upper()]})(
    lambda d: d)
case("bad schema version", "schema_version")(lambda d: d.update(schema_version="2.0") or d)
case("account_id as a string", "account_id")(lambda d: d.update(account_id="6") or d)
case("unknown envelope field", "unknown field")(lambda d: d.update(author="x") or d)
case("unknown item field", "unknown field")(lambda d: d["items"][0].update(hooks="x") or d)
case("title missing", "title is missing")(lambda d: d["items"][0].update(title="") or d)
case("a URL in posted_url is flagged", "a URL is present", level="warn")(lambda d: d["items"][0].update(posted_url="https://x.example/p") or d)
case("a body over 3000 characters", "over the 3000 character limit")(
    sub("Building still makes sense", ("The fixture failed on the line again and we measured every pin by hand. " * 40) + "Building still makes sense"))
case("the card is missing", "image card is missing")(lambda d: d["items"][0].update(media_source_code=None) or d)
case("the card is not locked to size", "1080px")(lambda d: d["items"][0].update(media_source_code=CARD.replace("1350px", "900px")) or d)
case("the card has a script", "script tag")(lambda d: d["items"][0].update(media_source_code=CARD.replace("<body>", "<body><script>1</script>")) or d)
case("the card has an @import", "contains @import")(lambda d: d["items"][0].update(media_source_code=CARD.replace("<style>", "<style>\n@import url(x);")) or d)
case("the card asks for a weight the font link lacks", "heading weight", level="warn")(
    lambda d: d["items"][0].update(media_source_code=CARD.replace("font-weight:900", "font-weight:700")) or d)
case("the file is over the byte limit", "byte limit")(lambda d: d["items"][0].update(media_source_code=CARD.replace("</style>", "</style><!-- " + "x" * 241000 + " -->")) or d)
case("no Call to Action text was given", "no Call to Action text", extra={"cta": ""})(lambda d: d)

# ---- Warnings
case("a body under 250 characters", "under 250 characters", level="warn", extra={"cta": "Call us."})(
    lambda d: body(d, "\n\n".join(["Short hook.", "An article from A, summarized here.", "Short.", "Key points:", "→ a", "→ b", "→ c",
                                   'Credit: A, with thanks to B for "C" (updated May 2026).', "Call us."])))
case("a hook over 180 characters", "first line is", level="warn")(
    sub("Teams often budget", "Teams often and again and again and again and again and again and again and again and again and again and again and again budget"))
case("a sentence of 40 words", "40 words or more", level="warn")(
    sub("A simple fixture", " ".join(["word"] * 41) + ". A simple fixture"))

# ---- Batch warnings
case("two posts share a run of words", "share a run of 8", level="warn")(
    lambda d: batch_doc(post2=dict(POST2, commentary=[
        "The audit team logged each open item on a shared tracker. By the third week the tracker held more repeats than new findings.",
        "A simple fixture takes 40 to 80 hours to build, plus two or three rounds of debugging.",
        POST2["commentary"][2]])))
case("two posts open alike", "open with the same four words", level="warn")(
    lambda d: batch_doc(post2=dict(POST2, hook="Teams often budget $500 for parts and forget the audit hours.")))
case("two posts close alike", "close with the same four words", level="warn")(
    lambda d: batch_doc(post2=dict(POST2, key_points=POST2["key_points"][:2] + [SPEC["post"]["key_points"][-1]])))


def clean(name, fn, **extra):
    return (name, fn, extra)


CLEAN = [
    clean("a batch of two with one source and one Call to Action passes with nothing", lambda d: batch_doc()),
    clean("an author named in the Credit only passes with nothing",
          lambda d: body(d, BODY.replace("the FixturFab Team", "Jane Doe"))),
    clean("a title not on the property passes", lambda d: d, existing_titles=["Some other title entirely"]),
]


def builder_checks():
    """Cases for build_import.py. Each returns (ok, detail)."""
    out = []

    def check(name, ok, detail=""):
        out.append((name, bool(ok), detail))

    doc = batch_doc()
    check("a batch numbers item_ref a1 and a2 and sets item_count", [i["item_ref"] for i in doc["items"]] == ["a1", "a2"] and doc["item_count"] == 2)
    check("a one post spec still builds one item", DOC["item_count"] == 1 and DOC["items"][0]["item_ref"] == "a1")
    check("the notes hold the image headline and subtext only", NOTES.startswith("Image headline:") and "Credit tags" not in NOTES and "@" not in NOTES)
    check("the body of every post holds no at sign", all("@" not in i["body"] for i in doc["items"]))
    for key in ("tags", "note"):
        spec = copy.deepcopy(SPEC)
        spec["post"]["credit"][key] = [] if key == "tags" else "x"
        try:
            b.build_doc(spec, "2026-12-14")
            check("a credit with %s is refused" % key, False, "no error")
        except ValueError:
            check("a credit with %s is refused" % key, True)
    for label, link, want in (
            ("a link that loads weights 400 and 600 gives heading 600", "https://fonts.googleapis.com/css2?family=Archivo:wght@400;600&display=swap", "font-weight:600;font-size:104px"),
            ("a link that loads weights 500 and 900 gives heading 900", "https://fonts.googleapis.com/css2?family=Inter:wght@500;900&display=swap", "font-weight:900;font-size:104px"),
            ("a link that loads a range 400..900 gives heading 900", "https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&display=swap", "font-weight:900;font-size:104px"),
            ("no font link gives heading 900", "", "font-weight:900;font-size:104px")):
        spec = copy.deepcopy(SPEC)
        spec["profile"]["brand"]["font_import"] = link
        card = b.build_doc(spec, "2026-12-14")["items"][0]["media_source_code"]
        d = copy.deepcopy(DOC)
        d["items"][0]["media_source_code"] = card
        rep = run(d)
        check(label, want in card and not [w for w in rep.warns if "heading weight" in w[1]], "%r" % [w[1] for w in rep.warns])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.parse_args()
    bad = 0
    total = 1
    rep = run(fresh())
    if rep.fails or rep.warns:
        bad += 1
        print("NOT OK  passing control: the prototype should pass with nothing. Got fails %r warns %r" % (rep.fails, rep.warns))
    else:
        print("ok      passing control: the prototype passes with no failure and no warning")
    for name, fn, extra in CLEAN:
        total += 1
        rep = run(fn(fresh()), **extra)
        if rep.fails or rep.warns:
            bad += 1
            print("NOT OK  %s. Fails %r. Warns %r." % (name, [m for _, m in rep.fails], [m for _, m in rep.warns]))
        else:
            print("ok      %s" % name)
    for name, expect, level, extra, fn in CASES:
        total += 1
        extra = dict(extra)
        d = fn(fresh())
        rep = run(d, **extra)
        hits = rep.fails if level == "fail" else rep.warns
        got = [w + ": " + m for w, m in hits]
        okreason = any(expect in g for g in got)
        okbehavior = (bool(rep.fails) if level == "fail" else not rep.fails)
        if okreason and okbehavior:
            print("ok      %s (%s: %s)" % (name, level, expect))
        else:
            bad += 1
            print("NOT OK  %s. Wanted a %s with %r. Fails %r. Warns %r." % (name, level, expect, [m for _, m in rep.fails], [m for _, m in rep.warns]))
    for name, ok, detail in builder_checks():
        total += 1
        if ok:
            print("ok      build: %s" % name)
        else:
            bad += 1
            print("NOT OK  build: %s. %s" % (name, detail))
    print("%d cases, %d not as intended" % (total, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
