# Import format

The batch lands as one JSON file that ProductSage imports. This file carries the whole format, schema version 1.0, and is the version of record for the Product Owner. M-PaX keeps it in step with the ProductSage specification in each new release of the skill. Where ProductSage refuses a file that this file allows, report the refusal, so the next release corrects this file. The skill makes no version check at run time. ProductSage refuses an unrecognized schema version and refuses the whole file.

## What ProductSage does

- One batch imports into one account, one content property, and one step. There is no override per item.
- The importer is create only. It never updates or deletes. A title that already exists on the property refuses the whole file, whatever the step. So a batch that has been imported is never sent again to correct it. A change to a post that has landed is made on the item in ProductSage.
- It validates the whole document before it writes anything. Fifteen items either arrive or none do. A refused file is corrected and resubmitted.
- It imports a post whose notes carry no Template label. The label is optional.
- It renders the body Markdown to HTML with raw HTML disabled. A tag in the body is escaped and shows up as text.
- LinkedIn renders no Markdown. An asterisk pasted into a post shows as an asterisk. So the body is plain text with blank lines between paragraphs.

## Envelope

Fixed for the batch. Take the values from the content profile and copy them exactly. Ask the Product Owner only for a value the profile does not hold, with the prompts in content-profile.md. Never write a placeholder.

| Field | Value |
| --- | --- |
| schema_version | "1.0" |
| account_id | integer, from the profile. The Account page under Settings shows it. |
| property | the content property name, from the profile, exactly as Content Properties shows it |
| step | the name of the property's first step, from the profile, exactly as Steps shows it |
| content_type | "Post" |
| project_number | string such as "1.3.6", or null, from the profile |
| item_count | the number of items. It must match. |
| generated_on | today, YYYY-MM-DD |
| generated_by | a short line naming the session. No dash of any kind. |
| items | the array of items |

The account_id is a confirmation check. ProductSage refuses the file on a mismatch, because a batch loaded into the wrong account cannot be undone by a delete.

## Items

Use only these fields. Do not add or rename one.

| Field | Rule |
| --- | --- |
| item_ref | Required. A short key unique in the file: a1, a2, a3. |
| title | Required. The subject of the post. 255 characters or less. Unique in the file and on the property. |
| body | The post, as plain text. See below. |
| notes | Working notes. Not part of the content. See below. |
| media_source_code | The HTML image card. See image-card-spec.md. |
| media_source_url, media_url, posted_url | null. Never invent a URL. |
| schedule_date, posted_date | null unless the Product Owner gave a date. YYYY-MM-DD. |

## Title

The title is the subject of the post. It is not the opening line. It is what a person scanning a list of fifteen items reads to tell them apart. Write a short descriptive phrase that is specific to this post, so it cannot repeat a title already on the property. Prefer a title with the concrete subject in it over a generic topic line. Avoid the dashes and the symbols the style guide forbids.

## Body

- Hook 1 opens the body. The rest of the post tells the story in order.
- Blank line between paragraphs. A new line inside a paragraph is allowed for grouped lines.
- A body runs up to 3,000 characters, the LinkedIn limit. The validator fails a longer one.
- A list line starts with a character from the library, then a space.
- No HTML. No asterisk or underscore emphasis. No heading. No table, image, code fence, or link markup. Write a bare URL if one is needed.
- No em dash, no en dash, no emoji.

## Notes

The notes field holds what travels with the post and is not the post. Write it in this order, as one paragraph, with these exact labels:

Hook 2: the second hook. Hook 3: the third hook. Image headline: the headline. Image subtext: the subtext. Share text: the share text.

For a post that holds a real list, write Image points: point one; point two; point three. in place of Image subtext.

The Template label is optional. Where the profile names a template tag, start the notes with Template: the tag. followed by the rest. Where it does not, write no label. The validator checks every other label and reads no value in the Template label. Hook 2 and Hook 3 stay, because the Product Owner uses them as alternates.

## Writing the file

Write the file with a script that builds the data and calls json.dump with ensure_ascii set to False. Do not type JSON by hand. A newline inside a string is escaped as \n, a double quote is escaped as \", and a hand typed file gets this wrong. Encode the file as UTF-8 with no byte order mark. Name it property_Import_YYYYMMDD.json, using the property name from the profile.

## Size

The host takes a post of up to 60 items and 240,000 bytes of paste, in the field batch_text. Those limits come from the live post test of 12/1/2026. The skill keeps a file within both, and the validator fails a file over either. The host refuses any post that carries the token @import, whatever its size, so no field of the file carries it. Cards load fonts with a link tag, as image-card-spec.md says.

## Envelope example

    {
      "schema_version": "1.0",
      "account_id": 1,
      "property": "Example_Property",
      "step": "Draft",
      "content_type": "Post",
      "project_number": null,
      "item_count": 15,
      "generated_on": "2026-08-26",
      "generated_by": "Content session",
      "items": [ ]
    }
