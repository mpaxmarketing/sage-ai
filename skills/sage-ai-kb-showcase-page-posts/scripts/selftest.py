#!/usr/bin/env python3
"""Self test for validate_import.py. Run it after any change to the validator.

  python3 -I -B selftest.py

It builds the prototype post from fixtures/prototype.json and confirms the validator passes it with no
failure and no warning. That is the passing control. Then it breaks the post one way at a time. Each
break records the reason it was built to produce, and the test compares that reason with the validator's
own. A break meant to fail must fail with that reason. A break meant to warn must warn with that reason
and must not fail. The original prototype, with hyphen list markers, must fail for the hyphen.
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
DOC, CARD = b.build_doc(SPEC, "2026-12-10")
BODY = DOC["items"][0]["body"]


def args(cta=CTA, **extra):
    ns = argparse.Namespace(sentence_limit=0, allow_tell=[], forbid=["interviewer"], max_items=60,
                            max_bytes=240000, cta=cta)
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
    lambda d: body(d, BODY.replace("@FixturFab\n\nNeed", "@FixturFab\nNeed")))
case("the Credit comes after the Call to Action", "does not end with the Call to Action")(
    lambda d: body(d, BODY[: BODY.index("Credit:")] + CTA + "\n\n" + BODY[BODY.index("Credit:"): BODY.index("Need an outside")].rstrip()))
case("the Curated From line is missing", "Curated From")(
    sub("An article from FixturFab compares the cost of DIY test fixtures versus custom-built.\n\n", ""))
case("the Commentary is missing", "Commentary is missing")(
    lambda d: body(d, "\n\n".join([BODY.split("\n\n")[0], BODY.split("\n\n")[1]] + BODY.split("\n\n")[5:])))
case("the Key points label is missing", "Key Points are missing")(sub("Key points:\n\n", ""))
case("the Credit is missing", "Credit block is missing")(
    lambda d: body(d, BODY[: BODY.index("Credit:")] + CTA))
case("the Hook runs over two lines", "Hook must be one line")(
    sub("The parts are the small number.", "\nThe parts are the small number."))
case("two Key Points only", "Key Points hold 2", )(
    lambda d: body(d, "\n\n".join(p for p in BODY.split("\n\n") if not p.startswith(("→ Ask", "→ Buying", "→ Document", "→ Hidden")))))
case("seven Key Points", "Key Points hold 7")(
    sub("Credit:", "→ One more point.\n\nCredit:"))
case("a Key Point starts with a hyphen", "Key Points are missing")(sub("→ Price the hours", "- Price the hours"))
case("the original prototype with hyphen markers", "hyphen")(
    lambda d: body(d, BODY.replace("→ ", "- ")))
case("a Key Point starts with a number", "Key Points are missing")(sub("→ Price the hours", "1. Price the hours"))
case("a Key Point starts with a bullet dot", "not in the character library")(sub("→ Price the hours", "• Price the hours"))

# ---- Credit and tags
case("the Credit has no thanks line", "with thanks to")(sub("with thanks to the FixturFab Team", "by the FixturFab Team"))
case("the Credit has no quoted title", "quotation marks")(sub('"Test Fixture: Build vs. Buy Decision Guide"', "the guide"))
case("the Credit has no date", "(updated")(sub("(updated February 2026)", "(February 2026)"))
case("the Credit has no tag", "no @tag")(sub(" @FixturFab", ""))
case("a tag is missing from the notes", "has no entry in Credit tags")(
    sub("@FixturFab", "@FixturFab and @Jane"))
case("the notes list a tag the Credit does not use", "does not tag it")(
    lambda d: notes(d, NOTES + "; Jane, none, unconfirmed"))
case("a tag status is not confirmed or unconfirmed", "has status")(
    lambda d: notes(d, NOTES.replace("unconfirmed", "probably")))
case("a confirmed tag with no address", "no LinkedIn address")(
    lambda d: notes(d, NOTES.replace("none, unconfirmed", "none, confirmed")))
case("Credit tags is not a list of entries", "not a list of entries")(
    lambda d: notes(d, NOTES.replace("FixturFab, none, unconfirmed", "FixturFab unconfirmed")))

# ---- Links and the at sign
case("a web address in the Commentary", "link or a web address")(sub("A simple fixture", "See https://example.org. A simple fixture"))
case("a bare domain in the Commentary", "link or a web address")(sub("A simple fixture", "See dirksinstruments.com. A simple fixture"))
case("link markup in the Commentary", "link")(sub("A simple fixture", "[here](x) A simple fixture"))
case("an at sign outside the Credit", "outside the Credit block")(sub("A simple fixture", "Thanks @Someone. A simple fixture"))
case("a link in the Call to Action text", "Call to Action text holds a link",
     extra={"cta": CTA + " Visit dirksinstruments.com."})(
    lambda d: body(d, BODY + " Visit dirksinstruments.com."))

# ---- Style rules
case("an em dash", "em dash")(sub("The parts are", "The parts " + chr(0x2014) + " are"))
case("an en dash in the title", "en dash")(lambda d: d["items"][0].update(title="Build " + chr(0x2013) + " or buy a fixture") or d)
case("an emoji", "not in the character library")(sub("The hours are the big one.", "The hours are the big one \U0001F600"))
case("HTML in the body", "contains HTML")(sub("big one.", "<b>big</b> one."))
case("asterisk emphasis", "asterisk")(sub("big one.", "*big* one."))
case("an engagement phrase", "call to action")(sub("Document probe maps", "Let me know in the comments. Document probe maps"))
case("a writing tell word", "writing tell")(sub("The risk is the core consideration.", "The risk is pivotal."))
case("a name to keep out", "forbidden", extra={"forbid": ["interviewer", "Dirks Instruments"]})(
    sub("A simple fixture", "Dirks Instruments says a simple fixture"))
case("@import in the body", "contains @import")(sub("A simple fixture", "@import. A simple fixture"))
case("a bracket template note", "double parentheses")(sub("A simple fixture", "((note)) A simple fixture"))
case("a template variable left in", "template variable")(sub("A simple fixture", "%topic% A simple fixture"))

# ---- Notes
case("notes hold Hook 2", "Hook 2")(lambda d: notes(d, "Hook 2: x. " + NOTES))
case("notes hold Share text", "Share text")(lambda d: notes(d, NOTES + " Share text: x"))
case("notes miss the image headline", "missing Image headline")(lambda d: notes(d, NOTES.replace("Image headline:", "Headline:")))
case("notes miss the image subtext", "missing Image subtext")(lambda d: notes(d, NOTES.replace("Image subtext:", "Subtext:")))
case("notes miss Credit tags", "missing Credit tags")(lambda d: notes(d, NOTES.split(" Credit tags:")[0]))
case("notes out of order", "out of order")(
    lambda d: notes(d, "Credit tags: FixturFab, none, unconfirmed; Image headline: x Image subtext: y"))
case("notes empty", "notes is empty")(lambda d: notes(d, ""))

# ---- Envelope and file
case("two items", "A run makes one post")(lambda d: (d["items"].append(dict(d["items"][0], item_ref="a2", title="Another title here")), d.update(item_count=2), d)[2])
case("item_count mismatch", "item_count is")(lambda d: d.update(item_count=2) or d)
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
case("the file is over the byte limit", "byte limit")(lambda d: d["items"][0].update(media_source_code=CARD.replace("</style>", "</style><!-- " + "x" * 241000 + " -->")) or d)
case("no Call to Action text was given", "no Call to Action text", extra={"cta": ""})(lambda d: d)

# ---- Warnings
case("a body under 250 characters", "under 250 characters", level="warn", extra={"cta": "Call us."})(
    lambda d: body(d, "\n\n".join(["Short hook.", "An article from A compares B.", "Short.", "Key points:", "→ a", "→ b", "→ c",
                                   'Credit: A, with thanks to B for "C" (updated May 2026). @A', "Call us."])) and notes(d, "Image headline: x Image subtext: y Credit tags: A, none, unconfirmed"))
case("a hook over 180 characters", "first line is", level="warn")(
    sub("Teams often budget", "Teams often and again and again and again and again and again and again and again and again and again and again and again budget"))
case("a sentence of 40 words", "40 words or more", level="warn")(
    sub("A simple fixture", " ".join(["word"] * 41) + ". A simple fixture"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.parse_args()
    bad = 0
    # Passing control
    rep = run(fresh())
    if rep.fails or rep.warns:
        bad += 1
        print("NOT OK  passing control: the prototype should pass with nothing. Got fails %r warns %r" % (rep.fails, rep.warns))
    else:
        print("ok      passing control: the prototype passes with no failure and no warning")
    for name, expect, level, extra, fn in CASES:
        extra = dict(extra)
        d = fn(fresh())
        # a case may swap the Call to Action text given to the validator; the body keeps the profile text unless it says otherwise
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
    print("%d cases, %d not as intended" % (len(CASES) + 1, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
