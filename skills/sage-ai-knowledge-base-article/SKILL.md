---
name: sage-ai-knowledge-base-article
description: Use when a Product Owner wants one Knowledge Base article written for a ProductSage library from a topic, a keyword, or a link to a source work. Reads the pasted KB Library Brief and delivers two files, a validated article package for Create Article and the HTML card.
license: MIT
---

# Sage_AI Knowledge Base Article

Skill version 1, 2026-12-05.

This skill turns a topic, a keyword, or a link to a source work into one Knowledge Base article for a library on ProductSage. It delivers two files. One is the article package, a strict JSON document that ProductSage imports through Create Article. The other is the card, a standalone HTML file. The skill serves Growth Factor X.3.6 Content Foundation.

The skill holds no value that belongs to one library and no copy of the Knowledge Base kit. Everything about the library arrives in the KB Library Brief, which the Product Owner pastes at the start of every run. The brief carries the library, the instruction set, the drafting parameters, the hubs, the author and source registries, the article template, the card template, and the standing instructions. The skill reads the brief and follows it. Where the skill and the brief disagree, the brief wins.

## What is in this skill

- references/brief.md says how the Product Owner gets the brief, what a whole brief looks like, and how to read it.
- references/delivery.md says what the Product Owner does with the two files.
- scripts/kb_brief.py reads the brief. scripts/build_package.py writes the package.
- scripts/validate_package.py checks the package. scripts/build_card.py builds the card. scripts/check_card.py checks it.
- scripts/selftest.py tests the scripts against deliberately broken input. It uses scripts/fixtures.

Run each script as `python3 -I scripts/NAME.py`, with `--help` for its options.

## Steps

### 1. Tell the Product Owner how to get the brief

Begin every run with these instructions, in the Product Owner's own steps, before anything else.

1. In ProductSage, go to Content, then KB Libraries.
2. Click the name of the library.
3. Scroll to the bottom of that page and find the KB Library Brief.
4. Click Copy brief.
5. Paste the brief into this chat.

Say why a fresh copy is needed each time. The brief lists the hubs, the authors, the sources, and the articles as they stand now. A brief copied earlier does not list what an import created since, and the import refuses a package that gives a profile for a slug the library already holds. A fresh brief lets the skill be as accurate as it can.

If the Product Owner has already pasted a brief in this message, say that you have it, and say they will need a fresh one for the next article.

### 2. Check the brief

The whole brief must be pasted. The brief arrives as an attachment file when it is long. Use that file. If it is only in the message, write it out to a file exactly as given and do not retype it from memory. A brief read through a fetch tool can come back as a summary, so it is not accepted.

    python3 -I scripts/kb_brief.py BRIEF.txt

The reader needs the marker lines PART 1. to PART 7. once each, in order, with the brief reaching part 7. It needs the article template and the card template under their own headings. If it prints BRIEF PROBLEM, tell the Product Owner what it says and ask for a fresh paste. Do not work on.

Where a field reads Not set, stop and ask for the value, and never supply one. The one exception is Excluded terms. Most libraries have none, so Excluded terms reading Not set means there are no excluded terms, and you carry on without asking. The reader prints an ASK line for every other field that reads Not set.

### 3. Check the skill version

The manifest.json in the Sage_AI clone lists this skill with a version. If the manifest version is higher than the version at the top of this file, say so before the run. Tell the Product Owner that a newer ZIP is in the repository and that they can reinstall it under Customize, then Skills. Then continue with the installed version unless they stop.

### 4. Work the instruction set in the brief

Read part 2 of the brief whole.

    python3 -I scripts/kb_brief.py BRIEF.txt --part 2

It is the instruction set for this library's brief. Follow it for the source, the target keyword and the hub, the credit, and the research of any new author or source. Read the drafting parameters in part 3 and the standing instructions in part 7 as well, and write to them. The skill does not restate any of those rules. A rule in the standing instructions qualifies everything above it.

The Product Owner supplies a topic, a keyword, or a link. Read the source work in full before writing. Never write from an abstract, a snippet, or memory.

### 5. Build the package

Write the article and credit fields into one file, FIELDS.json, with three keys: article, sources, and authors. Use the keys the article template in the brief names. Do not write the envelope. Then build the package.

    python3 -I scripts/build_package.py FIELDS.json BRIEF.txt PACKAGE.json

The script adds the envelope from the brief and writes the file with json.dump. The package is never written by hand. A credit the library holds is a reference by slug and carries no profile. A credit it does not hold carries its profile beside its slug.

### 6. Validate

    python3 -I scripts/validate_package.py PACKAGE.json BRIEF.txt

Read the report. Every FAIL line is a rule the package breaks. Fix the source in FIELDS.json, rebuild, and run the validator again until it reports no failure. A WARN is read and judged and does not block delivery. If the brief lets a hub run longer than the length range, pass --allow-long, and say so in the reply. Do not edit the package by hand to clear a failure. Do not skip the validator.

The limits and the required keys come from the article template in the brief. The server stays the authority, so a package that passes can still be refused, and the refusal names the keys.

### 7. Build the card

    python3 -I scripts/build_card.py PACKAGE.json BRIEF.txt CARD.html --subtext "One line from the takeaway"

The subtext is one line drawn from the takeaway, about 80 characters at most. The script builds the card from the card template in the brief. It sets the seven custom properties and the font import line from the standing instructions where they name them. It escapes every text. The font import line is written exactly as the standing instructions give it, and it is never rewritten. Then check it.

    python3 -I scripts/check_card.py CARD.html PACKAGE.json BRIEF.txt

Fix any FAIL by rebuilding, never by editing the card by hand.

### 8. Deliver

Deliver the package first and then the card, each as its own file shown in the chat, so the Product Owner opens it there and copies it. Never tell the Product Owner to download a file or to open one from their computer. Each is complete on its own. In the reply give the Product Owner:

- The article title, its hub, the target keyword, and the word count.
- The validator result and the card check result, one line each.
- The credits, with which are references and which are new records, and where the bio or description of any new author or source came from.
- Any WARN still open.
- The next steps that are theirs, from references/delivery.md.

Do not paste the package or the card into the reply. Offer to revise the article. When they ask for a change, change FIELDS.json, rebuild, and validate again.

## Rules that hold in every step

- No output without a brief that carries all seven parts.
- No supplied value for a field that reads Not set, except that Excluded terms reading Not set means none.
- The package carries no media_source_code and no card. The card is its own file.
- No invented source, citation address, author detail, or external address.
- Never use an excluded term anywhere a reader sees it.
- One article per run.
- Never edit a Google Doc or Sheet except through the Docs and Sheets plugins, and only after the Product Owner approves the change.
