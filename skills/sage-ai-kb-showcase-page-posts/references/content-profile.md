# Content profile

The Content Profile is the Product Owner's own document for content skills. It is a child document of X.3.6 Content Foundation in their Product History File and is registered in the Project Registry under X.3.6. The Product Owner LinkedIn Content skill reads its envelope, brand slots, style overrides, and names to keep out. This skill reads the same sections and adds a Showcase section. The profile is localized and the skill is global. Where the two disagree, the profile wins.

## Finding it

1. Read the Project Registry for the product and find the Content Profile row under X.3.6. Read the document from Drive.
2. If there is no profile, or no Showcase section, say so. Ask once for the values below, in one message. Create or extend the profile only through the Docs plugin, and only with the Product Owner's approval of the text.
3. Read the profile at the start of every run. Ask only for a value it does not hold, and save it once the Product Owner confirms.

## Showcase section

- page name. The name of the LinkedIn showcase page.
- ProductSage address. The web address where the Product Owner signs in to ProductSage.
- account_id. An integer. The Account page under Settings shows it.
- property. The showcase content property name, exactly as Content Properties shows it.
- step. The name of the first step, exactly as Steps shows it. The template calls it Draft.
- project_number. A string such as 0.3.6, or none.
- generated_by name and file prefix.
- Call to Action text. The exact text of the final block. It matches the Call to Action on the Knowledge Base. It is plain text with no link.
- Credit tags. A list of names the Product Owner has already confirmed, each as NAME, LinkedIn address. A name found here is marked confirmed in the notes. A name not found here is marked unconfirmed. Never guess a person.

## Other sections the skill reads

- Brand slots: background, accent, text, muted text, watermark color, watermark text, heading font, body font, font import.
- Style overrides, and names to keep out. Pass every name to the validator with --forbid.
- Voice notes. Words to use or avoid for the page.

## How the validator takes the profile

The Call to Action goes to the validator as a text file, with --cta-file. build_import.py writes that file from the profile. An allowed word is --allow-tell. Each name to keep out is --forbid. A sentence limit, where the profile sets one, is --sentence-limit.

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
    Call to Action text: [text, plain, no link]
    Credit tags: [none, or NAME, LinkedIn address, one per line]
