---
name: sage-ai-knowledge-base-article
description: Use when a Product Owner says let's write knowledge base articles, or wants an article for a ProductSage library from a candidate, a link, or a topic. Reviews and pitches each candidate, settles hub, hook and image, then delivers it.
license: MIT
---

# Sage_AI Knowledge Base Article

Skill version 2.4, 2026-12-31.

This skill runs a mission that writes Knowledge Base articles for a library on ProductSage, one candidate at a time. It turns each KB Article Candidate, or a link or topic, into one article. It reads the whole source, discusses it with the Product Owner, and writes the article in their voice. It writes two kinds of piece, a collaboration and a digest, described in references/interview.md. For each article it delivers two files. One is the article package, a strict JSON document that ProductSage imports through Create Article. The other is the card, a standalone HTML file. The skill serves Growth Factor X.3.6 Content Foundation.

The skill holds no value that belongs to one library and no copy of the Knowledge Base kit. Everything about the library arrives in the KB Library Brief, which the Product Owner pastes at the start of every run. The brief carries the library, the instruction set, the drafting parameters, the hubs, the author and source registries, the article template, the card template, and the standing instructions. The skill reads the brief and follows it. Where the skill and the brief disagree, the brief wins, with one exception. The article carries the curator's own answers from the interview, which widens an instruction set rule that limits the article to the curated work. Facts found by searching still stay out.

A library may also have a Library Brief Override, a document the Product Owner writes where ProductSage cannot yet hold a change. Look for one for this kb_key among the project documents, or take one pasted. Read it after the brief. Where the two disagree, the override wins. Say that you applied it.

## What is in this skill

- references/setup.md holds the first run checks.
- references/writing.md holds the writing rules for everything the skill drafts.
- references/candidate.md gives the shape of a candidate file and the folders it moves through.
- references/pitch.md says how to review a candidate, pitch it, settle the hub, the hook, and the image, and look after the hubs.
- references/interview.md says how to read the source, interview, and write as the curator.
- references/brief.md says how the Product Owner gets the brief, what a whole brief looks like, and how to read it.
- references/delivery.md says what the Product Owner does with the two files.
- scripts/kb_brief.py reads the brief. scripts/build_package.py writes the package.
- scripts/validate_package.py checks the package. scripts/build_card.py builds the card. scripts/check_card.py checks it. scripts/check_candidate.py checks a candidate file. scripts/check_writing.py flags writing that reads as machine writing.
- scripts/selftest.py tests the scripts against deliberately broken input. It uses scripts/fixtures.

Run each script as `python3 -I scripts/NAME.py`, with `--help` for its options.

## Steps

"Let's write knowledge base articles", or anything that means it, is enough to start. The Product Owner need not name a folder or a candidate.

### 1. Open the mission

The first words of the mission name the version: "This is version 2.4 of the Sage_AI Knowledge Base Article skill." Take the number from the top of this file.

Then compare it with the version listed for this skill in manifest.json in the Sage_AI clone, or in the system context where it names one. Where the listed version is higher, say so, and walk the Product Owner through the update before going on: download the newer ZIP from the repository, then reinstall it under Plugins, Skills, Add, Upload, and start a new chat. Go on with the installed version only if they ask. Where no listed version can be read, say that the version could not be compared. Where the installed version is higher, say nothing more.

Then, on a first run only, check the setup as references/setup.md says. It is not a first run where the Product Meta records that setup passed, or where the Used folder already holds candidates.

Say this overview once, before the first candidate.

"Here's how this goes. I check what's waiting, and we take one candidate at a time. I read the source, give you my editor's take and pitch the angle. We talk it through, settle the hub, hook and image, and I hand you the file and card. When the articles are done, we make the showcase posts in one batch. Anything we learn about the hubs gets saved for the Transition."

Then look in the candidates folder in Drive, described in references/candidate.md. Count the files waiting in Proposed, and any in Approved that are not yet written, and say how many. Where none wait, ask whether they have a source in mind or want one found.

In the same message, ask for the KB Library Brief, with these steps.

1. In ProductSage, go to Content, then KB Libraries.
2. Click the name of the library.
3. Scroll to the bottom of that page and find the KB Library Brief.
4. Click Copy brief.
5. Paste the brief into this chat.

A fresh copy is needed for each article. The brief lists the hubs, the authors, and the sources as they stand now. A brief copied earlier does not list what an import created since, and the import refuses a package that gives a profile for a slug the library already holds.

Where the Product Owner gives a link instead, fill in a candidate from it. Where they give only a topic or a keyword, follow the instruction set in the brief to find a source, and confirm it with them first. Where Drive is not connected, carry on with what they give in the chat.

### 2. Check the brief

The whole brief must be pasted. The brief arrives as an attachment file when it is long. Use that file. If it is only in the message, write it out to a file exactly as given and do not retype it from memory. A brief read through a fetch tool can come back as a summary, so it is not accepted.

    python3 -I scripts/kb_brief.py BRIEF.txt

The reader needs the marker lines PART 1. to PART 7. once each, in order, with the brief reaching part 7. It needs the article template and the card template under their own headings. If it prints BRIEF PROBLEM, tell the Product Owner what it says and ask for a fresh paste. Do not work on.

Where a field reads Not set, stop and ask for the value, and never supply one. The one exception is Excluded terms. Most libraries have none, so Excluded terms reading Not set means there are no excluded terms, and you carry on without asking. The reader prints an ASK line for every other field that reads Not set.

### 3. Work the instruction set in the brief

Read part 2 of the brief whole.

    python3 -I scripts/kb_brief.py BRIEF.txt --part 2

It is the instruction set for this library's brief. Follow it for the source, the target keyword and the hub, the credit, and the research of any new author or source. Read the drafting parameters in part 3 and the standing instructions in part 7 as well, and write to them. The skill does not restate any of those rules. A rule in the standing instructions qualifies everything above it.

Confirm the curator's name and LinkedIn profile address. Take them from the override or the project documents, and ask only where neither has them.

### 4. Read the whole source

Take the next candidate and check the file.

    python3 -I scripts/check_candidate.py --proposed CANDIDATE.json

Read references/interview.md. Open the source in a Chrome tab with Claude in Chrome, read all of it, and report the character count and the exact last words. Never write from an abstract, a snippet, or memory.

### 5. Review, then pitch

Read references/pitch.md and the voice and personality file. Review the candidate as an editor first: is it worth writing, is the hub right and why, and can the angle be better. Put the candidate JSON file in the chat for the Product Owner to open and read, and then pitch it. Do not read the file back to them.

### 6. Discuss, and settle

Discuss as references/interview.md says. Then settle, as references/pitch.md says, in this order: the angle; the kind of piece, the hub, and the keyword; the hook; the image. Where no hub fits, propose a new one, as references/pitch.md says. Ask about the hub for its notes where they are missing or in doubt.

Where the Product Owner passes on a candidate, move it to Rejected with the reason, as references/candidate.md says, and take the next one.

### 7. Write

Go straight to the draft, with no playback of their view first. Write a collaboration piece or a digest, as references/interview.md and the instruction set say, and to references/writing.md. Never write it before the discussion.

### 8. Build the package

Write the article and credit fields into one file, FIELDS.json, with three keys: article, sources, and authors. Use the keys the article template in the brief names. Do not write the envelope. Then build the package.

    python3 -I scripts/build_package.py FIELDS.json BRIEF.txt PACKAGE.json

The script adds the envelope from the brief and writes the file with json.dump. The package is never written by hand. A credit the library holds is a reference by slug and carries no profile. A credit it does not hold carries its profile beside its slug.

### 9. Validate

    python3 -I scripts/validate_package.py PACKAGE.json BRIEF.txt --curator-url https://www.linkedin.com/in/NAME --curator-slug SLUG --piece collaboration

Use --piece digest for a digest, and leave --curator-url out where a digest has no curator's notes.

Then check the writing.

    python3 -I scripts/check_writing.py PACKAGE.json

Fix each warning by rewriting in FIELDS.json and rebuilding, unless the words are the Product Owner's own or a quotation. Then read the article once for the tells that no script sees.

Read the report of the validator. Every FAIL line is a rule the package breaks. Fix the source in FIELDS.json, rebuild, and run the validator again until it reports no failure. A WARN is read and judged and does not block delivery. If the brief lets a hub run longer than the length range, pass --allow-long, and say so in the reply. Do not edit the package by hand to clear a failure. Do not skip the validator.

The limits and the required keys come from the article template in the brief. The server stays the authority, so a package that passes can still be refused, and the refusal names the keys.

### 10. Build the card

    python3 -I scripts/build_card.py PACKAGE.json BRIEF.txt CARD.html --subtext "One line from the takeaway"

The subtext is the image subtitle settled in the pitch, or one line drawn from the takeaway where none was settled, about 80 characters at most. The card template in the brief fixes the headline of the article card as the article title. The script builds the card from the card template in the brief. It sets the seven custom properties and the font import line from the standing instructions where they name them. It escapes every text. The font import line is written exactly as the standing instructions give it, and it is never rewritten. Then check it.

    python3 -I scripts/check_card.py CARD.html PACKAGE.json BRIEF.txt

Fix any FAIL by rebuilding, never by editing the card by hand.

### 11. Deliver

As soon as they pass, hand them over without asking to review the draft first. Deliver the package first and then the card, each as its own file shown in the chat, so the Product Owner opens it there and copies it. Never tell the Product Owner to download a file or to open one from their computer. Each is complete on its own. In the reply give the Product Owner:

- The article title, its hub, the target keyword, and the word count.
- The validator result and the card check result, one line each.
- The credits, with which are references and which are new records, and where the bio or description of any new author or source came from.
- Any WARN still open.
- The next steps that are theirs, from references/delivery.md.

Then keep the pitch, as references/pitch.md says, and move the candidate file into the Used subfolder. Where Drive refuses the move, ask the Product Owner to do it.

Do not paste the package or the card into the reply. Offer to revise the article. When they ask for a change, change FIELDS.json, rebuild, and validate again.

### 12. Next candidate, then close the batch

Move to the next candidate, and ask for a fresh brief with it. When none are left, offer the showcase posts for the written articles as one batch with the Sage_AI KB Showcase Page Posts skill. Then list the hubs the batch touched and the hub notes captured, for the Transition.

## The voice and personality file

One Drive file, whose name ends in Voice_and_Personality.json, holds how the Product Owner sounds. It belongs to the Product Owner and never ships with a skill.

- Read it before discussing and writing. Where there is none, create it at the end of the run from what the run showed, after approval.
- At the end of a run, propose additions only where the run showed something new: a term, a phrasing, a tone, a point of view, or an edit the Product Owner made. Save only what they approve. Where nothing is new, say nothing about it.
- Each entry holds the note and where it was seen.
- Where the Drive connector cannot change the content of a file, rename the old file with a version suffix, such as _v2, and create the new one under the same name. Trash nothing.

## Rules that hold in every step

- No output without a brief that carries all seven parts.
- No supplied value for a field that reads Not set, except that Excluded terms reading Not set means none.
- The package carries no media_source_code and no card. The card is its own file.
- No invented source, citation address, author detail, or external address.
- Never use an excluded term anywhere a reader sees it.
- One article at a time. A mission can write several, one after another.\n- The hub analysis is not rewritten in an article run. It belongs to the Transition.
- No article before the discussion. No experience or opinion the Product Owner did not give.
- Never post a comment or a reply, and never use an automation tool to do it.
- Never edit a Google Doc or Sheet except through the Docs and Sheets plugins, and only after the Product Owner approves the change.
