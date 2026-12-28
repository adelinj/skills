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

- Commit everything to your branch, unfinished parts too, and say which.
- Note at the item what is done and what is missing, what you checked with which
  result, the open findings, and what the user decided in your conversation.
- Stop your jobs for the item. Leave your line; the new owner replaces it.

## Take over

1. If the other can still work, have it hand over first, and wait for its note.
   Then read the list again, and replace its owner line with your own in one
   edit. Its review lines stay while the reviewed commit is the same.
2. Make your own worktree, on a new branch from its last commit. Copy its
   uncommitted and new files into it. Change and delete nothing in its worktree.
3. Read the request, the notes and the whole diff, and run the fast checks: a
   note can be older than the code. Ask the user for a decision that only the
   other conversation holds.
4. A yes that the user gave the other agent, such as to land, is none to you.
   Ask again, unless the project's guidance allows it.
5. Stop its jobs for the item if you can. Go on with the review by one that had
   no part: whoever reviewed the work before and now changes it is an author.

## When the first one is back

It reads the list before it does anything else. Where its line is gone, it
changes, commits and lands nothing for that item, and says so. It can review the
item, take another, or take this one back by the same steps. It removes its old
worktree and branch only once the work has landed and nothing in them is lost.
