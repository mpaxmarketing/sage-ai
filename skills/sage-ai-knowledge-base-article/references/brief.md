# The KB Library Brief

The KB Library Brief is the skill's profile. ProductSage builds it from the library record and from the Knowledge Base kit each time it is copied. The skill holds none of it.

## How the Product Owner gets it

1. In ProductSage, go to Content, then KB Libraries.
2. Click the name of the library.
3. Scroll to the bottom of the page and find the KB Library Brief.
4. Click Copy brief.
5. Paste it into the chat.

A fresh copy is needed for each article. The brief lists the hubs, the authors, the sources, and the articles as they stand now, so the skill can be as accurate as possible. A brief copied earlier does not list what an import created since. The import then refuses a package that gives a profile for a slug the library already holds.

If the menu labels do not match what the Product Owner sees, ask what they see and carry on from there. Do not guess.

## The seven parts

Each part starts on a marker line, PART 1. to PART 7., in order.

1. The library: the library name, the kb_key, and the publisher name.
2. The instruction set: how a session works and what it must never do.
3. The drafting parameters: the topic statement, the audience statement, the tone guidance, the excluded terms, and the body length range.
4. The hubs: every hub at every status, with its name, slug, head term, question, and status.
5. The registries: the authors and the sources the library holds. A record the library has retired is marked Retired.
6. The templates: the article template and the card template, each under its own heading.
7. The standing instructions: library specific rules, with the card values.

## A whole brief

The brief is whole when scripts/kb_brief.py reads it without a BRIEF PROBLEM. A short summary, a brief cut off before part 7, and a brief read through a fetch tool all fail that. Ask for a fresh paste.

The brief is long, so the chat usually holds it as an attachment file. Use the file. If the brief is only in the message text, write it to a file exactly as given.

## Not set

A field that the library has not set reads Not set.

- Excluded terms reading Not set means the library has no excluded terms. Carry on.
- Any other field reading Not set is a gap. Ask the Product Owner for the value, and do not supply one.

## What the scripts read from it

- The key tables of the article template: every key, its limit, and whether it is required.
- The hubs, for the hub slug and the head terms.
- The registries, for which credits are references and which are retired.
- The body length range, and the excluded terms.
- The card template, and the card values and the font import line in the standing instructions.

A change to the kit reaches the scripts with the next brief.
