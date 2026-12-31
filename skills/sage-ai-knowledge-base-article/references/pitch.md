# Review, pitch, hub, hook, and image

These are directions, not fixed rules. The aim is a balance of efficiency, consistency, and quality, with quality weighted heavily. Keep each turn short.

## The editor's review

You know more of the context than the agent that proposed the candidate: the whole library, the hubs, and what has been written. After reading the source, judge it.

- Is it a good candidate, and why?
- Is the hub right? Judge by what each hub is for, using its question, its notes where held, and its head term. Say why, or propose a better one.
- Can the angle be sharper?

Flag anything a reader would care about, such as an old date or a missing author.

## The file

Read the candidate from Drive, write it to a local JSON file under the same name, and send it into the chat so the Product Owner can open it. It stays JSON. Do not paste it as a code block.

## The pitch

Pitch like a writer's room: smart, straight, with no filler. In a few short paragraphs say what the piece is about, who it is from, why it earns a place, where it fits, how it makes the hub better, and the angle you would take. End with one pointed question about the source.

The best case is that they agree. Even then, draw out some of their own words and tone about the source before writing.

## The hub and its notes

Settle the hub and the keyword after the angle. Where the Product Owner changes what the candidate proposed, keep both values.

The brief may carry each hub's notes. Where the notes are missing or the choice is in doubt, ask once per hub in a mission, after the hub is settled: what belongs here, what does not, and why this is the right hub. Where they already hold notes elsewhere, ask them to paste them. Distill the answer into short notes, not a transcript, and add it to the mission slate, or keep it for the closing list where there is no slate. The notes are worked up at the Transition. Do not polish them during the article.

## When no hub fits

Hubs grow through curation, much as tags do. A library owns its topic by gathering what the Product Owner and their team find worth keeping, and they will not know every hub at the start. Where a candidate is worth writing and no hub fits, say so and propose one: a name, a head term, and one line on why the library wants it. The Product Owner decides in the same discussion. They can take it, change it, place the article in an existing hub, or pass on the candidate.

Where they take it, walk them through creating it by hand, one step at a time. An import never creates a hub.

1. In ProductSage, open the library, under Content, then KB Libraries.
2. Add a hub with the name, the slug, and the head term agreed, and leave it at Draft. If the screen or the labels differ, ask what they see and carry on from there. Do not guess.
3. Copy a fresh KB Library Brief and paste it here, so that the new hub is listed.

Check the fresh brief with scripts/kb_brief.py, then build the package with the new hub's slug. Note the reason for the hub as its first hub note.

## The hook

With the angle and hub settled, offer three hooks and name your favorite, so that a plain yes is enough. The hook is the first two short lines LinkedIn shows before the reader opens the post. It is true and concrete, and it sets up the rest. Their wording wins.

## The image

Then propose the image and discuss it briefly: a title, a subtitle, and icons or a layout idea only where they help. The image delivers the hook and stops the scroll, matching it closely or as a variant. Keep it simple.

The image is for the showcase post. The article card takes its headline from the article title, as the card template requires, and takes the image subtitle as its subtext. Where the title can carry the hook honestly, and the instruction set allows, let it.

## Keep the pitch

When the article is delivered, save one small file into Used, beside the candidate, so that a later post run can read it. Name it as the candidate file, ending _pitch.json.

    {
      "candidate_id": "",
      "article_title": "",
      "hub": "",
      "hook": ["first line", "second line"],
      "image_headline": "",
      "image_subtext": "",
      "image_idea": "",
      "owner_view": "Their point, in a few sentences",
      "changed": "What they changed from the candidate, such as hub or keyword"
    }

Where Drive is not connected, put the hook and the image text in the reply.
