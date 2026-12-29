---
name: maintain-docs
description: Use when asked to audit, shorten or reconcile project documents, for regular document reviews, before adding a standing rule or when a document reaches its word limit, but skip routine edits that go with code changes.
metadata: {version: "0.6.3"}
---
# Maintain project documents

The user's request and the project's rules win over this skill.

## 1. Is there work to do?

Scan the project's guidance, links and file list. If asked to shorten a
document, do it even for a single page. If no particular edit was requested
and the documents are a few short pages, say so and stop without changing
or setting up anything. For an audit, report findings only.

## 2. Find where each decision belongs

- Note each document's purpose, size and checks. Separate current rules,
  open work, history and generated pages. Trace generated facts to their source.
- For each topic, find its heading, code, tests and the pages that rely on it.
  Search for old names too. Trace changes in shared code back to those pages.
- Compare the text, the decision, the code path and what the tests assert.
  Check combinations even when each part has a test.
  Correct stale guidance only if you can name the later decision. Report code
  that breaks an agreement. Mark agreed changes still to come. If unsure,
  keep both accounts and ask the owner with the evidence for each.
- Keep each decision under one stable heading. Elsewhere link to it and state
  only what differs locally and when. Put its history in the commit message.

## 3. Before adding a rule

Name the failure or risk, why existing guidance missed it, where it applies
and the exceptions. Could shared code or a test prevent it? If a test already
covers it and no judgment remains, name the test in your reply and add nothing.

For a new rule, show where it belongs, how to check it and which words it
replaces. If nothing can go, justify the extra space. The rule and any
increase need the owner's agreement.

## 4. Shorten one topic at a time

- Give an independent reader **only the original**. Have them list its rules
  and exceptions and quote each condition. Two messages with different
  conditions are two rules. An agent you start may load its folder's guidance
  by itself, so leave that guidance as it is until the reader has listed it.
- Keep reasons and agreement dates, open issues, pending decisions and
  evidence the user asked to keep. Replace examples with test links only
  if the tests assert those details.
- When one sentence covers several cases, check each in the code. Keep a
  condition stated for one case with that case.
- Cut a past investigation only if a commit message, issue or history page
  records it. If only an older version of this document tells it, let the
  owner decide.
- List only what moved, changed meaning or went, with the reason. Quote the
  surviving words, for a repetition only the few that carry its condition.
  For a removal, name what superseded it or where the project keeps it. Keep
  the list short, without mere tightening.
- Once the reader has listed the rules, show them the draft. Have them find
  each rule and flag anything lost or weakened. Then have them go the other
  way: for each new sentence that covers several cases, check that the original
  says it of each one. Only then show your list of cuts and reasons. Restore
  what was lost, weakened or widened and have it read again.
  Without this reading, leave cuts as a proposal even where
  `implement-and-verify` allows self-review.

## 5. At a regular review

At the project's interval, find the last review in commit messages. Pick the
topic that grew most since then or the oldest disagreement. Without an earlier
review, start with the largest repetition within or across current guides, rules
and plans. Skip generated copies and archives. Two passages repeat if they give
the same readers the same instruction under the same conditions, even in
different words. People and agents are different readers.

Clean up one topic. Estimate its saving before you start the reader: where it is
small, correct only what is wrong and cut elsewhere. Report the words of all
documents before and after (step 6 counts `.md` and `.markdown`), the cuts and
open decisions. Finish with fewer words, or say why no cut is safe or worth its
reading. Name the review in its commit message. Add no log.

## 6. Check the result

- Compare with the latest shared version. If another agent changed the topic,
  reread the combined rules and tests even after a clean merge. Check for
  competing decisions and space spent twice.
- Regenerate affected indexes. Check links, references and limits. If the
  project lacks a word check and uses Git, run
  [scripts/doc_limits.py](scripts/doc_limits.py) with Python 3 from the project.
  Pass `--base REV` for the latest shared commit included in your work.
  Without `--settings FILE`, limits only warn.
- For the project's own limits on documents, groups or list entries, adapt
  [doc_limits.example.json](scripts/doc_limits.example.json) and keep it there.
  `main` and `default` are required, and each new document needs its own limit
  or a place in `free`. An entry's marker counts as a word, and one written
  completely anew has to fit. For the project's own check, run a copy of the
  script kept there, always with `--settings`: a skill's folder can change.
- Run it again with `--removed` for missing sentences. Check the exit code
  and read the diff too. The report misses moves.
