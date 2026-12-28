# Playbook: The Driver

The playbook for humans who want the suite to keep going by itself. `/continuous-refactoring` is the **Driver**: it works one **round** after another, with a **cadence** between them, until an end. You are asked only where a decision is yours.

A round is one run, the review of its merge request, and any rework:

```
check the project → a run in a subagent → review its merge request → settled, or rework → wait the cadence → next round
```

## The call

It starts without asking, and says back in one sentence what it took. Everything has a default; say otherwise in your own words.

| Setting | Default | You can say |
|---|---|---|
| Merge | `review only`: it comments, and you merge | `merge` |
| End | five rounds | a number of rounds, of merged merge requests, a time, "until nothing is workable", a goal ("until PHP 7.4 to 8.5 is supported") |
| Cadence | 30 minutes between rounds | another duration, "no pause" |
| Call | none: each run makes its own Track choice, Investigation included | a Track ("Guardrails"), a restriction ("only the Rector tools") |
| Log | none | a file your repository ignores, one line per round. The log is for you; the Driver reads its state from the tracker |

For one run alone, a named ticket or [a Pack of your own](own-tool.md), call [`/continuous-refactoring-run`](run.md). Given one of those, the Driver passes it on.

## What a round does

- **Every run starts fresh.** A run in a subagent has a context of its own, so the hundredth run reads the tracker as clearly as the first. It is always autonomous, and your `AGENTS.md` rules go with it.
- **It names a ticket for the run to go on with:** to bring its merge request onto the default branch, to rework a merge request it or you asked changes on, for the next part of a ticket worked in several merge requests, for a question you answered, or when you ask. It never names a ticket that waits or is blocked: naming it would work it whatever its state.
- **It reviews every merge request in a subagent of its own**, with your project's review skill where there is one, otherwise as an engaged human reviewer would: within the scope of its ticket, behaviour kept, checks green, the description says why the change is safe. It measures again every figure the description gives and checks again every claim it makes about a tool's behaviour, and after a rework it checks what changed since its last verdict and reproduces each earlier finding to confirm it is fixed.
- **Merge requests that can no longer merge come first.** Before each round, and before it stops, the Driver reads whether its open merge requests still merge — after a merge of yours, say — and has each blocked one brought onto the default branch in a run of its own. That is no round and no rework, and has no limit. A conflict resolved by hand is reviewed again.
- **A merge request is a draft until the review passes it.** Each run opens its merge request as a draft; the Driver marks it ready once its verdict is mergeable, and makes it a draft again, with a comment saying why, when it asks for changes or asks you. A draft that an interrupted run left behind is reviewed in the next round. A run alone gives its own merge request the same review.
- **The review checks the branch in isolation.** With a **Check a ref** command in your tracker file it runs that on the merge request's tip; without one it builds a worktree and the services itself and takes them down again, and its verdict names anything it could not.
- **A red check the merge request did not cause waits instead of being reworked.** When CI fails in code or configuration the ticket keeps out of scope, the run files a ticket for the cause and the merge request waits for it as a draft; once that ticket's merge request is merged, the waiting one is brought onto the default branch and reviewed again. A cause outside the repository, such as an external service, becomes a question for you on the merge request. A merge request with an unanswered question waits for your answer: it is never passed as mergeable, even when its checks turn green, and gets no new question.
- **Rework stays in the round.** A request for changes is posted on the merge request, and a run answers it at once, with no cadence between. After two reworks without a mergeable result the merge request goes to you. A round holds up to three runs, and counts as one.
- **Without a forge**, a handed-over branch takes the merge request's place: the Driver reviews it, reports the verdict and the commit it saw in its status, and with `merge` merges exactly that commit locally and deletes the branch.
- **With `merge`**, it waits for green CI and uses your repository's merge method. Where your tracker file says CI is started by hand, or that there is none, it waits for nothing and merges on the checks its review ran, and the status says that CI did not run; set `review only` if CI should run first. It checks for a merge request stacked on the branch before deleting it, and that the merge really landed the branch's content. If not, it stops: the correction is a normal merge request, never a rewrite of history. A merge request that asks you for a decision, such as a changed behaviour a new major version of a dependency brings, it does not merge: it leaves it ready for you and names the decision.

## The cadence

It is counted from the end of the round before. The Driver waits in its session where your environment has a timer. Otherwise it ends and says when the next round is due, and the next call works the next round. A short cadence is all a session holds; a longer one, once a day say, is yours to set up with your own scheduler. See [known limitations](../known-limitations.md).

## Where you come in

The Driver never answers an open question itself, and it goes on with the next ticket while one waits for you.

| What waits for you | Where it is | What you do |
|---|---|---|
| A question that came up while planning | an `Open question` comment on the ticket, posted by the run | answer on the ticket; the Driver names it once you have |
| A question the Driver has about a merge request | a comment on the merge request | answer there, and call again |
| A merge request reworked twice without passing | a comment on the merge request | as above |
| A merge request you want left alone | make it a draft yourself | mark it ready, or comment, when the suite may go on: until then the Driver reviews, reworks and updates nothing on it, and lists it as waiting for you |
| A conflict that needs a decision | a comment on the merge request, naming the files and what each side changes | say what to keep, or resolve it yourself |
| A mergeable merge request, with `review only` | a comment on the merge request | merge it, or ask for changes there: the next round reworks it |
| A mergeable merge request that puts a decision to you, with `merge` too | its description, under a heading of its own | merge it to accept, or ask for changes there |
| A change a run wants in your `AGENTS.md`, or a ticket the Driver would file | the Driver's message, with the wording | make it yourself, or not: the Driver files no ticket and changes none of your files |

It tells you about each as it happens, through whatever notification your environment has, and writes one status line after every round. It posts nothing on a waiting ticket: the answer is yours. Every comment it posts carries a hidden mark, so a comment without one is read as yours, even under your own account ([known limitations](../known-limitations.md)).

## How it ends

- **Done:** a run finds nothing workable, and nothing waits.
- **Paused:** a run finds nothing workable but tickets wait, are in review or are blocked; or, with `review only`, more than three merge requests are open. It lists what each needs. Call again once you have dealt with them.
- **Something broke:** a run failed, the working tree is not clean after a run (a run that left another branch checked out on a clean tree is no stop: the Driver checks out the default branch again and tells you), a merge did not land, or two runs in a row ended without a merge request and without a new waiting ticket.
- **Your end:** by default the fifth round. A goal ends right after the review once nothing toward it is left but merge requests the review finds mergeable; with `review only` you merge them, and the closing message lists them.

## Who starts it

You or a schedule, by its name. An agent that wants refactoring done calls `/continuous-refactoring-run`; a Driver started in a subagent stops and says so.

## The first call

On a project without a `## Refactoring operations` section the onboarding asks you questions, and a run in a subagent can ask nobody. So the first call runs the onboarding right in your session, and stops: commit what it wrote, then call again.
