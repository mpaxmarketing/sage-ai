---
name: sage-ai-kb-showcase-page-posts
description: Use when a Product Owner wants LinkedIn showcase page posts, one or a batch, each a standalone digest of one Knowledge Base article. Delivers one validated ProductSage import file with the image cards inside. Also sets up the showcase content property in ProductSage.
license: MIT
---

# Sage_AI KB Showcase Page Posts

Skill version 2, 2026-12-14.

This skill turns Knowledge Base articles into standalone LinkedIn showcase page posts, one post for each article. A post has six elements in a fixed order: Hook, Curated From, Commentary, Key Points, Credit, and Call to Action. A post is a digest. It states the key ideas directly, so the audience gets what matters and does not feel they must read the source. The post carries no link to the Knowledge Base and no @ tag. It builds the page's own subscribers. The skill serves Growth Factor X.3.6 Content Foundation.

A run takes the articles the Product Owner provides, one or many, up to the host limit of 60, and makes one post for each. It delivers one file: a ProductSage import file for Import Content. The image card of each post sits inside its item, in media_source_code. There are no separate card files.

The skill holds no value that belongs to one Product Owner. Account, property, step, Call to Action text, project number, and brand come from the Showcase section of the Product Owner's Content Profile.

## What is in this skill

- references/post-format.md holds the six elements and the Credit rules.
- references/style-guide.md holds the voice, the style rules, and the character library.
- references/writing-tells.md holds the machine writing tells to avoid.
- references/import-format.md holds the envelope, the item, the notes format, and how the file is written.
- references/image-card-spec.md holds the card rules and the steps to render a PNG.
- references/content-profile.md holds the Showcase section and how to find or create the profile.
- references/property-setup.md holds the steps template and the setup run in ProductSage.
- scripts/build_import.py writes the import file. scripts/validate_import.py checks it. scripts/selftest.py tests both. fixtures/prototype.json is the approved prototype post.

Read post-format.md, style-guide.md, writing-tells.md, and import-format.md before writing. Run each script as python3 -I scripts/NAME.py, and run the self test as python3 -I -B scripts/selftest.py.

## Steps

### 1. Read the Content Profile

Find the Content Profile and read its Showcase section, its brand slots, and its names to keep out. See references/content-profile.md. Ask only for a value the profile does not hold, in one message, and save it once the Product Owner confirms it. Never write a placeholder. Where there is no profile, build one from the values the Product Owner gives, so the next run needs no answers in chat. A value that Sage_AI chose and the Product Owner has not confirmed is marked unconfirmed in the profile and named in the reply.

If the profile names no property or no step, run the setup in references/property-setup.md first. The setup is done in the Product Owner's own Chrome. The Product Owner signs in. Never ask for, read, or type a password.

### 2. Check the skill version

The manifest.json in the Sage_AI clone lists this skill with a version. If the manifest version is higher than the version at the top of this file, say so before the run. Tell the Product Owner that a newer ZIP is in the repository and that they can reinstall it, then continue with the installed version unless they stop.

### 3. Take the articles

The article text must be supplied. A fetch of a web page often returns an outline and not the text, so a fetched page is not accepted as the source of the post. Take the text from the published Knowledge Base articles, pasted, attached, exported, or taken from the article package of the Knowledge Base Article skill. Read all of each.

Which articles to write: the articles the Product Owner provides. The run is one batch with one post for each of them, and one import file. Do not add articles the Product Owner did not provide. Check each against the titles already on the property: get the titles from the Content Pipeline in ProductSage, or ask the Product Owner for them, and save them as a text file with one title per line. Pass the file to the validator with --existing-titles. A duplicate title refuses the whole file. Say which articles are in the run and which were left out, and why.

### 4. Gather the Credit data

For each article the Credit needs four things: the source, the authors, the original title, and the date. Read them from the source page behind the article's citation URL, for the byline, the title, and the date only. The page is not the source of the post. Use an author field in the articles export where one exists. Do not match authors to articles by date.

- A page that shows no date: ask the Product Owner for the date. Where they give none, use the month and year the Knowledge Base article was last checked, and say so. The Credit always reads (updated MONTH YEAR).
- A title that cannot be read from the page: take it from the Knowledge Base article, and say so.
- An article with a second source, or a page that is a host and not the author (a newsletter with a guest post): the Credit names one source and one set of authors. Name the primary source and the author the Product Owner chooses. Ask once if the profile does not say.
- An article with no date from the Product Owner yet, or an author not confirmed, is not written. List it, say what it needs, and carry on with the rest.

Ask for every gap in one message, and do not wait on it where the run is unattended.

### 5. Set the scope

Ask once for names to keep out, take any the profile already holds, and save new ones. Pass every name to the validator with --forbid.

### 6. Write each post

Write the six elements as in references/post-format.md and references/style-guide.md. Use only what the article holds. Do not invent a number, a case, or a name. The voice is a standalone digest. State the ideas directly. Do not write "the author says" or "the article argues". Name the source in the Curated From line and the Credit only, and name the author in the Credit only. Write a title that is specific to this post, and different from every other title in the run. Write the image headline and the image subtext.

### 7. Build the file

Write a spec file as described at the top of scripts/build_import.py. It holds the profile values and a posts list, one entry for each post. For a single post, a post object also works. Run the script. It numbers the items a1, a2, and so on, sets item_count, and writes one import file and a text file with the Call to Action.

    python3 -I scripts/build_import.py SPEC.json OUTDIR

Do not type JSON by hand. Do not edit the file by hand to clear a failure.

### 8. Validate

    python3 -I scripts/validate_import.py FILE --cta-file CTA.txt --existing-titles TITLES.txt

Pass --forbid for each name to keep out, and --allow-tell for a word the profile allows. Read the report. Every FAIL line is a rule the file breaks. Fix the spec, rebuild, and validate again until there is no failure. Read each WARN and fix it unless the post is better with it. A banned word inside quotation marks, where it is the subject of the advice, warns and does not fail.

Then review by eye. No script checks that a post is true to its article. Read each post beside its article and check every claim and number. Review the structural tells in references/writing-tells.md. Check that no post has a link or an @, and that every Call to Action is the profile text.

### 9. Deliver

Deliver the import file with SendUserFile. Do not deliver the Call to Action text file or any card file. In the reply, say in a few lines how many posts the file holds, which articles were left out and what each needs, and which profile values are not yet confirmed. The Product Owner opens ProductSage, runs Import Content with the JSON file, renders each card to a PNG as in references/image-card-spec.md, then posts to the page.

If the validator or the build fails, say what failed and quote the message. Do not deliver a file that failed.
