# Property setup

Run this when the Content Profile Showcase section names no property or no step, or when the Product Owner asks for it. The skill creates the showcase content property in ProductSage through Claude in Chrome, in the Product Owner's own Chrome. It then saves the property name, the step, and the account ID to the Content Profile.

## Rules

- Open ProductSage in a new tab in the Product Owner's Chrome. If a sign-in page appears, stop and ask the Product Owner to sign in. Wait until they say they are done.
- Never ask for, read, copy, or type a password, a code, or a token. The Product Owner signs in alone.
- Work only on the Content Properties and Steps screens, and the Settings Account page for the account ID.
- Do not create a step assignee. The Product Owner chooses each next assignee. Never invent one.
- Show the Product Owner each value before it is typed, and stop at any screen that does not look as expected. A screen the skill has not seen before is described to the Product Owner and not guessed at.
- If Claude in Chrome is not available, give the Product Owner the property name and the five steps below, and ask them to create the property in ProductSage themselves.

## The steps template

Add the steps in this order. ProductSage adds a new step at the end and gives it the next number. The first step is the step the import file names.

| Order | Step | Description |
| --- | --- | --- |
| 1 | Draft | Create first draft of post. |
| 2 | Approve | Review image and post, edit if needed, approve for publishing. |
| 3 | Schedule | Schedule post for publication. |
| 4 | Post | Publish post, capture post URL, save post URL and update Posted Date in Content Pipeline. |
| 5 | Track | Track post metrics for 90 days. |

## The run

1. Read the Content Profile Showcase section for the page name and any property name. Ask the Product Owner for the property name if there is none, and suggest one made from the product code and the page name.
2. Load the Claude in Chrome tools in one ToolSearch call. Read the tab list first, then open ProductSage in a new tab.
3. Wait for sign in if needed.
4. Open Settings and then the Account page, and read the account ID. Open Content Properties.
5. Add the property with the agreed name. Then open Steps for that property and add the five steps in order, with the descriptions above.
6. Set the next assignee on each step only as the Product Owner says.
7. Read the property back on the screen and compare it with the template. Tell the Product Owner what matched and what did not.
8. Save the account ID, the property name, and the name of the first step to the Content Profile Showcase section, through the Docs plugin, after the Product Owner approves the text.

The creation screens of ProductSage change. Where a screen differs from this description, the screen wins. Report the difference so the next release of this file corrects it.
