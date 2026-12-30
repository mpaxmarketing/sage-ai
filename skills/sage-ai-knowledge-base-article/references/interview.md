# Reading, interview, and point of view

## Read the whole source

Open the source with Claude in Chrome and read all of it. Then take proof from the page itself, with the javascript tool:

    const t=(document.querySelector('article')||document.querySelector('main')||document.body).innerText.trim();
    ({characters:t.length, last:t.slice(-150)})

Check that the last words are the end of the work and not a footer or a paywall. Where the page text tool cuts the text off, read it in slices with t.slice(start, end) until the last character. Report the character count and quote the last words exactly. If the end cannot be reached, say so and stop.

Without Claude in Chrome, ask the Product Owner to paste or attach the whole text. Count it in the workspace and quote its last 150 characters in the same way. A fetch tool or a search result is not a read.

## Two kinds of piece

- Collaboration. A LinkedIn post sparks a thought and the Product Owner adds to it. The article is built from both, and the Product Owner is credited as second author.
- Digest. A study, a case study, or a full article from an authority is summarized. Only its authors are credited. The Product Owner may add curator's notes, which sit apart and are not authorship.

A LinkedIn post can start a collaboration. An authority source is a digest. Say which one this looks like after the discussion, and confirm it.

## Read the voice and personality file

Before the discussion, read the Drive file whose name ends in Voice_and_Personality.json, usually in the Product Meta folder. Write to it. SKILL.md says how it is kept.

## The opening

The pitch in references/pitch.md opens the discussion. The hub and the keyword are settled after it, not before.

## The discussion

The Product Owner may be listening rather than reading. This is a discussion and not a question list. Use no widgets, tables, or lists. Listen, follow one thread, and ask one question at a time. The best material often comes from the follow-up question. Bring in these where the talk does not: where they have seen this in their own work, what a Product Owner should do differently, and what the source misses.

The Product Owner can end the discussion at any point. Do not argue the answer into something else, but say so when it contradicts the source in a way a reader would notice.

Do not play the view back before drafting. When the angle, hub, hook, and image are settled, write. Say which kind of piece it is when you settle the hub.

## The LinkedIn comment

For a linkedin_post candidate, draft the comment after the discussion, and hand it over with the article files. Call out part of the post, add to it, then give the take. No summarizing opener and no compound sentences. Two to four sentences, under 600 characters, in the Product Owner's words. No link and no pitch. Give it in a code block to copy. The Product Owner posts it by hand. Never post it, and never use an automation tool. Ask what they changed before posting. Their edits are the best evidence of their voice. Keep post_url.

## The follow-up reply

Draft it when the showcase post is planned: thank the author, add one thing, say the notes are written up, and give [link to showcase post] as a placeholder. The Product Owner can keep it in the Notes of the showcase post and posts it by hand once that post is live.

## Writing

The article gives the context and the source, then the essence of the source, then the Product Owner's take. Give a person's full name first. Follow the voice and personality file for later mentions.

In a collaboration piece the whole article is in the first person, as the curator. In a digest the summary states the source's ideas, and the first person appears only in the curator's notes.

- Ideas from the source are named as the author's.
- Experience and opinion are only what the Product Owner said. Invent none, and do not stretch one remark into a pattern.
- Facts found by searching stay out.
- Leave out the name of a client or another person in a client story. Ask the Product Owner to check the details before import.
- Where the discussion gave little, write a shorter article. Do not fill it.

Where the brief or the override asks for another point of view than the kind of piece needs, say so, and follow the brief or the override.

## The curator line and the curator's notes

A collaboration piece. The first paragraph under the first H2 names the curator and links to their LinkedIn profile:

    Commentary by [Name](https://www.linkedin.com/in/...).

The authors list names the source authors first and the curator second. The curator is a reference by slug where the library holds them.

A digest. Where the Product Owner has notes, the last section of the body is headed "## Curator's notes". It opens with the same line and holds their notes in the first person, like the plaque below a painting. The authors list does not name the curator. Where they have no notes, leave the section out.
