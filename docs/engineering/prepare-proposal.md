# prepare-proposal

[Skill](../../skills/engineering/prepare-proposal/SKILL.md)

## What it does

It has the agent prepare a decision for you, so that one message on your phone
is enough to say yes or no, and the yes still holds the next day. That can be a
design, a feature, a plan, a rule or a choice between ways.

1. **Is a proposal needed at all?** The agent looks first at what you have already
   decided and does not ask that again. What you asked for and is easily undone,
   it simply does. When only a fact is missing, it asks for that. Any other
   choice it prepares, also one that sounds small, such as how long you keep the
   records of people who leave.
2. **Prepare,** as much as a wrong yes would cost: what you need it for, how it
   is today and how often the problem occurs, what your project already has for
   it, what each way costs. It picks real cases before it compares the ways,
   also those that just do not fit. What people will see it shows before and
   after, on each device.
3. **Write one message,** aiming at 250 words for one decision. It opens with the
   question and a recommendation. Then come the reason, what a yes covers, the
   strongest point against it, the cost and what happens after a yes; what the
   agent could not check is named and not covered by the yes.
4. **After it is sent,** a yes covers what the message showed and nothing more.
   A clear "yes, but" is taken in without another round, unless it changes the
   cost, the risk or who is affected. Silence is no yes.

It builds nothing. For code, [`implement-and-verify`](implement-and-verify.md)
starts from the text you agreed to.

## When to reach for it

The agent picks it up when you ask it to suggest, propose, design or plan
something, or when a choice with consequences is yours to make. You can also
name it: `/prepare-proposal` in Claude Code, `$prepare-proposal` in Codex.

It is not for easily undone work that your request covers, or for a plain
question.

## What it reads from your project

One fact: where decisions are kept. Without it the agent looks for such a page
itself, and gives the agreed text to whoever builds it. To name the place, add
this to your `AGENTS.md` or `CLAUDE.md`:

```markdown
- **Decisions:** `docs/decisions.md`, one entry each with its date and reason
```

If designs need a critique of their own before you see them, say so there too.
The skill names none.

## Common questions

**What does such a message look like?** For the rule in a small club's mailbox:

> May I archive newsletters, delivery notices and thank-you notes on my own? I
> recommend yes: mail takes too much of your day, and last month this was 87 of
> 140 mails, by my guess ten minutes a day.
>
> Nine were doubtful, and I would leave all such mails to you: four thank-you
> notes that end with a question, three delivery notices with a bill, two
> newsletters with a date to sign up by. Everything else stays in the inbox.
>
> Against it: a mail that I judge wrongly you would see late. If that happens
> more than once a month, I would advise to stop.
>
> It costs nothing, nothing is deleted, and you can take the rule back at any
> time. After the first week I send you the list of what I archived.

**Does it ask me more questions?** It should ask fewer. The agent asks only what
neither your request nor your project answers, and decides itself what is easily
undone. More than three questions usually mean that it has not done its own part.

**Will every small change now wait for a yes?** No. What your request covers and
what one step takes back is done, and you hear which way it took. If an agent
still asks, tell it so, or write into your guidance what it may decide.

**Why does it argue against its own recommendation?** Because people tend to take
what is put before them as the default;
[58 studies together](https://ideas.repec.org/a/cup/bpubpo/v3y2019i02p159-186_00.html)
found a considerable effect. The strongest point against it lets you see what
you would be accepting.

**What if I say yes too fast?** The yes covers only what the message showed. When
the agent finds another place, a higher cost or a new risk while building, it
asks about that alone.

**What if I agreed to something earlier that is now in the way?** The agent keeps
to it, but tells you: what was agreed, why, and what speaks against it now. You
decide whether it still holds.

**Does it call other agents?** Only where a wrong yes is costly or hard to undo,
such as a rule that deletes records. The other agent gets the need and the
material but not the first one's answer, and you hear where the two differ, or
that there was no second view.

**Can another agent pass on my yes?** Not under
[`share-work`](share-work.md#common-questions), which says what a message from
another agent can and cannot do.

**How does it differ from skills that interview you?** Those such as
[brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md)
or [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)
find out by questions what you want. They fit better when you do not know that
yet. This one fits when you know what you need and want to be shown a way that
you can judge. Use one of them for a task, not both: the first also has its own
steps up to the approval.

**Does it work?** There is one trial so far: an invented choir's website, one
request, three answers with the skill and three without, all by the same strong
model. Two judges, Codex and Claude, scored them in pairs without knowing which
had the skill. Out of 36 points:

| | With the skill | Without |
| --- | --- | --- |
| First judge | 29, 31, 32 | 17, 25, 23 |
| Second judge | 30, 31, 35 | 19, 26, 25 |
| Words | 536, 498, 419 | 383, 420, 482 |

Both preferred the answer with the skill in all three pairs. But these answers
were longer than they had to be, and none of the six said who passes a yes on to
those who must act. The skill was changed for that, and three new answers were
made. The first judge compared them with the three from before, again without
knowing which was which: 32, 32 and 34 points against 29, 31 and 30, with 357,
376 and 347 words against 536, 498 and 419. It preferred the new one in all
three pairs. None reached the 250 words the skill asks for. A few sentences were
changed after that and tried only on the short cases.

This is little evidence: one task, a few runs, and a list of points written by
the author of the skill. No person had to decide or live with a decision.
Whether people decide faster or regret less has not been measured, here or in
any study we found. Watch the points below.

## It's working if

- you can answer from the message alone, without opening a file or asking back;
- you seldom take a yes back, and nothing is built that you did not see;
- small things are done without a question;
- no message asks what you have already decided;
- "not worth it" comes back now and then as the recommendation.
