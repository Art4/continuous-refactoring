# 01 — A merged part is no finding

Type: task
Status: done

Named in three plays (r16 and r17 on 46b220c, r16 on 75c4215). `reconcile.md`, step 1, lists "merged, and it
delivered a part … keep it open" among the findings, and step 2 lays out one decision point for the findings. A
ticket that stays open across many merge requests — a coverage ticket, a rollout, a baseline shrunk in parts — has a
merged part as its newest merge request on almost every run, so each run lays out a decision point whose only answer
is the state already in place, and that writes nothing.

Decide whether a merged part of the newest merge request is a finding at all, or only information Reconcile reads
and passes on.
