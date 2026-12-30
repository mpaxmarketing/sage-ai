# Content profile

The Content Profile is the Product Owner's own document for content skills. It is a child document of X.3.6 Content Foundation in their Product History File and is registered in the Project Registry under X.3.6. The Product Owner LinkedIn Content skill reads its envelope, brand slots, style overrides, and names to keep out. This skill reads the same sections and adds a Showcase section. The profile is localized and the skill is global. Where the two disagree, the profile wins.

## Finding it

1. Read the Project Registry for the product and find the Content Profile row under X.3.6. Read the document from Drive.
2. If there is no profile, or no Showcase section, say so. Ask once for the values below, in one message, and take what the Product Owner supplies in chat. Create or extend the profile so the next run needs no answers in chat, only through the Docs plugin, and only with the Product Owner's approval of the text. A value that Sage_AI chose and the Product Owner has not confirmed is marked unconfirmed in the profile.
3. Read the profile at the start of every run. Ask only for a value it does not hold, and save it once the Product Owner confirms.

## Showcase section

- page name. The name of the LinkedIn showcase page.
- ProductSage address. The web address where the Product Owner signs in to ProductSage.
- account_id. An integer. The Account page under Settings shows it.
- property. The showcase content property name, exactly as Content Properties shows it.
- step. The name of the first step, exactly as Steps shows it. The template calls it Draft.
- project_number. A string such as 0.3.6, or none. Mark it unconfirmed where Sage_AI chose it and the Product Owner has not confirmed it.
- generated_by name and file prefix.
- voice file. The name or link of the voice and personality file.
- Call to Action text. The exact text of the final block. It matches the Call to Action on the Knowledge Base. It is plain text with no link and no @.

## Other sections the skill reads

- Brand slots: background, accent, text, muted text, watermark color, watermark text, heading font, body font, font import. The font import loads the heaviest weight the heading uses, and the build script sets the heading weight from the link.
- Style overrides, and names to keep out. Pass every name to the validator with --forbid.
- Voice notes. Words to use or avoid for the page.

## How the validator takes the profile

The Call to Action goes to the validator as a text file, with --cta-file. build_import.py writes that file from the profile. An allowed word is --allow-tell. Each name to keep out is --forbid. The titles already on the property go in as a text file with --existing-titles. A sentence limit, where the profile sets one, is --sentence-limit.

## Skeleton

    Showcase
    page name: [name]
    ProductSage address: [address]
    account_id: [integer]
    property: [property name]
    step: [name of the first step]
    project_number: [X.Y.Z or none]
    generated_by name: [short name]
    file prefix: [prefix]
    voice file: [name or link]
    Call to Action text: [text, plain, no link]
