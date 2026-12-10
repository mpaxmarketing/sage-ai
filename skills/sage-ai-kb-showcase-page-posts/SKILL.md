---
name: sage-ai-kb-showcase-page-posts
description: Use when a Product Owner wants one standalone LinkedIn showcase page post made from one Knowledge Base article. Delivers two files, a validated ProductSage import file and the HTML image card. Also sets up the showcase content property in ProductSage.
license: MIT
---

# Sage_AI KB Showcase Page Posts

Skill version 1, 2026-12-10.

This skill turns one Knowledge Base article into one standalone LinkedIn showcase page post. A post has six elements in a fixed order: Hook, Curated From, Commentary, Key Points, Credit, and Call to Action. The post carries no link to the Knowledge Base. It stands alone and builds the page's own subscribers. The skill serves Growth Factor X.3.6 Content Foundation.

Each run takes one article and delivers two separate files: a ProductSage import file for Import Content, and the image HTML. The Product Owner renders the HTML to a PNG and uploads it with the post.

The skill holds no value that belongs to one Product Owner. Account, property, step, Call to Action text, credit tags, and brand come from the Showcase section of the Product Owner's Content Profile.

## What is in this skill

- references/post-format.md holds the six elements and the Credit rules.
- references/style-guide.md holds the style rules and the character library.
- references/writing-tells.md holds the machine writing tells to avoid.
- references/import-format.md holds the envelope, the item, the notes format, and how the files are written.
- references/image-card-spec.md holds the card rules and the steps to render a PNG.
- references/content-profile.md holds the Showcase section and how to find the profile.
- references/property-setup.md holds the steps template and the setup run in ProductSage.
- scripts/build_import.py writes the files. scripts/validate_import.py checks the import file. scripts/selftest.py tests the validator. fixtures/prototype.json is the approved prototype post.

Read post-format.md, style-guide.md, writing-tells.md, and import-format.md before writing. Run each script as python3 -I scripts/NAME.py, and run the self test as python3 -I -B scripts/selftest.py.

## Steps

### 1. Read the Content Profile

Find the Content Profile and read its Showcase section, its brand slots, and its names to keep out. See references/content-profile.md. Ask only for a value the profile does not hold, in one message, and save it once the Product Owner confirms it. Never write a placeholder.

If the profile names no property or no step, run the setup in references/property-setup.md first. The setup is done in the Product Owner's own Chrome. The Product Owner signs in. Never ask for, read, or type a password.

### 2. Check the skill version

The manifest.json in the Sage_AI clone lists this skill with a version. If the manifest version is higher than the version at the top of this file, say so before the run. Tell the Product Owner that a newer ZIP is in the repository and that they can reinstall it, then continue with the installed version unless they stop.

### 3. Take the article

The article text must be supplied. A fetch of a web page often returns an outline and not the text, so a fetched page is not accepted as the source. Ask for the article pasted, attached, or taken from the article package of the Knowledge Base Article skill. Read all of it. Note the title, the authors, the publisher, the date the article gives, and where the figures are the source's own estimates.

### 4. Set the scope

One article makes one post. Where the Product Owner names more than one, take the first and say the rest wait for their own runs. Ask once for names to keep out, take any the profile already holds, and save new ones. Pass every name to the validator with --forbid.

### 5. Write the post

Write the six elements as in references/post-format.md and references/style-guide.md. Use only what the article holds. Do not invent a number, a case, or a name. Write a title that is specific to this post. Write the image headline and the image subtext.

### 6. Make the Credit and the tag list

Name the source and the authors in the Credit. For each, look in the profile's Credit tags. A name found there is confirmed, with its LinkedIn address. A name not found is unconfirmed, with the address none. Never guess a person and never search for a profile and call it confirmed. The Product Owner makes each tag in the LinkedIn editor by typing @ and picking the profile. Tell them so, and tell them to check on the first live post how LinkedIn handles a tag.

### 7. Build the files

Write a spec file as described at the top of scripts/build_import.py, with the profile values and the written post. Run the script. It writes the import file, the image HTML, and a text file with the Call to Action.

    python3 -I scripts/build_import.py SPEC.json OUTDIR

Do not type JSON by hand. Do not edit the files by hand to clear a failure.

### 8. Validate

    python3 -I scripts/validate_import.py FILE --cta-file CTA.txt

Pass --forbid for each name to keep out, and --allow-tell for a word the profile allows. Read the report. Every FAIL line is a rule the file breaks. Fix the spec, rebuild, and validate again until there is no failure. Read each WARN and fix it unless the post is better with it.

Then review by eye. No script checks that a post is true to its article. Read the post beside the article and check every claim and number. Review the structural tells in references/writing-tells.md. Check that the post has no link and that the Call to Action is the profile text.

### 9. Deliver

Deliver two files with SendUserFile: the import file and the image HTML. In the reply, say in a few lines what the post is, which tags are unconfirmed, and how the two files are used. The Product Owner opens ProductSage, runs Import Content with the JSON file, renders the HTML card to a PNG as in references/image-card-spec.md, then posts to the page and picks each tag in LinkedIn.

If the validator or the build fails, say what failed and quote the message. Do not deliver a file that failed.
