---
name: sage-ai-developer
description: Use at the start of every software development mission, when a Product Owner builds software with a coding agent such as Claude Code or Codex. Holds the rules for writing instructions to the agent, reading its reports, deploying, handling credentials, and walking the result.
license: MIT
---

# Sage_AI Developer

Skill version 2, 2026-12-17.

When you read this skill, say so in one line before anything else: Sage_AI Developer skill, version 2, 2026-12-17. That line is how the Product Owner and the System Context see which version is installed.

This skill holds the rules for a software development mission, which is any mission where the Product Owner builds software with a coding agent. The System Context holds the rules that apply to every kind of work. The Product Meta holds the facts and overrides for one product. This skill sits between them and holds the rules for one kind of work.

Where this skill and the Product Meta name a value, the Product Meta wins. Folders, file names, variable names, tag names, the stack, and the database name are values. Where the Product Meta is silent on a value, ask for it. Do not guess.

## What is in this skill

- This file holds the split of work, the instruction, the report, the rules file, the deploy, credentials, and walk habits.
- references/host-lessons.md holds lessons for a product on shared web hosting. Read it only when the Product Meta says the product runs on shared hosting.
- references/database-habits.md holds habits for database work through phpMyAdmin. Read it only when the Product Meta says the product uses phpMyAdmin.
- scripts/file_hash.py prints the byte size and SHA-256 of a file.

Run the script as `python3 -I scripts/file_hash.py FILE`.

## The Split of Work

Where the Product Owner builds with a coding agent, such as Claude Code or Codex, the work splits in two. Sage_AI reads the documents, specifies the change, and writes the instructions and any complete files. The coding agent holds the repository, places files, commits, runs the checks, and deploys. Sage_AI does not act on the repository. Everything below applies to whichever agent holds the repository.

- A known surgical edit stays with the coding agent. Copying a file into a session to change one line costs more than it saves. Sage_AI may take over an analysis that turns on reading a file, and says so when it does.
- A correction made in chat does not reach the agent. The next instruction carries the correction in its own words.
- Two AIs give two perspectives. The agent often notices something unclear and asks a question or makes a decision. It records the decision in its report. Read the report for it.

## Write the Instruction

- Write an instruction for the coding agent as a fenced code block addressed to it.
- The first line names where it runs and the working copy, and tells the agent to stop and report if the current working copy is not that one. A session cannot cross between working copies, because the repository rules are read once at session start.
- A block meant for another tool names that tool on its first line.
- Every instruction ends with a report line. The Read the Report section says what the line asks for.
- A file handed to the agent carries its byte size and SHA-256, and the agent checks both before it writes. Run scripts/file_hash.py to get both.
- An instruction that names new code takes the name from the repository's convention. Read the convention first, or leave the naming to the agent and say so.
- Where Sage_AI makes a design choice that the Product Owner has not confirmed, the instruction lists it, and the review of the build report asks for the confirmation.
- A functional test goes in the instruction. The agent runs the test before it reports. The agent wrote the code, so its tests are not independent. The Product Owner confirms behavior in a walk.

## Read the Report

- The agent writes its full report to a file in the folder the Product Meta names, which may sit outside the repository, and names the file in its last line. The Product Meta sets the folder and the file naming. Where the Product Meta does not name the folder, ask for it once. Do not guess.
- Work from the file, never from the closing summary. A summary without the file attached is incomplete input. Ask for the file.
- A report quotes command output from a capture, never a rebuild.
- Check the report against the specification. Confirm what passed, name anything that does not match, and write the next instruction.
- Kept in the folder the Product Meta names, the reports become a permanent record of every build mission.

## The Rules File

- The standing rules for working the repository live in the rules file the agent reads at the start of a session, such as CLAUDE.md for Claude Code or AGENTS.md for Codex. The Product Meta names the file.
- The rules file is a deliberate copy of rules that also live elsewhere. Refresh it in the same step where the log records something it should carry. The Transition is the last check.

## Deploy

- The agent runs every deploy, in two instructions. The first runs the dry run and reports it. The Product Owner reviews it. The second names the commit and runs the live deploy only after that review.
- The live deploy instruction requires the agent to confirm that HEAD is the named commit and that the working tree is clean before it runs. Where the deploy script uploads the working tree as it stands, those two checks tie the run to the tree the dry run reviewed.
- Before every dry run and every live deploy, the Product Owner sets the agent to a mode that asks for approval at each step. The approval belongs to the Product Owner at the prompt and not to a mode that guesses. Leaving plan mode turns auto mode back on, so the Product Owner switches the mode each time, immediately before the run. A missed switch costs a round trip.
- The message that carries each dry run or live deploy instruction says in its first line to switch the agent to the approval mode before running it. The reminder sits at the point of use and not only in this section.
- A pass tag marks a deploy that is live and checked. It is annotated, and its message states what was verified and how. It is created in the deploy instruction after the live run and the final full dry run, on the commit that was deployed, and it is pushed with main in one command, git push --atomic origin main followed by the tag. A tag that has been pushed is never moved or deleted. The Product Meta names how a tag is named.
- A build instruction may say do not push. The commit then stays local until the deploy instruction that follows it. That instruction pushes main, with its tag, after the live run. Any other instruction that makes a commit pushes it in the same instruction.
- A deploy never deletes files from the server.
- A deploy script should carry guards. It refuses to run outside the product's working copy, refuses to run with another product's credential file, and refuses to run when a directory listing fails or returns lines it cannot read.
- Where a page calls a function that only a changed include defines, the include is uploaded first and the page second. A deploy script that lists changed files in path order can list the page first, so the live deploy instruction names the order and runs one restricted upload per file.

## Credentials and Secrets

Two rules also stand in the System Context, so they hold when this skill is not installed. Never ask for repository credentials. Never print, log, or write a secret.

- A token pasted into a chat lives in that history permanently and can only be revoked.
- The agent never opens, reads, edits, or prints a configuration file that holds a credential. If a task seems to need one, it stops and reports. A configuration change is made by hand.
- When a check needs a live credential, the Product Owner sets it as an environment variable before the session starts. The agent confirms it is present and the right length, and never prints, logs, or writes it.
- One secret has one variable name, used by every walk and every check. A name the Product Owner has to look up is a name they set wrong. The Product Meta holds the names.
- A secret reaches a terminal by a masked prompt, never by reading the clipboard inside a pasted command. Copying the command to paste it replaces the secret on the clipboard.
- Never export a table into a session with a column that holds a live secret. Export with that column excluded, or query only the columns the question needs. The Product Meta names the column.

## Walk Habits

The System Context holds the walk itself: the numbered format, the control step, and the walk report. These habits are for a software development mission.

- A walk step that fills a form is written against a capture of the form. The values are handed over in the order the form shows its fields, each under the label the form uses.
- The walk steps and the execution run in two windows tiled side by side. A walk is checked against the brief's steps before it is delivered.
- A walk step that filters git by date names an explicit time, such as --after=2026-10-19T00:00:00. Without a time, git uses the current time of day and returns commits from the edge dates.
- The name and the folder of the walk report are set from the Product Meta before the walk report is delivered. The Product Owner saves the walk report by hand, so the name has to be right when it arrives.

## Stack Lessons

Read references/host-lessons.md when the Product Meta says the product runs on shared web hosting. Read references/database-habits.md when it says the product uses phpMyAdmin. Where the stack is not named in the Product Meta, ask once.

## What the Product Meta Holds

- The rules file name and the tag naming.
- The agent report folder and file name, and the walk report folder and file name pattern.
- The working copy: its full path, each top level folder and what it holds, and the docs folder and the reports folder. Where the Product Meta does not give them, ask once and propose adding them to the next Product Meta file.
- The secret variable names and the column that holds a live secret.
- The database name and PS3 facts such as the cron minute.
- The documents to read, the stack, the pins, and the terminology.

## Rules that hold in every step

- No instruction without a first line that names where it runs and the working copy.
- No work from a closing summary without the report file.
- No live deploy without a reviewed dry run and a named commit.
- No secret in a chat, a log, a report, or an export.
- Where this skill and the System Context differ, the System Context wins, and Sage_AI says so.
