---
name: refactor
description: "Workflow for behaviour-preserving refactoring (extract class/method, move code) in this repository with a safety net of existing tests. Use for any restructuring task."
---
# Refactoring playbook

1. **Establish the safety net:** identify and run the tests that cover the code you will move
   and record that they pass *before* any change.
2. **Move, don't rewrite.** Copy method bodies verbatim; only adapt references (e.g. calls to
   other `StringUtils` helpers become `StringUtils.x(...)`). Keep constants identical.
3. Keep every public signature and its Javadoc unchanged. Delegate with a single `return` statement.
4. New classes: license header, Javadoc, `final`, private constructor, package-private unless told otherwise.
5. **Never edit existing tests** in a refactor. If a test breaks, your refactor changed behaviour.
6. Re-run the safety net, then the wider `StringUtils*Test` set.
