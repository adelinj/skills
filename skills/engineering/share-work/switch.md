# Switch to another agent

For when an agent is out of quota, or the user wants another one to go on. It
works the same in every direction, and back again.

## Who decides

Only the user, or whoever the project or the user names for it. Tell them at
once which items the agent has, what its branches and worktrees hold and, if you
know it, when its quota returns. Ask which items to hand over and which wait.
That it is out of quota you know from its own error or from the user; silence
alone does not show it.

## Hand over, while you still can

- Stop your jobs for the item, or wait until they end.
- Commit what belongs to the item to your branch, unfinished parts too.
- Note at the item what is done and what is missing, what you checked with which
  result, the open findings, the repairs that failed, whether the closing round
  is over, and what the user decided in your conversation.
- Say there last that it is ready to be taken over, and change nothing for it
  after that. Leave your line; the new owner replaces it.

## Take over

1. **Let it come to rest.** If the other can still work, have it hand over
   first. If not, stop its jobs for the item or wait until they end, and see
   whether the work has landed. Ask the user about what you cannot see.
2. **Copy.** Make your own worktree, on a new branch from its last commit. Bring
   over what it had not committed for this item: edits, new files, deletions and
   renames, but nothing that Git ignores. Compare the two file by file. Leave
   what belongs to another item, and ask where you cannot part them. Change and
   delete nothing in its worktree.
3. **Take the line.** Replace exactly the owner line you read with your own, in
   one edit, and note the branch you copied. If another line stands there by
   now, stop and ask; if you cannot edit it, have the user remove it. Its review
   lines stay while the reviewed commit is the same. Then see once more that
   nothing has landed or changed there since you copied.
4. **Understand it.** Read the request, the notes and the whole diff, and run
   the fast checks: a note can be older than the code. Repairs that failed
   before count as yours. Ask the user for what only the other conversation
   holds.
5. **Get your own yes.** One that the user gave the other agent, such as to
   land, is none to you, unless the project's guidance allows the step.
6. **Have it reviewed** by a session that had no part in it. Whoever changed any
   of it is an author: you, the session you took it from, and a reviewer that
   repairs it now.

## When the first one is back

It reads the list before it does anything else. Where its line is gone, it
changes, commits and lands nothing for that item, does not review it, and says
so. It can take another item, or this one back by the same steps. It removes its
old worktree and branch only once the work has landed and nothing in them is
lost.
