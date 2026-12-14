# Import format

The posts of a run land as one JSON file that ProductSage imports. This file carries the whole format, schema version 1.0. M-PaX keeps it in step with the ProductSage specification in each new release of the skill. Where ProductSage refuses a file that this file allows, report the refusal, so the next release corrects this file.

## What ProductSage does

- One file imports into one account, one content property, and one step.
- The importer is create only. It never updates or deletes. A title that already exists on the property refuses the whole file, so the run checks the titles on the property first (--existing-titles in the validator). A change to a post that has landed is made on the item in ProductSage.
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
| item_count | The number of items, 1 to 60. |
| generated_on | today, YYYY-MM-DD |
| generated_by | a short line naming the session. No dash of any kind. |
| items | the array, one item for each post |

## The item

Use only these fields.

| Field | Rule |
| --- | --- |
| item_ref | "a1", "a2", and so on, in order. The build script numbers them. |
| title | Required. The subject of the post, 255 characters or less, unique on the property. Make it specific, such as the article's subject and the angle. |
| body | The post. See post-format.md. Up to 3,000 characters, Call to Action included. |
| notes | Working notes. See below. |
| media_source_code | The HTML image card. See image-card-spec.md. |
| media_source_url, media_url, posted_url | null. Never invent a URL. |
| schedule_date, posted_date | null unless the Product Owner gave a date. |

## Notes

One paragraph, in this order, with these exact labels:

Image headline: the headline. Image subtext: the subtext.

- The notes cannot be empty. The validator requires the image headline and the image subtext.
- There are no Credit tags. The skill does not tag the source or the author. The validator fails a note that holds a Credit tags entry.
- There is no Hook 2, no Hook 3, and no share text. The validator fails a note that holds one.

## Writing the files

scripts/build_import.py writes the files. It uses json.dump with ensure_ascii set to False, UTF-8 with no byte order mark. Do not type JSON by hand. It takes a list of posts, numbers item_ref, and sets item_count. It writes two files: the import file, and a small text file holding the Call to Action for the validator. Only the import file is delivered. The image card of each post stays inside its item, in media_source_code, and no separate card file is delivered. The import file is named PREFIX_Import_YYYYMMDD.json, with an optional suffix such as _Standalone.

## Size

The host takes up to 60 items and 240,000 bytes. A batch is checked against both. Each card is about 1,500 bytes, so a batch of 60 stays well under the byte limit unless the posts are long. The host refuses any post that carries the token @import, so no field carries it. The card loads fonts with a link tag.
