#!/usr/bin/env python3
"""Self test for validate_package.py, build_card.py, and check_card.py. Run it after any change to them.

  python3 -I selftest.py

The three seed article packages from the PS3 project are the passing controls. Each broken input is
built from one of them, records the reason it was built to fail, and is confirmed to fail for exactly
that reason. The test brief in fixtures/ carries only the key tables of the article template and the
html of the card template, as test data. Exit status 0 means every case behaved.
"""
import copy
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_card  # noqa: E402
import check_candidate
import check_writing
import check_card  # noqa: E402
import kb_brief  # noqa: E402
import validate_package as vp  # noqa: E402

FX = os.path.join(HERE, "fixtures")
results = {"ok": 0, "bad": []}


def read(name):
    with open(os.path.join(FX, name), "rb") as f:
        return f.read()


BRIEF_TEXT = read("test-brief.txt").decode("utf-8")
BRIEF = kb_brief.read_brief(BRIEF_TEXT)
SEEDS = {n: json.loads(read(n)) for n in sorted(os.listdir(FX)) if n.startswith("seed-")}
S1, S2, S3 = [SEEDS[k] for k in sorted(SEEDS)]
# S1: new source, reference author april-dunford. S2: reference source lennys-newsletter, new author.
# S3: new source and new author.


def dump(d):
    return json.dumps(d, ensure_ascii=False, indent=2).encode("utf-8")


def record(name, ok, detail=""):
    if ok:
        results["ok"] += 1
        print("ok    %s" % name)
    else:
        results["bad"].append(name)
        print("BAD   %s  %s" % (name, detail))


def passes(name, raw, brief=BRIEF, allow_long=False):
    rep = vp.validate(raw, brief, allow_long)
    record("pass: " + name, not rep.failures, rep.text())


def fails(name, why, raw, brief=BRIEF, allow_long=False):
    """why is the code the break was built to fail with. The report must give that code and no other."""
    rep = vp.validate(raw, brief, allow_long)
    record("fail: %s (%s)" % (name, why), rep.codes == {why}, "got %s\n%s" % (sorted(rep.codes), rep.text()))


def mut(seed, fn):
    d = copy.deepcopy(seed)
    fn(d)
    return dump(d)


def with_excluded(terms):
    t = BRIEF_TEXT.replace("Excluded terms: Not set", "Excluded terms: %s" % terms)
    return kb_brief.read_brief(t)


def run_package_cases():
    # controls
    for n, d in SEEDS.items():
        passes("seed " + n, read(n))
    passes("Excluded terms Not set means none (all seeds pass above)", read(sorted(SEEDS)[0]))
    # the builder writes a package the validator passes, with the envelope from the brief
    import build_package  # noqa: E402
    built = build_package.build(BRIEF, {k: S2[k] for k in ("article", "sources", "authors")}, "2026-12-05")
    passes("package built by build_package.py from the fields", dump(built))
    record("build_package.py takes the envelope from the brief",
           built["kb_key"] == "mpx" and built["schema_version"] == "kb-article-2" and built["generated_by"].endswith("Draft G"))
    # the limit counts characters for a varchar and bytes for text
    passes("varchar 255 counts characters, 255 two byte letters pass", mut(S1, lambda d: d["article"].update(meta_title="é" * 255)))
    fails("varchar 256 characters", "over-limit", mut(S1, lambda d: d["article"].update(meta_title="é" * 256)))
    passes("text counts bytes, 32767 two byte letters pass", mut(S1, lambda d: d["article"].update(takeaway="é" * 32767)))
    fails("text 65,536 bytes", "over-limit", mut(S1, lambda d: d["article"].update(takeaway="é" * 32768)))
    fails("meta_description 321 characters", "over-limit", mut(S1, lambda d: d["article"].update(meta_description="a" * 321)))
    fails("question 501 characters", "over-limit", mut(S1, lambda d: d["article"].update(question="a" * 501)))
    fails("citation_url 501 characters", "over-limit", mut(S1, lambda d: d["sources"][0].update(citation_url="https://e.com/" + "a" * 490)))

    # strict JSON
    raw = read(sorted(SEEDS)[0]).decode("utf-8")
    fails("byte order mark", "bom", b"\xef\xbb\xbf" + raw.encode("utf-8"))
    fails("trailing comma", "not-json", raw.replace('"sources": [', '"sources": [', 1).rstrip().rstrip("}").rstrip().rstrip(",").encode() + b",\n}")
    fails("single quotes", "not-json", raw.replace('"schema_version"', "'schema_version'", 1).encode())
    fails("duplicated key, which the server refuses and a loose check passes", "dup-key",
          raw.replace('"kb_key": "mpx",', '"kb_key": "mpx",\n  "kb_key": "mpx",', 1).encode())
    fails("not UTF-8", "not-utf8", raw.encode("latin-1", "replace").replace(b"?", b"\xe9", 1))
    fails("top level is a list", "not-json", b"[1]")

    # envelope
    fails("schema version 1", "schema-version", mut(S1, lambda d: d.update(schema_version="kb-article-1")))
    fails("kb_key does not match the brief", "kb-key", mut(S1, lambda d: d.update(kb_key="other")))
    fails("generated_on not a date", "bad-date", mut(S1, lambda d: d.update(generated_on="2026-13-40")))
    fails("envelope key missing", "missing-key", mut(S1, lambda d: d.pop("generated_by")))
    fails("unknown envelope key", "unknown-key", mut(S1, lambda d: d.update(extra="x")))
    rep = vp.validate(mut(S1, lambda d: d.update(generated_by="Sage_AI KB Instruction Set Draft G")), BRIEF)
    record("generated_by naming the brief's draft raises no warning", not any(l[1] == "generated-by" for l in rep.lines))

    # the two lists
    fails("authors a dict, not a list, which the server refuses and a loose check passes", "not-a-list", mut(S1, lambda d: d.update(authors={"slug": "april-dunford"})))
    fails("sources a string, not a list", "not-a-list", mut(S1, lambda d: d.update(sources="x")))
    fails("sources empty", "empty-list", mut(S1, lambda d: d.update(sources=[])))
    fails("authors missing", "missing-key", mut(S1, lambda d: d.pop("authors")))
    fails("citation_url not http, ftp", "non-http", mut(S1, lambda d: d["sources"][0].update(citation_url="ftp://example.com/x")))
    fails("citation_url not an address", "non-http", mut(S1, lambda d: d["sources"][0].update(citation_url="example.com/x")))
    fails("publication_url not http", "non-http", mut(S1, lambda d: d["sources"][0].update(publication_url="www.example.com")))
    fails("external_url not http", "non-http", mut(S3, lambda d: d["authors"][0].update(external_url="linkedin.com/in/x")))
    passes("external_url empty", mut(S3, lambda d: d["authors"][0].update(external_url="")))
    fails("citation_url missing", "missing-key", mut(S2, lambda d: d["sources"][0].pop("citation_url")))
    fails("credit listed twice", "dup-credit", mut(S2, lambda d: d["sources"].append(copy.deepcopy(d["sources"][0]))))

    # credit rules
    fails("reference carrying a profile", "reference-with-profile", mut(S1, lambda d: d["authors"][0].update(author_first="April", author_last="Dunford")))
    fails("reference to a source carrying a profile", "reference-with-profile", mut(S2, lambda d: d["sources"][0].update(source_name="Lenny's Newsletter")))
    fails("retired author credited", "retired-credit", mut(S1, lambda d: d["authors"].__setitem__(0, {"slug": "retired-person"})))
    fails("retired source credited", "retired-credit", mut(S2, lambda d: d["sources"].__setitem__(0, {"slug": "old-journal", "citation_url": "https://e.com/a"})))
    fails("new slug with no profile", "unknown-credit", mut(S1, lambda d: d["authors"].__setitem__(0, {"slug": "someone-new"})))
    fails("new author missing author_last", "missing-key", mut(S3, lambda d: d["authors"][0].pop("author_last")))
    fails("new source missing source_name", "missing-key", mut(S3, lambda d: d["sources"][0].pop("source_name")))
    fails("author_full in the package", "unknown-key", mut(S3, lambda d: d["authors"][0].update(author_full="Matt Lerner")))
    fails("credit slug with a dot", "slug-form", mut(S3, lambda d: d["authors"][0].update(slug="matt.lerner")))
    fails("new author field over its limit", "over-limit", mut(S3, lambda d: d["authors"][0].update(author_title="a" * 256)))

    # the article
    fails("media_source_code in the article", "media-source-code", mut(S1, lambda d: d["article"].update(media_source_code="<html></html>")))
    fails("required title empty", "missing-key", mut(S1, lambda d: d["article"].update(title="")))
    fails("template key missing, takeaway", "missing-key", mut(S1, lambda d: d["article"].pop("takeaway")))
    passes("notes is optional", mut(S1, lambda d: d["article"].pop("notes", None)))
    fails("unknown article key, format", "unknown-key", mut(S1, lambda d: d["article"].update(format="markdown")))
    fails("article not an object", "missing-key", mut(S1, lambda d: d.update(article="x")))
    fails("slug with a dot", "slug-form", mut(S1, lambda d: d["article"].update(slug="my.article")))
    fails("slug with a capital", "slug-form", mut(S1, lambda d: d["article"].update(slug="My-article")))
    fails("slug already held in a registry", "slug-taken", mut(S1, lambda d: d["article"].update(slug="april-dunford")))
    fails("hub not in the brief", "hub-unknown", mut(S1, lambda d: d["article"].update(hub="made-up-hub")))
    passes("hub at Draft status is a place an article can go", mut(S3, lambda d: None))
    fails("target keyword is a hub head term", "keyword-is-head-term", mut(S1, lambda d: d["article"].update(target_keyword="Market Research")))
    body = S1["article"]["body"]
    fails("body opens at H3", "body-opening", mut(S1, lambda d: d["article"].update(body="### Deep\n\n" + body)))
    fails("body holds an H1", "body-h1", mut(S1, lambda d: d["article"].update(body=body + "\n\n# Second title\n\nMore.")))
    passes("a hash line inside a code fence is not an H1", mut(S1, lambda d: d["article"].update(body=body + "\n\n```\n# comment\n```\n")))
    fails("body under the range", "body-length", mut(S1, lambda d: d["article"].update(body="## Short\n\nA few words only.")))
    long_body = body + "\n\n" + ("More words here. " * 400)
    fails("body over the range", "body-length", mut(S1, lambda d: d["article"].update(body=long_body)))
    passes("body over the range with --allow-long", mut(S1, lambda d: d["article"].update(body=long_body)), allow_long=True)
    fails("body under the range with --allow-long still fails", "body-length",
          mut(S1, lambda d: d["article"].update(body="## Short\n\nA few words.")), allow_long=True)

    # excluded terms
    b = with_excluded("synergy; best in class")
    passes("excluded terms listed, none used", dump(S1), brief=b)
    fails("excluded term in the body", "excluded-term", mut(S1, lambda d: d["article"].update(body=body + "\n\nThere is real Synergy here.")), brief=b)
    fails("excluded term in a title", "excluded-term", mut(S1, lambda d: d["article"].update(title="Best in class pricing")), brief=b)
    fails("excluded term in a new author bio", "excluded-term", mut(S3, lambda d: d["authors"][0].update(bio="Known for synergy.")), brief=b)
    passes("excluded term in notes is not reader visible", mut(S1, lambda d: d["article"].update(notes="avoid synergy")), brief=b)
    passes("excluded term inside another word is not a match", mut(S1, lambda d: d["article"].update(takeaway="Synergyx is a made up word.")), brief=b)

    # brief problems
    for what, text in (
        ("brief missing part 7", BRIEF_TEXT[:BRIEF_TEXT.index("PART 7.")]),
        ("brief a summary", "KB Library Brief summary: Test Library, kb_key mpx."),
        ("brief with parts out of order", BRIEF_TEXT.replace("PART 3.", "PART 9.", 1)),
        ("brief without the card template heading", BRIEF_TEXT.replace("The Card Template", "Card", 1)),
        ("brief without a kb_key", BRIEF_TEXT.replace("kb_key: mpx", "kb_key: Not set", 1)),
        ("brief without a body length range", BRIEF_TEXT.replace("between 600 and 1500 words", "Not set", 1)),
    ):
        try:
            kb_brief.read_brief(text)
            record("brief problem: " + what, False, "was accepted")
        except kb_brief.BriefError:
            record("brief problem: " + what, True)


def run_card_cases():
    sub = "Reposition when the market changes, not when you are bored."
    for n, d in SEEDS.items():
        card = build_card.build(BRIEF, d["article"], sub)
        rep = check_card.check(card, d["article"], BRIEF)
        record("pass: card built for seed %s" % n, not rep.failures, rep.text())
    d = S1
    good = build_card.build(BRIEF, d["article"], sub)

    def cfail(name, why, card, article=None, brief=BRIEF, also=()):
        """The card must fail with the code built in. A break that truly breaks a second rule lists it in also."""
        rep = check_card.check(card, article or d["article"], brief)
        record("fail: card %s (%s)" % (name, why), rep.codes == {why} | set(also), "got %s\n%s" % (sorted(rep.codes), rep.text()))

    cfail("placeholder left", "placeholder", good.replace(sub, "[One line from the takeaway]"))
    amp = copy.deepcopy(d["article"]); amp["title"] = "Fit & Finish <fast>"
    card_amp = build_card.build(BRIEF, amp, sub)
    rep = check_card.check(card_amp, amp, BRIEF)
    record("pass: a title with & and < is escaped by the builder", not rep.failures and "Fit &amp; Finish &lt;fast&gt;" in card_amp, rep.text())
    cfail("raw ampersand", "unescaped", good.replace(sub, "Fit & finish"))
    cfail("raw less than sign", "unescaped", good.replace(sub, "a < b"))
    cfail("script added", "script", good.replace("</body>", "<script>1</script></body>"), also=("template-changed",))
    cfail("event handler added", "script", good.replace('<div class="card">', '<div class="card" onclick="x()">'), also=("template-changed",))
    cfail("headline differs from the title", "headline", good.replace('<div class="headline">%s' % d["article"]["title"], '<div class="headline">Something else'), also=("title-element",))
    cfail("title element differs", "title-element", good.replace("<title>%s" % d["article"]["title"], "<title>Other"))
    cfail("eyebrow is not the hub name", "eyebrow", good.replace('<div class="eyebrow">Positioning and Messaging', '<div class="eyebrow">Pricing'))
    cfail("watermark is not the publisher", "watermark", good.replace("M-PaX Test</div>", "Someone Else</div>"))
    cfail("custom property changed", "property", good.replace("--card-accent: #3aa17e", "--card-accent: #ff0000"))
    cfail("layout size changed", "template-changed", good.replace(".card { width:1200px", ".card { width:1201px"))
    cfail("weight changed", "template-changed", good.replace("font-weight:600; font-size:64px", "font-weight:700; font-size:64px"))
    cfail("font import rewritten", "font-import", good.replace("family=Raleway:wght@600", "family=Raleway:wght@700"), also=("template-changed",))
    cfail("two headlines", "element-count", good.replace('<div class="subtext">', '<div class="headline">x</div><div class="subtext">'), also=("template-changed",))
    # the font import is copied as given, and nothing in the check judges it
    rep = check_card.check(good, d["article"], BRIEF)
    record("pass: an @import line given by the standing instructions is neither failed nor warned", "@import" in good and not rep.lines, rep.text())
    link_text = BRIEF_TEXT.replace("@import url('https://fonts.googleapis.com/css2?family=Raleway:wght@600&family=Inter:wght@400&family=JetBrains+Mono:wght@600&display=swap');",
                                   "<link href=\"https://fonts.googleapis.com/css2?family=Raleway\" rel=\"stylesheet\">")
    lb = kb_brief.read_brief(link_text)
    c2 = build_card.build(lb, d["article"], sub)
    rep = check_card.check(c2, d["article"], lb)
    record("pass: any other line given as the font import is copied as given", "<link href" in c2 and not rep.failures, rep.text())
    nb = kb_brief.read_brief(BRIEF_TEXT.replace("- Card font import:", "- Unused:"))
    c3 = build_card.build(nb, d["article"], sub)
    rep = check_card.check(c3, d["article"], nb)
    record("pass: no font import in the standing instructions leaves the comment", "FONT IMPORT." in c3 and not rep.failures, rep.text())
    cfail("comment removed with no import given", "font-import", c3.replace("/* FONT IMPORT.", "/* X."), brief=nb, also=("template-changed",))
    nb2 = kb_brief.read_brief(BRIEF_TEXT.replace("- Card accent:", "- Unused2:"))
    rep = check_card.check(build_card.build(nb2, d["article"], sub), d["article"], nb2)
    record("pass: a property the standing instructions do not name keeps the neutral value", not rep.failures, rep.text())
    long_t = copy.deepcopy(d["article"]); long_t["title"] = "A long title " * 9
    rep = check_card.check(build_card.build(BRIEF, long_t, "x" * 81), long_t, BRIEF)
    record("warn: a long headline and subtext warn and do not fail", not rep.failures and {l[1] for l in rep.lines} == {"headline-long", "subtext-long"}, rep.text())


def run_v2_cases():
    good = {"candidate_version": 1, "candidate_id": "KBC_20261227_01", "type": "authority", "title": "T",
            "source_url": "https://example.com/a", "post_url": "", "author_name": "A B",
            "approved_date": "2026-12-27"}

    def cand(name, why, change):
        d = dict(good)
        d.update(change)
        out = check_candidate.check(json.dumps(d).encode("utf-8"))
        ok = not out if why is None else len(out) == 1 and why in out[0]
        record(name, ok, "; ".join(out))

    cand("pass: authority candidate", None, {})
    cand("pass: linkedin_post candidate", None, {"type": "linkedin_post", "post_url": "https://www.linkedin.com/posts/x"})
    cand("fail: post without post_url", "needs post_url", {"type": "linkedin_post"})
    cand("fail: authority with post_url", "leaves post_url empty", {"post_url": "https://www.linkedin.com/posts/x"})
    cand("fail: unknown type", "type must be", {"type": "video"})
    cand("fail: not approved", "missing approved_date", {"approved_date": ""})
    cand("fail: bad address", "not an http", {"source_url": "example.com"})
    cand("fail: article text carried", "unknown key", {"body": "text"})
    cand("pass: a summary is allowed", None, {"summary": "What it says."})
    waiting = dict(good, approved_date="")
    record("pass: a proposed candidate needs no approved_date",
           not check_candidate.check(json.dumps(waiting).encode("utf-8"), True))

    url = "https://www.linkedin.com/in/someone"
    line = "Commentary by [Some One](%s)." % url
    body = "## A heading\n\n%s\n\nText." % line
    record("pass: curator line under the first H2", vp.curator_line(body, url))
    record("pass: curator line with no blank line after the heading", vp.curator_line("## H\n%s\n\nText." % line, url))
    record("fail: curator line later in the body", not vp.curator_line("## H\n\nText.\n\n" + line, url))
    record("fail: no curator line", not vp.curator_line("## H\n\nText.", url))
    notes = "## H\n\nText.\n\n## Curator's notes\n\n%s\n\nMore." % line
    record("pass: curator's notes as the last section", vp.curator_notes_line(notes, url))
    record("fail: curator's notes is not the last section", not vp.curator_notes_line(notes + "\n\n## After\n\nText.", url))
    record("fail: no curator's notes section", not vp.curator_notes_line("## H\n\n" + line, url))
    name = sorted(SEEDS)[0]
    d = mut(SEEDS[name], lambda d: d)
    rep = vp.validate(d, BRIEF, False, url)
    record("fail: a package with no curator line, when one is asked for", [f for f in rep.text().splitlines() if "curator-line" in f] != [], rep.text())


def run_writing_cases():
    record("pass: plain sentences raise no writing warning", not check_writing.check_text("Ask the buyer. Write down what they say."))
    record("warn: a stock word", bool(check_writing.check_text("This is a crucial step.")))
    record("warn: not X but Y", bool(check_writing.check_text("It is not just a plan but a promise.")))
    record("warn: a long sentence", bool(check_writing.check_text("word " * 31)))


def main():
    run_writing_cases()
    run_v2_cases()
    run_package_cases()
    run_card_cases()
    total = results["ok"] + len(results["bad"])
    print("\n%d cases, %d behaved, %d did not" % (total, results["ok"], len(results["bad"])))
    if results["bad"]:
        print("did not behave:")
        for n in results["bad"]:
            print("  " + n)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
