---
name: code-review
description: "Workflow for reviewing a change (PR/commit) to this library: contract vs implementation, edge cases, numeric pitfalls; produces precise, line-anchored findings. Use for code review requests."
---
# Code-review playbook

1. `git show HEAD --stat` then read every changed file in full (not just the hunks).
2. **Javadoc is the contract.** For every method, compare each documented promise (mutation of
   inputs, exceptions thrown, formulas, inclusive/exclusive bounds) against the code.
3. Probe systematically with a generic checklist: boundary and degenerate inputs, numeric
   range/precision, index arithmetic, exceptions promised vs thrown, side effects, and
   consistency with sibling APIs.
4. Check whether the PR's tests actually exercise the risky paths, or encode wrong expectations.
5. Where cheap, confirm a suspicion with a scratch test, then delete it.
6. Report each distinct defect once, anchored to the exact line, with severity and a concrete fix.
   No style nits unless asked.
