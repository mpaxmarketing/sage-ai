# Import format

The post lands as one JSON file that ProductSage imports. This file carries the whole format, schema version 1.0. M-PaX keeps it in step with the ProductSage specification in each new release of the skill. Where ProductSage refuses a file that this file allows, report the refusal, so the next release corrects this file.

## What ProductSage does

- One file imports into one account, one content property, and one step.
- The importer is create only. It never updates or deletes. A title that already exists on the property refuses the whole file. A change to a post that has landed is made on the item in ProductSage.
- It validates the whole document before it writes anything. It renders Markdown to HTML with raw HTML disabled. LinkedIn renders no Markdown, so the body is plain text with blank lines between blocks.

## Envelope

Take the values from the Content Profile Showcase section and copy them exactly. Never write a placeholder.

| Field | Value |
| --- | --- |
| schema_version | "1.0" |
| account_id | integer, from the profile |
| property | the showcase content property name, exactly as Content Properties shows it |
| step | the name of the property's first step, exactly as Steps shows it. The template calls it Draft. |
| content_type | "Post" |
| project_number | string such as "0.3.6", or null |
| item_count | 1. A run makes one post. |
| generated_on | today, YYYY-MM-DD |
| generated_by | a short line naming the session. No dash of any kind. |
| items | the array, with one item |

## The item

Use only these fields.

| Field | Rule |
| --- | --- |
| item_ref | "a1" |
| title | Required. The subject of the post, 255 characters or less, unique on the property. Make it specific, such as the article's subject and the angle. |
| body | The post. See post-format.md. Up to 3,000 characters, Call to Action included. |
| notes | Working notes. See below. |
| media_source_code | The HTML image card. See image-card-spec.md. |
| media_source_url, media_url, posted_url | null. Never invent a URL. |
| schedule_date, posted_date | null unless the Product Owner gave a date. |

## Notes

One paragraph, in this order, with these exact labels:

Image headline: the headline. Image subtext: the subtext. Credit tags: NAME, ADDRESS, STATUS; NAME, ADDRESS, STATUS.

- NAME is the tag as it appears in the Credit, without the @ sign.
- ADDRESS is the LinkedIn address the Product Owner gave, or the word none.
- STATUS is confirmed or unconfirmed. A tag is confirmed only with an address.
- There is no Hook 2, no Hook 3, and no share text. The validator fails a note that holds one.

## Writing the files

scripts/build_import.py writes the files. It uses json.dump with ensure_ascii set to False, UTF-8 with no byte order mark. Do not type JSON by hand. It writes three files: the import file, the image HTML, and a small text file holding the Call to Action for the validator. The first two are delivered. The names are PREFIX_Import_YYYYMMDD.json and PREFIX_Card_YYYYMMDD.html.

## Size

The host takes up to 60 items and 240,000 bytes. One post is far below both. The host refuses any post that carries the token @import, so no field carries it. The card loads fonts with a link tag.
