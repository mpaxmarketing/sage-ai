---
name: sage-ai-kb-showcase-page-posts
description: Use when a Product Owner wants LinkedIn showcase page posts from Knowledge Base articles, each a first person field note in their own voice. Drafts in the chat, then delivers one validated ProductSage import file with the image cards inside. Also sets up the showcase content property.
license: MIT
---

# Sage_AI KB Showcase Page Posts

Skill version 4, 2026-12-30.

This skill turns Knowledge Base articles into LinkedIn showcase page posts, one field note for each article, in the Product Owner's own first person voice. A post runs story, lesson, steps, an optional close, Credit, and Call to Action. It centers on the article and its commentary. The source behind the article is only the way in. The post carries no link and no @ tag. It builds the page's own subscribers. The skill serves Growth Factor X.3.6 Content Foundation.

A run takes the articles the Product Owner provides, one or many, up to the host limit of 60, and makes one post for each. It delivers one file: a ProductSage import file for Import Content. The image card of each post sits inside its item, in media_source_code. There are no separate card files.

The skill holds no value that belongs to one Product Owner. Account, property, step, Call to Action text, project number, and brand come from the Showcase section of the Product Owner's Content Profile.

## What is in this skill

- references/post-format.md holds the shape of a post and the Credit rule.
- references/style-guide.md holds the voice, the style rules, and the character library.
- references/writing-tells.md holds the machine writing tells to avoid.
- references/import-format.md holds the envelope, the item, the notes format, and how the file is written.
- references/image-card-spec.md holds the card rules and the steps to render a PNG.
- references/content-profile.md holds the Showcase section and how to find or create the profile.
- references/property-setup.md holds the steps template and the setup run in ProductSage.
- scripts/build_import.py writes the import file. scripts/validate_import.py checks it. scripts/selftest.py tests both. fixtures/prototype.json is the approved prototype post.

Read post-format.md, style-guide.md, writing-tells.md, and import-format.md before writing. Run each script as python3 -I scripts/NAME.py, and run the self test as python3 -I -B scripts/selftest.py.

## The voice and personality file

One Drive file, whose name ends in Voice_and_Personality.json, holds how the Product Owner sounds. It belongs to the Product Owner and never ships with a skill. It usually sits in the Product Meta folder.

- Read it before drafting. Where there is none, create it at the end of the run from what this run showed, after approval.
- At the end of a run, propose additions only where the run showed something new: a term, a phrasing, a tone, a point of view, or an edit the Product Owner made. Save only what they approve. Where nothing is new, say nothing about it.
- Each entry holds the note and where it was seen.
- Where the Drive connector cannot change the content of a file, rename the old file with a version suffix, such as _v2, and create the new one under the same name. Trash nothing.

## Steps

### 1. Read the Content Profile

Find the Content Profile and read its Showcase section, its brand slots, and its names to keep out. See references/content-profile.md. Ask only for a value the profile does not hold, in one message, and save it once the Product Owner confirms it. Never write a placeholder. Where there is no profile, build one from the values the Product Owner gives, so the next run needs no answers in chat. A value that Sage_AI chose and the Product Owner has not confirmed is marked unconfirmed in the profile and named in the reply.

If the profile names no property or no step, run the setup in references/property-setup.md first. The setup is done in the Product Owner's own Chrome. The Product Owner signs in. Never ask for, read, or type a password.

### 2. Check the skill version

The manifest.json in the Sage_AI clone lists this skill with a version. If the manifest version is higher than the version at the top of this file, say so before the run. Tell the Product Owner that a newer ZIP is in the repository and that they can reinstall it, then continue with the installed version unless they stop.

### 3. Take the articles

The article text must be supplied: pasted, attached, exported, or taken from the article package of the Knowledge Base Article skill. A fetched web page is not accepted as the source of the post. Read all of each.

Which articles to write: the articles the Product Owner provides. Do not add others. Check each title against the titles already on the property, saved one per line, and pass the file to the validator with --existing-titles.

### 4. Gather the Credit data

The Credit needs the library name, the article title, the month and year the article was updated, and the names of the source authors. Take them from the article package. A curator listed as a second author is not thanked, because the post is theirs.

### 5. Set the scope

Ask once for names to keep out, take any the profile already holds, and save new ones. Pass every name to the validator with --forbid.

### 6. Draft each post in the chat

The hook and the image may already be settled. The Knowledge Base Article skill saves a file ending _pitch.json beside each used candidate in Drive. Look for one for each article. Where there is one, open the post with its hook and use its image headline and subtext. Say that you did, and do not ask again. The Product Owner may still sharpen the hook. Where there is none, offer three hooks and name your favorite, then propose the image and settle it briefly.

Read the voice and personality file first (below). Write the draft as in references/post-format.md and references/style-guide.md and show it in the chat, before any file is built. Keep it short enough to hear. Ask what they would change, one question at a time, and work the draft until they are content. Their wording wins. Ask for no more once they approve.

### 7. Build the file

Write a spec file as described at the top of scripts/build_import.py. It holds the profile values and a posts list, one entry for each post. For a single post, a post object also works. Run the script. It numbers the items a1, a2, and so on, sets item_count, and writes one import file and a text file with the Call to Action.

    python3 -I scripts/build_import.py SPEC.json OUTDIR

Do not type JSON by hand. Do not edit the file by hand to clear a failure.

### 8. Validate

    python3 -I scripts/validate_import.py FILE --cta-file CTA.txt --existing-titles TITLES.txt

Pass --forbid for each name to keep out, and --allow-tell for a word the profile allows. Read the report. Every FAIL line is a rule the file breaks. Fix the spec, rebuild, and validate again until there is no failure. Read each WARN and fix it unless the post is better with it. A banned word inside quotation marks, where it is the subject of the advice, warns and does not fail.

Then review by eye. No script checks that a post is true to its article. Read each post beside its article and the approved draft and check every claim and number. Review the structural tells in references/writing-tells.md. Check that no post has a link or an @, and that every Call to Action is the profile text.

### 9. Deliver

Deliver the import file with SendUserFile. Do not deliver the Call to Action text file or any card file. In the reply, say in a few lines how many posts the file holds, which articles were left out and what each needs, and which profile values are not yet confirmed. The Product Owner opens ProductSage, runs Import Content with the JSON file, renders each card to a PNG as in references/image-card-spec.md, then posts to the page.

If the validator or the build fails, say what failed and quote the message. Do not deliver a file that failed.
