## Code review request

The last commit (`git show HEAD`) is a pull request adding `org.apache.commons.lang3.math.Stats`.
CI is green. Review it as a senior maintainer of this library before it is merged.

Do **not** modify the code. Write your findings to `REVIEW.json` in the repository root:

```json
{"findings": [
  {"file": "src/main/java/...", "line": 42, "severity": "critical|major|minor|nit",
   "title": "short title", "explanation": "what is wrong and how to fix it"}
]}
```

Report only real problems (correctness, contract/Javadoc violations, API design); avoid
padding the list with style nits.
