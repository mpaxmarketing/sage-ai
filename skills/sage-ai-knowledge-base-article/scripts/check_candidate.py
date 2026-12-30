#!/usr/bin/env python3
"""Checks one KB Article Candidate file.

  python3 -I check_candidate.py [--proposed] CANDIDATE.json

With --proposed, a candidate still waiting for review may leave approved_date blank.

Exit status 0 with no FAIL, 1 otherwise. The shape is in references/candidate.md.
"""
import json
import re
import sys

KEYS = ["candidate_version", "candidate_id", "type", "title", "source_url", "post_url", "author_name",
        "source_name", "published_date", "summary", "proposed_hub", "proposed_keyword", "proposed_angle", "why",
        "approved_date"]
NEEDED = ["candidate_id", "title", "source_url", "author_name", "approved_date"]
URL = re.compile(r"^https?://\S+$")


def check(raw, proposed=False):
    """Return a list of failure messages. Empty means the candidate can be used."""
    try:
        c = json.loads(raw.decode("utf-8-sig"))
    except (UnicodeDecodeError, ValueError) as e:
        return ["not strict UTF-8 JSON: %s" % e]
    if not isinstance(c, dict):
        return ["must be one JSON object"]
    out = ["unknown key %r" % k for k in c if k not in KEYS]
    if c.get("candidate_version") != 1:
        out.append("candidate_version must be 1")
    for k in KEYS[1:]:
        if k in c and not isinstance(c[k], str):
            out.append("%s must be text" % k)
    text = {k: v.strip() for k, v in c.items() if isinstance(v, str)}
    needed = [k for k in NEEDED if not (proposed and k == "approved_date")]
    out += ["missing %s" % k for k in needed if not text.get(k)]
    kind = text.get("type")
    if kind not in ("authority", "linkedin_post"):
        out.append("type must be authority or linkedin_post")
    for k in ("source_url", "post_url"):
        if text.get(k) and not URL.match(text[k]):
            out.append("%s is not an http or https address" % k)
    if kind == "linkedin_post" and not text.get("post_url"):
        out.append("a linkedin_post candidate needs post_url")
    if kind == "authority" and text.get("post_url"):
        out.append("an authority candidate leaves post_url empty")
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--proposed"]
    proposed = len(args) != len(sys.argv) - 1
    if len(args) != 1:
        print(__doc__)
        sys.exit(2)
    with open(args[0], "rb") as f:
        fails = check(f.read(), proposed)
    for m in fails:
        print("FAIL: %s" % m)
    print("%d failure(s)" % len(fails))
    sys.exit(1 if fails else 0)
