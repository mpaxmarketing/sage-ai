#!/usr/bin/env python3
"""Writes the article package from the fields, so the package is never written by hand.

  python3 -I build_package.py FIELDS.json BRIEF.txt OUT.json [--generated-on YYYY-MM-DD]

FIELDS.json holds three keys: article (an object), sources (a list), and authors (a list). The envelope
is added here: schema_version from the article template in the brief, kb_key from part 1, generated_on,
and generated_by naming the instruction set and its draft letter. The file is written with json.dump as
UTF-8 with no byte order mark. Run validate_package.py on the result.
"""
import argparse
import json
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kb_brief  # noqa: E402


def build(brief, fields, generated_on):
    for k in ("article", "sources", "authors"):
        if k not in fields:
            raise ValueError("FIELDS.json has no %r." % k)
    draft = brief.get("instruction_draft")
    by = "Sage_AI KB Instruction Set Draft %s" % draft if draft else "Sage_AI KB Instruction Set"
    return {
        "schema_version": brief["article_template"]["schema_version"],
        "kb_key": brief["library"]["kb_key"],
        "generated_on": generated_on,
        "generated_by": by,
        "article": fields["article"],
        "sources": fields["sources"],
        "authors": fields["authors"],
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fields")
    ap.add_argument("brief")
    ap.add_argument("out")
    ap.add_argument("--generated-on", default=date.today().isoformat())
    a = ap.parse_args(argv)
    try:
        brief = kb_brief.read_brief(kb_brief.load(a.brief))
        with open(a.fields, "rb") as f:
            fields = json.loads(f.read().decode("utf-8"))
        pkg = build(brief, fields, a.generated_on)
    except (kb_brief.BriefError, OSError, ValueError) as e:
        print("PACKAGE PROBLEM: %s" % e)
        return 2
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(pkg, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("wrote %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
