# Content profile

The content profile is the Product Owner's own document for this skill. It is a child document of MPX X.3.6 Content Foundation in their Product History File, and it is registered in the Project Registry under X.3.6. A child document is named from its parent's product code and project number and then what it holds, with no category code. For a product coded XX, the profile reads as XX 0.3.6 Content Profile.

The profile is localized and the skill is global. Where the two disagree, the profile wins.

## Finding it

1. Read the Project Registry for the product and find the Content Profile row under X.3.6. Read the document from Drive.
2. If there is no profile, say so. Ask for the envelope values and the brand slots below in one message, and offer to create the profile from the skeleton at the end of this file. Create it only through the Docs plugin, and only with the Product Owner's approval of the text.
3. Read the profile at the start of every run. Ask the Product Owner only for a value it does not hold.

## Sections

### Envelope

The batch values. They are the same for every run.

- account_id. An integer.
- property. The content property name, exactly as it reads in ProductSage.
- step. The name of the property's first step, exactly as ProductSage shows it.
- project_number. A string such as 0.3.6, or none.
- generated_by name. The short name used in the generated_by line.
- file prefix. The prefix for the output file name. It defaults to the property name.
- template tag. Optional. A tag to carry in the Template label of every post's notes, where the property needs one. Leave it out for none.
- pilot approved on. The date the Product Owner approved the two pilot posts, YYYY-MM-DD. The skill writes it after the approval, or none.

The skill asks for the account ID, the property, and the step the first time, in one message, and saves them to the profile once the Product Owner confirms them. After that it reads them from the profile and does not ask again. It never writes a placeholder.

- Account ID. Open Settings, then the Account page. The account ID is shown there.
- Property. Open Content Properties and copy the name of the property exactly.
- Step. In Content Properties, click Steps for that property, and copy the name of the first step exactly.

### Brand slots

Taken from the Product Owner's Brand Development document. Each is a value.

- background color
- accent color
- text color
- muted text color
- watermark color
- watermark text
- heading font and its weight
- body font
- font import URL, or a system font stack. The URL goes in a link tag, never in @import.

### Style overrides

A change to a skill default, each with the reason. Examples: change the reading level. Allow a word from the tells list. Set a sentence limit, which the skill does not have by default.

### Voice anchors

Two or three posts the Product Owner approved, each in full, with the date. The pilot makes them, and the skill saves them here only after the Product Owner approves the text. They set the bar for voice, detail, and how a post stops. Replace one only when the Product Owner approves a better post.

### Names to keep out

People, customers, and companies that must never appear in a post. The skill asks once and saves the answer here. Each name goes to the validator with --forbid.

### Scope exclusions

What the Product Meta Localization assigns elsewhere or keeps out of this feed: a product, a topic, or a claim. The skill reads the Localization on every run and records here each exclusion it finds, as the Localization states it, with its source.

### Voice notes

Anything about the Product Owner's voice that the transcript does not carry. Words they always use. Words they never use. Topics to avoid.

## How the validator takes the profile

Pass the profile's choices to the script as options. A sentence limit, where the profile sets one, is --sentence-limit. An allowed word is --allow-tell. Each name to keep out is --forbid.

## Skeleton

Use this to create a profile. Replace every item in square brackets.

    Content Profile
    Product: [product name]. Parent: [X.3.6 Content Foundation]. Skill: Sage_AI Product Owner LinkedIn Content.

    Envelope
    account_id: [integer]
    property: [property name]
    step: [name of the first step]
    project_number: [X.Y.Z or none]
    generated_by name: [short name]
    file prefix: [prefix]
    template tag: [tag, or none]
    pilot approved on: [YYYY-MM-DD, or none]

    Brand slots
    background: [hex]
    accent: [hex]
    text: [hex]
    muted text: [hex]
    watermark color: [hex]
    watermark text: [company name]
    heading font: [font, weight]
    body font: [font]
    font import: [URL or system font stack]

    Style overrides
    [none, or a rule and its reason]

    Voice anchors
    [none yet, or two or three approved posts in full, each with its date]

    Names to keep out
    [none, or the names]

    Scope exclusions
    [none, or each exclusion with its source in the Product Meta Localization]

    Voice notes
    [none, or notes]
