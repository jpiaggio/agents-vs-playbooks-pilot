---
name: bugfix
description: "Workflow for fixing a reported bug in this repository: reproduce, localise the root cause, minimal fix, regression test. Use for any bug report or failing behaviour."
---
# Bug-fix playbook

1. **Reproduce first.** Write a focused failing JUnit test from the report's example, in the
   test class that mirrors the class under test. Run it and confirm it fails *for the reported reason*.
2. **Localise the root cause.** Follow the call path from the public API inward through
   any package-private helpers. Read the Javadoc contract. The defect is often in a
   shared helper, not in the method named in the report. Check sibling overloads and subclasses
   that share the code path.
3. **Fix minimally** at the root cause; do not add defensive patches at call sites.
4. **Verify:** the new test passes; run the test classes of every caller you identified;
   then the package's tests.
5. **Check variants** mentioned in the report (`...IgnoreCase`, primitive overloads, subclasses).
6. Final message: root cause (file:line), fix, tests run.
