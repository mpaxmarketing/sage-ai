# Log Entry Skeleton

Skeleton: Log Entry Skeleton
Skeleton version: 4
Skeleton date: 12/16/2026

A Skeleton is a starting file with the structure and the rules in place and blanks for the mission's content. Sage_AI reads this file from the clone of the sage-ai repository, copies it, fills it in for the mission, and writes the result as one JSON log entry in the log folder. It does not write to this file.

How to fill it. Replace every bracketed variable. Add a line to activities_executed for each activity. Add a line to each list for each item. Leave a list with one line reading None where there is nothing to say, and one line reading not recorded where the fact exists but was never written down. Leave out claude_md_snapshot, commit_reference, verified_by_hand, defects_found, decisions, and rules_added in a marketing entry.

Write the file from the JSON block below. Leave these notes and the rules out of it.

# Log Entry

```json
{
  "created_at": "[created_at]",
  "updated_at": "[updated_at]",
  "mission_name": "[mission_name]",
  "sprint_token": "[sprint_token]",
  "plan_advanced": "[plan_advanced]",
  "activities_executed": [
    "[activity]",
    "[activity]"
  ],
  "how_this_advances_the_plan": "[how_this_advances_the_plan]",
  "start_date": "[start_date]",
  "end_date": "[end_date]",
  "walk_reports": [
    {
      "name": "[walk_report_name]",
      "in_walks_folder": "[present_or_missing]"
    }
  ],
  "carried_forward": [
    "[carried_forward]"
  ],
  "claude_md_snapshot": "[claude_md_snapshot]",
  "commit_reference": "[commit_reference]",
  "verified_by_hand": [
    "[verified_by_hand]",
    "[verified_by_hand]"
  ],
  "defects_found": [
    "[defects_found]",
    "[defects_found]"
  ],
  "decisions": [
    "[decision]",
    "[decision]"
  ],
  "rules_added": [
    "[rule_added]",
    "[rule_added]"
  ]
}
```

# Rules

- The marketing log entry goes in the Planning phase folder in X.1.3 Logs. The development log entry goes in the Development phase folder in X.2.3 Logs. X is the product number.
- Each entry is one JSON file. Name it with the date and the mission name.
- Each activity in activities_executed is a short sentence.
- created_at and updated_at are ISO 8601 with the UTC offset, for example 2026-11-25T08:10:00-07:00. start_date and end_date are dates in YYYY-MM-DD form.
- start_date and end_date are filled in by Sage_AI, as Log Entries in the System Context says. The Product Owner is not asked for them. Time is counted by the day.
- created_at is set once. updated_at changes whenever the entry changes.
- sprint_token is required on every entry. A Mission is a chat in service of a Sprint, so every entry has one. It is the token in the Sprint heading of the plan, for example TmplPass.
- walk_reports names each walk report the Mission produced or ran. Each item is an object with the file name and in_walks_folder, which reads present or missing. Where there was no walk, the list holds one line reading None.
- carried_forward lists each open item the Mission hands to a later Mission, one line each, with where it lives. Where nothing is carried, the list holds one line reading None.
- None means there is nothing. The words not recorded mean there is something that is unknown.
- A development entry carries six extra fields after carried_forward: claude_md_snapshot, commit_reference, verified_by_hand, defects_found, decisions, and rules_added. A marketing entry does not.
- verified_by_hand says what the Product Owner or a session checked against the live thing, what was not read back, and every read that stopped early with the characters read and the total.
- defects_found names each fault in the product, a document, a brief, or an instruction, with what it cost and the cause where it is known.
- decisions gives each decision with its reason on the same line, what was left alone on purpose, and what the Product Owner chose.
- rules_added gives each rule, where it went, and the failure that produced it. A lesson that failed the four checks is named here as a Sprint Note or a Watch List line.
- The PS3 migration exception, for created_at, sprint_token, and the file name of a migrated entry, is in the System Context under Historical records. It ends when that migration is closed.
- The Skeleton is global. The entry built from it is localized.
