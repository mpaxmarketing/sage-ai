---
name: sage-ai-product-owner-linkedin-content
description: Use when a Product Owner wants LinkedIn feed posts made from a conversation about their product. Turns a transcript, a captured live interview, or a Sage_AI interview into fifteen posts, each with three hooks, image text, share text, and an HTML image card, delivered as one validated ProductSage import file.
license: MIT
---

# Sage_AI Product Owner LinkedIn Content

Skill version 3, 2026-12-08.

This skill turns a conversation about the product into a batch of fifteen LinkedIn posts for the Product Owner's own feed. Each post has three hooks, image text, share text, and an image card. The batch lands as one import file that ProductSage accepts the first time. The skill serves Growth Factor X.3.6 Content Foundation, for the content property that publishes text posts with an image to the Product Owner's feed.

The skill has no templates. A post is a true story from the conversation, told in the Product Owner's voice and lightly edited, the way they would write it after a good call. Two posts are written and approved first. The rest of the batch follows them.

The skill holds no value that belongs to one Product Owner. Account, property, brand, and style overrides come from the Product Owner's content profile. The voice comes from the transcript and from the posts the Product Owner has approved.

Everything the skill needs is in its references folder. The import format is in references/import-format.md, and that file is the version of record for the Product Owner.

## What is in this skill

- references/style-guide.md holds the style rules and the character library.
- references/writing-tells.md holds the machine writing tells to avoid.
- references/import-format.md holds the envelope, the item fields, the notes format, and how to write the file.
- references/image-card-spec.md holds the card rules, a skeleton, and the steps to render a PNG.
- references/interview-protocol.md holds the interview questions.
- references/content-profile.md holds what the profile contains and how to find it.
- scripts/validate_import.py checks the finished file. scripts/selftest.py tests the validator.

Read style-guide.md, writing-tells.md, import-format.md, and image-card-spec.md before writing. Read the others when a step calls for them.

## Steps

### 1. Read the content profile

Find the Product Owner's content profile and read it. See references/content-profile.md for where it lives, what it holds, and what to do when there is none. Ask only for a value the profile does not hold. Where the profile and this skill disagree, the profile wins.

Three envelope values must be real before the file is built: the account ID, the property name, and the step. Where the profile does not hold one, ask for it up front, with the prompts in references/content-profile.md, and save it to the profile once the Product Owner confirms it. Never write a placeholder such as 0 or an invented property name.

The profile may also hold voice anchors, names to keep out, and scope exclusions. Read them. A first run has no voice anchors, because the pilot in step 7 makes them.

### 2. Check the skill version

The manifest.json in the Sage_AI clone lists this skill with a version. If the manifest version is higher than the version at the top of this file, say so before the run. Tell the Product Owner that a newer ZIP is in the repository and that they can reinstall it under Customize, then Skills. Then continue with the installed version unless they stop.

### 3. Take the transcript

There are three ways in, and all three end as a transcript.

- A transcript pasted or uploaded. Use it.
- A live interview captured in Listening Mode. When the Product Owner says it is over, treat the notes as the transcript.
- No transcript. Offer to interview the Product Owner in Interview Mode, with the questions in references/interview-protocol.md.

Read the whole transcript before anything else. Learn the Product Owner's words, jargon, phrasing, humor, and habits. When a person other than the Product Owner speaks, count what they say as the Product Owner's own thinking, because both took the notes. A question or prompt is a scaffold for a moment. Added nuance, ideas, and framing are the Product Owner's input. Where the Product Owner pushed back on a point, it is not theirs. That person has no voice or presence in a post, and their name never appears in one.

### 4. Set the scope

Read the Product Meta Localization, where the Product Meta holds one, for exclusions. An exclusion is a product, a topic, or a claim that belongs elsewhere or that the Product Owner does not want public. Where the transcript holds content on an excluded subject, leave it out of the batch and say so in the pilot doc.

Ask once for names to keep out. These are people, customers, and companies that must never appear in a post. Take any the profile already holds, and save new ones to the profile once the Product Owner confirms them. Pass every name to the validator with --forbid.

### 5. Read the voice

Read the voice anchors in the profile. They are posts the Product Owner approved, and they set the bar. Where the Product Owner gives published posts, such as a post history export, read those too.

Read published posts critically. They show how the Product Owner sounds in public. They may also carry habits to drop, such as stock openers, bullet scaffolding, and old claims. Take the voice from them and do not copy their structure.

### 6. Find the moments

Read the whole transcript and list every moment in it. For each moment give:

- Its timestamps, or its place in the transcript where there are none.
- A one line gist.
- The most surprising true detail in it, as the speaker said it.
- The speaker's own phrases.

Merge moments that share a passage, so one story is never told twice. Rank the rest on how well each would stand alone as a story, how surprising its detail is, and how little it overlaps the others. Take the best fifteen. A post is never built from a moment that step 4 excluded.

If the transcript supports fewer than fifteen good moments, say how many it supports and ask whether to deliver fewer. Never pad the batch.

### 7. Run the pilot

Take two moments from the top of the ranking, ideally of different shapes. Write each post as in step 8. Put each post beside its source passage in a live doc, and show the ranked moments from step 6 in the same doc.

Review the two posts with the Product Owner and apply their notes. When they approve both, save the two posts in full to the profile as voice anchors, and record the approval date in the profile Envelope. Do this only through the Docs plugin, after the Product Owner approves the text. Do not write the rest of the batch before the approval.

The two approved posts are posts one and two of the batch. After the approval, write the other thirteen without stopping to ask which moments to use.

### 8. Write each post

Follow references/style-guide.md. A post comes together this way.

1. Brainstorm, do not extract. Picture the Product Owner after a good call, sitting down to write two or three posts in their own voice and tidying them. A post may reorder and trim what happened, as anyone does when telling a story. It never adds a result, a number, a list, or a named person the source does not hold. Do not build posts from quotable lines alone. The talk around a line counts, and so does the other speaker's side of the conversation.
2. For a thin passage, write the source first. Collect everything the transcript holds on it: what the speaker said against what was added, the surrounding talk, the overlap with other posts, and the open questions. A thin passage often holds several stories.
3. In the pilot, pitch one angle before the post. A pitch is short: the angle, the hook, the arc, the turn, and the one thing left to settle. The Product Owner refines it. After the pilot, write the post without a pitch.
4. Write the whole post and keep the real details that make it vivid. A sparse draft that drops the good material is worse than a fuller one. Length follows the story.
5. Stop when the story is told. End on what the person does, not on a lesson.
6. Use the speaker's own hedges. They are often the truest lines in the post.
7. Check product facts against the product, then let the Product Owner correct them. The Product Owner's word wins over a product page.
8. Keep release material out of the story. Say why a thing changed, and leave showing it to the release.
9. Leave out lists of things for the Product Owner to check. They review every post anyway.

Each post has:

- A title that is specific to this post, as in import-format.md.
- Hook 1 as the opening of the body, and hooks 2 and 3 as alternates for the notes.
- The body, as plain text, in the Product Owner's voice.
- Image text, as a headline with subtext or with points.
- Share text of one or two sentences.

Mix short and long posts. Tell the full story where the story is good.

### 9. Build each image card

Build one HTML card per post, as in references/image-card-spec.md. Use the brand slots from the profile. Give each card its own layout concept. If a brand slot is missing, ask before building.

### 10. Assemble the file

Write the posts into one import file as in references/import-format.md. Build the data in a script and write it with json.dump, never by hand. Name the file from the profile's file prefix and today's date. Keep the file within 60 items and 240,000 bytes.

### 11. Validate

Run the validator on the file.

    python3 scripts/validate_import.py FILE

Pass the profile's choices as options. They are --allow-tell and --forbid, and --sentence-limit where the profile sets a limit. Pass each name to keep out with --forbid.

Read the report. Every FAIL line is a rule the file breaks. Fix the posts in the source, rebuild the file, and run the validator again. Repeat until it reports no failure. A WARN line is read and judged, and it does not block delivery. Warnings cover a body that is long or short, a first line that is long or ends in a question, a sentence of 40 words or more, and two posts that share a run of words or open or close alike. Fix a warning unless the post is better with it. Do not edit the JSON by hand to clear a failure. Do not skip the validator.

Then review by eye. No script checks that a post is true to its source or that it sounds like the Product Owner.

- Read each post beside its source passage. Check every claim, number, and sequence of events against it.
- Review the structural tells listed in references/writing-tells.md.

Fix what you find, rebuild, and validate again.

### 12. Deliver

Deliver the import file as a downloadable file. In the reply, give the Product Owner:

- The file name and the number of posts.
- The validator result, in one line.
- Any WARN that is still open, and any moment that was cut, excluded, or reshaped.
- The next steps that are theirs. Import the file with Import Content in ProductSage. A batch that has been imported is never sent again to correct it, and a re-run needs new titles. Render the cards they want to use as PNGs, as in references/image-card-spec.md.

Do not paste the file or the posts into the reply. The Product Owner judges the voice, so offer to revise any post. When they ask for a change, change the source, rebuild, and validate again.

## Rules that hold in every step

- No dash of any kind: no em dash and no en dash, in any field.
- No engagement question and no call to action.
- No emoji and no emoticon. Symbols come only from the character library.
- No HTML, asterisk, or heading in a body.
- No invented result, number, list, or named person or customer. No value belonging to another Product Owner. No invented URL.
- Never name anyone the Product Owner asked to keep out.
- Never edit a Google Doc or Sheet except through the Docs and Sheets plugins, and only after the Product Owner approves the change.
