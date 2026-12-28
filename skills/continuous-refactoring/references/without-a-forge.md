# Reference: a round without a forge

Where **Merge requests** says `none`. A handed-over branch
(`../../continuous-refactoring-run/references/opening-a-merge-request.md`, step 5) stands in for the merge request
throughout `../SKILL.md`: it is open until merged (`../../continuous-refactoring-run/references/worklist.md`,
*A ticket's merge request*), and counts for *Stops* like one. There is no draft and nothing to mark ready. The
Driver still writes no file.

- **Ready.** Nothing is pulled. A branch that no longer merges into the default branch gets a base update, as `ready.md` says. There
  is no draft left behind, and no answer or request for changes to read: the human's word comes in the call.
- **Review.** The subagent is handed the branch's name in place of the link and returns the tip it reviewed with
  its verdict (`../../continuous-refactoring-run/references/reviewing-a-merge-request.md`).
- **Verdict.** Nothing is posted. The verdict, the branch and the reviewed tip go into the Status and the Log:
  mergeable with `review only` as a branch for the human to merge, a question or what it waits for as such. Request
  changes → step 2 with a run that names the ticket, the findings in its call; after two reworks the Status asks
  the human. Mergeable with `merge` → *Merging*, unless a decision is put to the merge (`merging.md`). A goal counts a branch this session found mergeable as ready.

## Merging

In place of `merging.md`, on the default branch:

1. `git rev-parse <branch>` still gives the reviewed tip; otherwise back to step 3. Note the files it touched:
   `git diff --name-only <default branch>...<tip>`.
2. `git merge -m "Merge branch '<branch>'" <tip>`. A conflict → `git merge --abort`, a base update, then step 3 again.
3. **Landed:** `git diff <tip> <default branch> -- <files the branch touched>` is empty, or holds only what merged
   since. Anything else → the Status names what differs, and the Driver stops (`../SKILL.md`, *Stops*).
4. `git branch -d <branch>`.

*Done when* the verdict and the reviewed tip are in the Status, or the branch is merged and deleted.
