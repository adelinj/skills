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
- Commit all of the item and nothing of another to your branch: unfinished parts
  too, and a staged version before the later edit of the same file.
- Note at the item what is done and what is missing, what you checked with which
  result, the open findings, the repairs that failed, whether the closing round
  is over, and what the user decided in your conversation.
- Say there last that it is ready to be taken over, and change nothing for it
  after that. Leave your line; the new owner replaces it.

## Take over

1. **Say so at the item:** that you are taking it over, by whose word and from
   which branch. Read it again; if another agent says the same, stop and ask.
2. **Let it come to rest.** If the other can still work, have it hand over
   first. If not, stop its jobs for the item or wait until they end, and see
   whether the work has landed. Ask the user about what you cannot see.
3. **Copy** into a worktree and a branch of your own, which in the end hold all
   of this item and nothing of another that has not landed: its commits and what
   is stashed, staged, edited, new, deleted or renamed. Commit two versions of a
   file one after the other. Start from its last commit or, where another item's
   work lies in or below its commits, from the target branch. Leave out what Git
   ignores. Compare the two, file by file, and ask where you cannot part two
   items. Change and delete nothing in its worktree.
4. **Take the line.** Replace exactly the owner line you read with your own, in
   one edit, or have the user do it where you cannot. If another line stands
   there by now, stop and ask. Its review lines stay while the reviewed commit
   is the same. Then see once more that nothing has landed or changed there
   since you copied.
5. **Understand it.** Read the request, the notes and the whole diff, and run
   the fast checks: a note can be older than the code. Repairs that failed
   before count as yours. Ask the user for what only the other conversation
   holds.
6. **Get your own yes.** One that the user gave the other agent, such as to
   land, is none to you, unless the project's guidance allows the step.
7. **Have it reviewed** by a session that had no part in it. Whoever changed any
   of it is an author: you, the session you took it from, and a reviewer that
   repairs it now. First join the in-between commits, so that no version you
   dropped lands with the rest.

## When the first one is back

It reads the list before it does anything else. Where its line is gone, or
another agent says there that it is taking over, it changes, commits and lands
nothing for that item, does not review it, and says so. It can take another
item, or this one back by the same steps. It removes its old worktree and branch
only once the work has landed and nothing in them is lost.
