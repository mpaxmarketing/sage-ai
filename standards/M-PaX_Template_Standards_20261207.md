# M-PaX Template Standards

Version: J
Owner: MPX 1.2.4 MF - Product Assets
Applies to: every template in the M-PaX Template Library

# Purpose

The M-PaX System defines thirty-seven Growth Factors. Each one has a template and an AI Meta. The template is what Sage_AI copies into the product's folder to start the work. The AI Meta is the instruction layer that tells Sage_AI how to run that Growth Factor with them.

The templates are the product. They are how the methodology reaches someone who has never met us.

This document is the standard every template is held to, and the process by which a template changes.

# Ownership and Contribution

MPX owns the Template Library. A template changes at MPX and nowhere else.

A document that supports a template's use but is not a template belongs to the product that runs it. MPXC maintains the Knowledge Base Client Onboarding checklist, which is a child of MPXC 8.2.2 Technical Specification. XXX X.3.6 Knowledge Base, the template a Product Owner pastes into a Doc, stays in the MPX library.

A product working a Growth Factor works on its own copy of the template and edits that Doc freely. The Doc is the product's document. It is not a template and it never becomes one.

A collaborator is a person or organization that contributes templates or assets to the library. Each library record names its collaborator. MPX is the collaborator on every template MPX contributed. MPXC is a collaborator and may hold templates specific to its own service. Another service provider may do the same.

MPX is the owner of record on every published asset. A submitter grants MPX ownership on the submission form, and the collaborator is credited by name on the record.

Alpha products contribute. This is deliberate and it is the only reliable source of template improvement. A template's weaknesses do not show on inspection. They show when someone runs a real product through it and hits the place where the instructions run out. A product that works the Growth Factor in the field knows something the library cannot know from the outside.

The contribution process is at the end of this document. It exists so field learning reaches the library without product-specific content riding along with it.

# Session Modes

A session on a document runs in one of three modes. The line between them is scope.

- Create. The document does not exist yet.
- Edit. Surgical changes to a document that exists. An Edit changes the version letter only when it moves a decision.
- Revise. A full replacement of one or more sections or tabs. It starts from a live read of the whole document and ends with a new version letter and a Changelog entry. A Revise also checks the M-PaX Template Version in the document's header against the template version on the library record, and folds any structural changes into the same revision. A document whose header reads 0 has no template to check. A Revise of a template reads its AI Meta, and a Revise of an AI Meta reads its template.

## Upgrading a template

An upgrade of a template is one pass that ties everything together. Read the Lexicon export before drafting, so the terms match. Bring the template text, its AI Meta, the Growth Factor database row, and the Lexicon wording into line. Update the row alongside the template, in the same step. Where the Growth Factor has a Growth Factor Details tab, the tab and the Overview in the body follow the row. A live document upgrades afterward, in its own step, and its content stays with its product. The X.1.3 AI Meta keeps a short upgrade line that points to this rule.

# Anatomy of a Template

A template is a pair of Markdown fields held in the Template Library, and a master Doc that carries the same template with its styles and tabs. One field holds the template. The other holds its AI Meta. Sage_AI makes a working document by copying the master Doc, as The Paste Workflow says. The Doc is the product's document, and the anatomy below describes it.

## Child tabs in the template

A template with child tabs is held in one field. Each tab after the first begins with a line that holds only [[tab: Tab Name]]. The first tab needs no marker, because the main tab is the default.

A reader of the field splits it on those lines. A copy of the master Doc already carries each tab by name, so the markers matter where the Markdown is used alone, as in ProductSage and in a Revise.

## Tabs, in order

- The body. The first tab, named for the Growth Factor alone. Product Requirements, not XXX X.1.4 DEV Product Requirements. The number and the category are in the header.
- The Growth Factor Details tab, where the Growth Factor has a row in the Growth Factors table. It comes first among the child tabs.
- Child tabs, where the Growth Factor has them. Named for what they hold.
- Pending Updates. A holding area, present on every working document. It is empty when created, so the template carries only its [[tab: Pending Updates]] line. The Paste Workflow says how it is used.

A working document carries no AI Meta tab. The AI Meta is held once, in the library, so a copy in a Doc cannot fall behind it.

Where a template or its AI Meta describes its tabs, it names them in the order the Product Owner sees them. It does not count them. A count goes stale the first time a tab is added or closed.

## The Growth Factor Details tab

The tab holds every field of the Growth Factor's database row, field for field. The fields are Overview, Summary, Why It Matters, What It Delivers, What It Includes, Management Questions, Common Gaps, Success Indicators, and The Transformation. The tab is an excerpt of the row and is not written separately. The row feeds the Growth Factor's page on the website. The Overview in the body carries the same text. Where the tab and the row differ, fix the source and let the other follow. A change to the Overview is made in the row, the tab and the body together. This applies to every template that carries the tab. The X.1.3 AI Meta keeps a short line that points to this rule.

## Body structure

Every template body runs in this order.

- Header
- The child list, where the document has children
- Overview, closing with the management questions the Growth Factor answers
- Goals, or Project Goals
- The Growth Factor's own content sections
- Versions and Approvals
- Changelog

Nothing sits above the header and nothing sits below the Changelog.

## Child documents

A child document is named with its parent's product code and project number, then the name of what it holds. It carries no category code, no hyphen, and no underscore. The category belongs to the parent. A Growth Factor Project's own document keeps its category code.

Examples. PS3 3.2.2 Access and Identity, and MPX 1.3.6 Knowledge Base as a child of MPX 1.3.6 PE Content Foundation.

Existing child names with a category code stay as they are. A rename breaks every reference to them, so each is renamed only when its document is next revised, and the registry is regenerated at that point.

## Parent and child

A child names its parent in the Parent header field, by the parent's project number and name. The Parent field is None only on a document that has no parent.

Directly after the header, a parent lists its children. One line each, with no bullets, no label, and no description. Each line is only the hyperlinked full document name.

The project_meta tab is the source for what each child holds and when to read it instead of the parent. The list in the parent names the children and nothing else.

# The Header Standard

Every template carries these fields, with these labels, in this order.

CONFIDENTIAL – INTERNAL USE ONLY

Document Title: the Growth Factor name, with no number and no category code
M-PaX Template Version: a bare number
Template Collaborator: the collaborator named on the library record. MPX for every template MPX contributed
Company: [company_shortcode], [company_name]
Product: [product_shortcode], [product_name]
Lifecycle Phase: the phase number and the phase name
Project #: the X.n.n number
Project Category: the code and its expansion
Status: Planned
Origination Date: [document_origination_date]
Version: A
Version Date: [document_version_date]
Parent: None

Four of these are fixed per template and are not variables. Project #, Project Category, Lifecycle Phase, and Template Collaborator. Project #, Project Category, and Lifecycle Phase are what the template is.

Three carry defaults the owner changes as the document lives. Status, Version, and Parent.

The rest are variables and get replaced when the template is filled.

## Rules

The template version is a bare number. No v prefix. It increments on any change to the template body, however small, because a template that changed without incrementing cannot be told from one that did not.

The AI Meta carries a last updated timestamp and no version. A change to the AI Meta alone does not increment the template version. A session reads the AI Meta from the library at the start, so a Doc in progress holds no copy of it to drift from the record.

A template version of 0 means no template exists for this Growth Factor. The document is a live Growth Factor document with no template behind it, and a Revise has nothing to check it against. A library record carries 1 or higher.

The template collaborator is found on the library record by Project # and Document Title.

It is M-PaX. Not M-Pax and not MPax. The capital X is the point.

The approvals block is Versions and Approvals. Revisions and Approvals is retired.

CONFIDENTIAL – INTERNAL USE ONLY appears once, at the top. Not again at the bottom.

Each header line is a plain label, a colon, and the value. No bold on the label and none on the value.

# Variable Convention

Variables are bracketed and lower case with underscores.

## The global set

Every template uses these and uses them identically.

- [company_name], the full company legal name
- [company_shortcode], the 2 to 4 character company abbreviation
- [product_name], the full product name
- [product_shortcode], the 2 to 4 character product abbreviation
- [product_number], the numeric product identifier
- [document_origination_date], the date the document was first created
- [document_version_date], the current version date

A template needing a variable outside this set names it in its own AI Meta and follows the same form. The library holds no separate list of them, so there is no second copy to fall behind.

## Guidance fields

A guidance field is bracketed prose that tells the person filling the template what belongs there. Write it as an instruction, not as a label.

Good. [One sentence naming what the first wave delivers and to whom.]

Poor. [Primary objective]

A guidance field says what the content has to do. A label only says what it is called, which the heading already said.

## Retired conventions

None of these appear in a current template.

- The // guidance convention, meaning comment lines prefixed with a double slash and deleted after reading. Guidance now lives in bracketed fields and in the AI Meta.
- ((Double parentheses)) as a placeholder. Brackets only.
- A Template Usage Instructions section in the body. That content belongs in the AI Meta, where Sage_AI reads it and the owner does not have to.

# The AI Meta

Every template carries one. It is the instruction layer that makes Sage_AI run the Growth Factor rather than merely fill the document.

AI Meta is AI writing for AI. It is not reviewed the way prose for a reader is reviewed. It is held as Markdown in a field of its own beside the template, so its structure survives as written. A change to it is delivered as one or two full replacement blocks, because it is read whole and a piece pasted into it has no place to land.

## Required sections

- An opening statement of what the AI Meta is and what the session produces
- Step Zero, Prerequisites. Every session starts by checking that the stub and the Product Meta file are in place and current, and fills a gap in conversation.
- Name the Mission and the Mode. The session states its mission and whether it is a Create, Edit, or Revise, and says so again if the mode changes.
- Working With the Owner. How the session runs with an owner who is not a product manager. The session is a conversation, as if the assistant were in the room. The assistant gathers information first and assists rather than leads, because the Product Owner knows things the assistant does not. It works out what has to be known to complete the document, takes what it can from what the Product Owner provides, and goes into interview mode for the rest. Where the product itself is not clear enough, it asks and captures the answers, and they are reverse engineered into the source documents at the Transition. State the context first. Ask only what the Product Owner alone can answer, and ask a question only when the session needs the information, never to guide the conversation or to end a turn. A Create runs in two stages. Stage one gathers through conversation and makes no edits. It asks what the Product Owner has and looks for it, and where something is not there it asks the Product Owner to say a little about it. Stage two drafts the whole document, the Product Owner reviews it as a whole, and the assistant applies the notes. An Edit or a Revise is drafted as suggestions, approved one by one, then executed. A small, obvious change, such as a typo, duplicated text, or a plain error, is made at once and reported for review after. A change that moves a decision, or that someone could reasonably disagree with, gets the one by one review.
- Template Context. What the Growth Factor is, where it sits, what it depends on, and what depends on it
- How This Growth Factor Runs. The session in stages, before any edit is made.
- Section Sequence. One entry per body section, in order
- Required Inputs
- Variable Replacement Guide, split into global variables and guidance fields
- Output Requirements, including the heading hierarchy and template fidelity
- Quality Checks. A list verified before the document is finalized, and not before each section.
- Delivery. How the session makes its edits to the copy through the Docs plugin, and what the Product Owner reviews and signs.
- When Things Go Wrong
- Completion Workflow

Add sections where the Growth Factor needs them.

MPX checks a record for these sections when it is promoted into the library. The check matches the heading text from its start, so a heading may carry words after the required text.

## Rules

Open with the work, not with the document. The first stage of a session is finding out what the owner has and what the document needs, not generating Section 1.

Name the inputs by project number and say what happens when one is missing. Some Growth Factors can proceed without an input and say what is lost. Some cannot proceed at all and stop. Say which.

State the hard rules and say why they are hard. A rule with its reason attached survives being inconvenient. A rule without one gets discarded the first time it costs something.

The Completion Workflow ends by telling the owner what changed. A Growth Factor that closes with a checklist and no statement of what was bought reads as paperwork.

# House Style

These apply to every template, to every AI Meta, and to every document produced from one.

- Never use an em dash. En dashes are allowed.
- Never use a horizontal rule.
- Do not use bold or italic for emphasis in prose. Use a heading, a leading signal word, sentence placement, or a shorter sentence.
- Short sentences. Simple words. Compound sentences rarely.
- Use a numbered list only when the order carries meaning. Steps, rank, or a sequence with dependencies. Bullets everywhere else.
- Do not use superlatives or absolutes.
- Write rules a stranger can follow.

## Heading hierarchy

- Main section titles use H2
- Major subsections use H3
- Labels under subsections use H4
- A fifth level exists where a subsection genuinely needs one. Use it sparingly.
- A bold label followed by a description becomes an H4 heading with the description below it

The tab name is the only H1. Until a document is converted to this depth, a body pasted over it matches that document's own depth. This document keeps its own depth until the library pass converts it.

## Tabs and H1 headings

Google Docs exports each tab to markdown as two H1 headings. The first is the tab name. The second begins the tab content.

When reading a template, treat the first H1 as the tab name rather than as content.

Content under a tab begins at H2. The tab name is the only H1.

When writing output for a template, do not emit the tab name as an H1. Begin at the content.

# Working Discipline

These rules govern anyone writing a document. They are not style rules.

## A claim about a file

A claim about how a file behaves is quoted from a read of that file. Never from a document that describes the file, and never from a prior wrap-up or transition.

A deploy script guard was named in a mission wrap-up and carried into two documents and one build instruction before anyone read the script. The named function did not exist in that repository or anywhere in its history, and the behavior attributed to it was the opposite of what the script does. The wrap-up was written from a build session that had been running in the wrong working copy, so every file claim it reported described a different product's script.

## A measurement

A measurement gets a control before it gets believed. A check that returns a number where it should return nothing reads as a finding and is not one. A line ending check matched every line of a file, and the result was recorded as a defect that was never there. It cost a plan item that was never real.

## A precondition in an agent instruction

A precondition in an instruction for an agent is scoped to something a command can verify, or to a stated point in time. An agent that cannot establish a precondition refuses the work rather than assert it.

A live deploy was refused because the instruction said no credential file had been opened in the session. That was false for the session as a whole and true only since a standing rule was set the previous day. Restated as since the rule was set, the deploy ran.

# Data Ranges and Linked Tables

Some templates render a data range rather than holding typed content. A features list, a stakeholders list, a product description.

Where a template does this, three things are required.

The section carries a standard line above the table saying the table is rendered from the source and is edited there.

The AI Meta names the columns of the range, so the owner can build it before anything renders.

The AI Meta states the update obligation. A linked table does not refresh on its own. When the source changes, every document rendering it keeps showing old values with nothing in the document to say it is stale.

A template never contains table content as typed text where the table is meant to be a render. A static copy looks identical and never updates, which is the failure this rule prevents.

## A headed entry list

A third pattern is neither a rendered range nor a typed table. A headed entry list is correct when each item carries fields that include a description too long for a table column at a useful width, and the list does not need to be rendered from a Sheet.

Each entry is a heading with its fields as sub-headings below it. It is typed content, maintained by hand, and it is not refreshed from any source. A document that carries one says so, so that it is not mistaken for a rendered range.

# Task State in a Tactical Plan

Two templates carry a tactical plan. The Product Marketing Plan and the Development Plan.

Task state is text, never formatting. A checkbox and a strikethrough are both formatting and neither survives a document read.

Tasks group by Wave, then Sprint, then a state heading. Both plans use the same three levels.

- A Wave is the broad container for a block of related work, and the unit of sequencing. The Wave heading is H2.
- A Sprint is a named piece of work inside a Wave, holding a list of tasks. The Sprint heading is H3. It carries its token in parentheses, a camel case word, as in Templates and AI Meta (TmplPass). The token names the Sprint in mission names, chat names, and file names. A Sprint that appears in both plans carries the same name and token in each. A short description under the heading says what the Sprint's work does with the assets.
- The state heading under a Sprint is one of Open, Retired, or Done, always in that order, each an italic H4. Sprint Notes follows as an italic H4. Open is first because it is what a reader needs most. Done is last because it grows and is needed least. The task carries no state word, because the heading above it says the state.
- A task is an H5 heading with a short description under it, then bullets where the task owes a list. A task name leaves out the Sprint name. A task keeps its shape when it moves from Open to Done, and every Done task in an open Sprint stays.

Each plan's AI Meta says what a Wave and a Sprint mean for that plan.

The three states, in the order they appear.

- Open. Not started, or in progress.
- Retired. Cancelled, or made unnecessary by something else, and kept under the rule in Retiring Versus Deleting. The task stays, so the decision stays visible. The reason goes in its description.
- Done. Complete.

An item waiting on a decision owned by another product's document stays Open and names the decision it waits on. A separate item is raised on the owning product. It is never moved out of the plan.

Where another project takes over a task or a Sprint, the work leaves the plan and a pointer stays behind. One line goes in the Sprint description when the whole Sprint moved, or in a Sprint Note when a task moved. The line names the owning project by project number, Growth Factor code and plan title, and says Not Retired. Waiting on a decision is not handing over, so the rule above still holds.

## Sprint notes

A Sprint carries short prose notes under its tasks. Use them for what execution taught that a task cannot hold. Why a task retired. What a count turned out to be. What a decision settled. What a measurement got wrong.

Do not delete a note to tidy a plan. This is where a plan earns its keep on the second read.

Before a Sprint moves to the Archive, read its Sprint Notes against the plan. A note that names a task as Open, where the task has since closed or been deleted, stays word for word as dated history. Add one line beneath it that says how the task closed and when, and list the line in the Changelog. A note is never reworded or deleted.

## Open Waves only, and the archive

The Tactical Plan tab holds open Waves and Sprints only. A Wave or Sprint that is closed moves whole, with its Sprint Notes, to the Tactical Plan Archive tab at the Transition that closes it. Every plan carries the Tactical Plan Archive tab from the start, with its intro only, and the first closure fills it. An item worth doing that is not yet in a Wave waits on the On Deck tab.

A plan upgraded from an older template keeps its Tactical Log tab as frozen history. One line goes at the top of the tab: "This tab is history. New entries are JSON files in the Logs folder beside this plan." The tab takes no new entries. A plan that never had the tab does not get one.

# Retiring Versus Deleting

This rule applies to every plan and every document, not only a tactical plan.

Delete is the default. Most items that leave a document have no reason to stay in it. A duplicate, a premise that turned out to be false, and work made unnecessary that no one is likely to ask for again are all deleted.

Retire an item only when deleting it would create confusion, or when someone might want to add it back. The line stays, so the decision stays visible, and the reason goes on the same line. The reason is what stops the work being proposed again.

A declined strategy is deleted from the Strategies section. Where the owner wants the decision visible, the strategy and the owner's reason go on one line under Declined Strategies at the end of the Strategies section, and that list exists only when a strategy was declined. Retired is used for tasks only.

Before removing an item, check whether it was completed in another mission and never marked. Mark Done what the evidence shows was completed. For code, version history settles the question in one command. For a document or a live page there is no equivalent history, so the check is a live read.

# The Execution Side Split

For every product, the Development Plan holds the plan. The Product Development document holds what execution produced. That is the Development Log, a copy of CLAUDE.md marked with the commit it was taken from, and the tools, processes, and policies that bear directly on developing the product. It is a reference as well as a log.

Redundancy between the two is deliberate. The log is the refresh cadence for the copy.

# Protected Regions

Three regions are never replaced when a document reaches a new version. The header, the Versions and Approvals section, and the Changelog.

They are edited in place, surgically. Signatures and edit history have to survive.

An artifact presented for a new version excludes all three. This removes the risk of pasting over a live signature.

Body sections below the Changelog are normal editable content.

# The Paste Workflow

Paste every deliverable with Paste from Markdown, from the right-click menu. It pastes clean and takes the destination document's styles.

Corrections go into the Pending Updates tab, which should be empty. Paste them there, use Find to locate each passage, apply each one in the target tab, and clear Pending Updates when done.

A full replacement of a tab or section is pasted straight over the content it replaces.

Content is copied into a session with Copy as Markdown, so headings and lists arrive intact.

A new document is started by copying the template. Sage_AI reads template_doc_id from the template's row in the Project Registry and copies that Doc into the product's folder with the Drive copy tool. It then makes the edits to the copy through the Docs plugin. The copy carries the template's tabs, heading styles, lists, body font, and layout, which pasted Markdown does not. A copy made for another Product Owner needs sharing set on the copy, because file-level sharing does not carry over. Where the copy cannot be made, the template Markdown is pasted into an empty Doc with Paste from Markdown. Add a tab with the name on each [[tab: Tab Name]] line and paste that block into it, leaving the marker line out.

# The Template Library

The Template Library is the canonical home of every template and every AI Meta. MPX holds it. A record holds the template as Markdown, the AI Meta as Markdown beside it, the template version, the time the AI Meta last changed, the collaborator, and a status of active or retired. MPX 1.2.2 Technical Specification owns the table and its columns. This document owns the rules for what a record holds.

A template changes in the library and nowhere else. The master Doc carries the same template, so a change reaches the library record and the master Doc in the same step, and both are read against What Does Not Belong in a Template before the version moves. A Doc, a Drive folder, and a copy in Project Knowledge are snapshots, and each competes with the record without saying it is stale. An AI Meta change is published in the same pass as a new dated file in the sage-ai repository, in the Growth Factor's clone folder, and the file is a copy of the library record. A pass that changes an AI Meta is not done until a fresh clone shows the file.

The Standards are published in the sage-ai repository as a dated Markdown file in the standards folder, for people who create or edit templates. MPX keeps ownership. The repository copy is published from this tab in the same pass as a change to the Standards.

ProductSage imports the library, and Sage_AI reads that imported copy. The copy is read-only there. A change is made at MPX and arrives on the next import.

A retired record stays in the library, so a Revise can tell a retired template from one that never existed. A retired template is not offered as a starting template.

A template that needs a variable outside the global set, or that renders a data range from a Sheet, says so in its AI Meta. The library keeps no register of either.

## Templates not yet at the current Standards

The Standards move before every template does. A template that does not yet meet them stays in use as the library holds it. A session works from that template and its AI Meta, and does not change the product's document to meet a standard the template lacks. Where a template falls short, the session raises a Pending Library Update that names the Standard and the template. The template is brought up to the Standards at its next Revise, and the library record and the master Doc change together.

# What Does Not Belong in a Template

- A product fact. A template describes the shape of the work, not the answer.
- A count or a status owned by another document. Write the pointer instead.
- A version letter belonging to another document. The header of a document is the only place its version is stated.
- An example so specific that a reader mistakes it for a requirement.
- A retired term. Check the terminology list before writing.
- A mention of a real project. A template takes input from real projects. A project name, shortcode, file name, or filled value from the project that supplied the input does not belong in it, whether that project is MPX or any other. Where the template needs the value, it carries a variable or a guidance field.

# The Contribution Process

A product working a Growth Factor in the field finds things the library cannot find. This is how those reach the template.

## Two ways in

A product working a Growth Factor raises its findings through the steps below. Anyone else, including a collaborator, proposes a new template, a template change, or an AI Meta change through the submission form on the MPX website. The form is the one front door.

## Review

MPX reviews every submission. The editorial role belongs to MPX. Nearly every submission is edited before it publishes.

On approval, MPX promotes the submission into the library and names the collaborator on the record.

Unreviewed text is not served to Sage_AI. The AI Meta is instructions that Sage_AI follows, so one piece of unreviewed text served as instructions would reach every user. A submission is held apart from the library until MPX has reviewed and promoted it.

## What triggers a contribution

- The template asked for something the Growth Factor does not actually need.
- The template did not ask for something that turned out to be required.
- The instructions ran out at a point where the owner had to invent an approach.
- The section order fought the order the work actually happens in.
- A rule in the AI Meta was wrong, or was right and unstated.

## The steps

1. Work the real document first. Get the product's own document correct before thinking about the template. A template change proposed mid-edit is usually the product's situation generalized too early.
2. Record the departure as it happens. Note what the template said and what the document had to do instead. One line is enough.
3. Close the mission. Template changes are proposed in the mission's transition, not in the middle.
4. Diff the finished document against the template. The difference between the two is the raw material. Real-world learning reaches a template through diff analysis, not through generalizing while editing.
5. Sort the diff into three piles. Product-specific content, which stays with the product. Structural change, which goes to the template body. Instructional change, which goes to the AI Meta.
6. Raise each proposed change as a numbered yes or no decision. MPX decides.
7. Apply the accepted changes to the library record at MPX. Increment the template version when the template body changed. An AI Meta change touches only its last updated timestamp. Record the change in the Development Log entry of the mission that made it.

## Where no template exists

Where a Growth Factor has no template, the product document is built first without regard to generality. MPX derives the template from it afterward as a separate pass, in the MPX project. What travels is the field set and the rules that prevented errors. What does not travel is the product's own content. The document carries template version 0 until the template exists, and the library then holds the template.

## What does not travel

Product-specific content is the most common thing a contribution tries to carry, and it is the thing that degrades a template fastest.

A goal or a principle that a product added for itself does not become a standard goal or principle. What travels is the instruction that a product may add one and should mark it as an addition.

A named tool, a named vendor, or a named stack does not travel. What travels is the guidance field that asks for one with its reasoning.

A worked example does not travel unless the template is worse without it.

## What always travels

A rule that prevented an error. If the field version of the document had to state something to keep the work correct, the template is missing it.

## Overview drafting

Do not write a section as a label with content under it. Before drafting an Overview, establish what the reader needs to know and why the Growth Factor exists. Then let the description follow. Going deeper on the description costs a turn and returns a section that says something.

# Changelog
## Version J, 12/07/2026
Changes from Version I:
- Every plan carries the Tactical Plan Archive tab from the start, with its intro only. The first closure fills it.
- Added the rule for a plan upgraded from an older template. Its Tactical Log tab stays as frozen history with one line at the top, and a plan that never had the tab does not get one.
- Added the rule for a declined strategy, which is deleted or listed under Declined Strategies, and the line that Retired is used for tasks only.
- Added the pointer rule for work another project takes over, and the rule that a Sprint Note naming an Open task gets one dated line beneath it before the Sprint moves to the Archive.
- Added the rule that the Standards are published in the sage-ai repository as a dated Markdown file in the standards folder.
## Version I, 11/30/2026
Changes from Version H:
- Task State in a Tactical Plan takes the task shape. A Wave is H2, a Sprint is H3 with a short description, and Open, Retired, and Done are italic H4 in that order. A task is an H5 with a short description and bullets, and it keeps its shape from Open to Done.
- The Tactical Plan tab holds open Waves only, with an Archive tab and an On Deck tab.
- Working With the Owner gains the assistant stance, which gathers information first, assists rather than leads, and interviews for what is missing.
- The Template Library section gains the rule that an AI Meta change is published as a new dated file in the sage-ai repository in the same pass.
## Version H, 11/25/2026
Changes from Version E:
- Brought the tab to the Project Knowledge copy. The state heading under a Sprint is Open, Retired, then Done, in that order. The Sprint heading carries a token in parentheses. The Tactical Plan tab holds open Waves and Sprints only, and closed ones move to the Tactical Plan Archive tab.
- Replaced Working With the Owner. The session follows the discussion rule, a Create runs in two stages, an Edit or a Revise is approved one by one, and a small obvious change is made at once and reported.
- Added the Growth Factor Details tab to Tabs, in order, and a subsection that says what the tab holds and that the row, the tab and the body follow one source.
- Added a rule under Tabs, in order, that a template names its tabs in the order the Product Owner sees them and does not count them.
- Added a rule to The Header Standard that each header line is a plain label, a colon and the value, with no bold.
- Added Upgrading a template to Session Modes, and Templates not yet at the current Standards to The Template Library.
## Version E, 11/18/2026
Changes from Version D:
Added the rule for a mention of a real project. A template takes input from real projects, so What Does Not Belong in a Template names a project name, shortcode, file name, or filled value from the project that supplied the input, whether MPX or any other. The Template Library says the master Doc and the library record are read against that list in the same step as a template change.
## Version D, 11/17/2026
Changes from Version C:
- Revised for Sage\_AI 3.0. A template is started by copying the master Doc and not by pasting. Purpose, Ownership and Contribution, Anatomy of a Template, and The Paste Workflow say so.
- Working With the Owner states the context first and asks only what the owner alone can answer.
- Quality Checks is verified before the document is finalized, and not before each section.
- Delivery for the Paste Workflow is renamed Delivery and says how the session makes its edits through the Docs plugin.
- Step Zero checks the stub and the Product Meta file. How This Growth Factor Runs and the opening rule say edit where they said section.
- The promotion check matches the heading text from its start.
## Version C, 10/14/2026
Changes from Version B:
- Made the Template Library the canonical home of every template and every AI Meta, and added The Template Library section.
- Held the AI Meta once, in the library, and removed it from the working document. A working document carries no AI Meta tab.
- Removed The Template Register, because the library record holds what it held.
- Replaced the Template Owner header field with Template Collaborator, and added the collaborator to the library record.
- Rewrote Ownership and Contribution around MPX as owner of the Template Library, with collaborators credited by name and alpha products contributing.
- Revised the Contribution Process to run through the submission form, MPX review, and promotion into the library, and to hold unreviewed text apart from the library.
- Added the check of the header template version against the library record to Revise.
## Version B, 10/11/2026
Changes from Version A:
- Set one grouping for both tactical plans: Wave, then Sprint, then a state heading. Removed the state word from the tactic line and the rule that kept the two plans' groupings apart.
- Added Retiring Versus Deleting, including items that wait on another product's decision, and Sprint Notes.
- Added The Execution Side Split, so the Development Plan holds the plan and Product Development holds what execution produced.
- Set content under a tab to open at H2, with the tab name as the only H1, and shifted the heading hierarchy down one level.
- Added Working Discipline: a claim about a file, a measurement, and a precondition in an agent instruction, each with the failure that produced it.
- Added The Paste Workflow and the role of the Pending Updates tab.
- Defined template version 0, added the Template Owner header field, and added the child list to the body structure.
- Added the child document naming rule, the parent and child rule, and the Drive filename rule for a template.
- Added Session Modes: Create, Edit, and Revise.
- Added four required sections to the AI Meta tab and removed the line against dropping a section.
- Added the headed entry list as a third pattern beside the rendered range and the typed table.
- Added The Template Register.
- Added the contribution process rule for a Growth Factor with no template, the Overview drafting rule, and the line that contributions are proposed in the transition rather than at wrap-up.
- Recorded that MPXC maintains the Knowledge Base Client Onboarding checklist.
- Removed the Open Items section. Both items it held are now recorded.
