# The KB Article Candidate

A candidate is one source proposed for an article. A curation agent proposes candidates, or the Product Owner gives a link and the skill fills one in. Each candidate is one JSON file in a Drive folder whose name ends in KB Article Candidates, such as MPX KB Article Candidates. The file carries links, never the article text.

    {
      "candidate_version": 1,
      "candidate_id": "KBC_20261227_01",
      "type": "authority",
      "title": "",
      "source_url": "",
      "post_url": "",
      "author_name": "",
      "source_name": "",
      "published_date": "",
      "summary": "A few sentences on what the source says",
      "proposed_hub": "",
      "proposed_keyword": "",
      "proposed_angle": "One sentence: what our article would say about this source",
      "why": "One or two sentences from the curation agent",
      "approved_date": ""
    }

- type is authority or linkedin_post.
- source_url is the work being curated, and it becomes the citation_url. For a post that is itself the work, it equals post_url.
- post_url is the LinkedIn post to comment on. It is required for linkedin_post and empty for authority.
- The proposed fields are a starting point. The full read and the interview can change them.

## Folders

- Proposed holds candidates waiting for review. A curation agent stops here.
- Approved may hold candidates accepted earlier and not yet written. They are taken up too.
- Rejected holds candidates passed over.
- Used holds candidates that became articles.

Review happens in the writing step, so accepting a candidate in the discussion approves it. Set approved_date then.

A passed-over candidate is moved to Rejected, and the reason is saved beside it in a small text file with the same name ending _reason.txt.

Check a candidate with `python3 -I scripts/check_candidate.py CANDIDATE.json`. Add --proposed before it is accepted, so that a blank approved_date passes.

The brief does not list the articles that exist. So a candidate is marked used by moving its file into Used.
