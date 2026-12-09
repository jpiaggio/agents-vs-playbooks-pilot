# Apache Commons Lang: agent guide

Java 8-compatible utility library (`org.apache.commons.lang3`), ~100k lines of main code,
JUnit 5 tests. Maven build; all dependencies are already in the local cache.

## Build & test (always offline)
- Compile only: `mvn -o -q compile`
- One test class: `mvn -o -q test -Dtest=RangeTest -Dsurefire.failIfNoSpecifiedTests=false`
- Several: `-Dtest='StringUtils*Test,CharSequenceUtilsTest'`
- The full suite takes several minutes. Run targeted classes while iterating and the
  related package's tests before finishing. Do **not** run `mvn verify`/`site`/`install`.
- Surefire reports: `target/surefire-reports/*.txt`.

## Code map
- Large facade classes (`StringUtils`, `ArrayUtils`) delegate shared work to package-private helpers.
- `Range<T>` is the generic base. `NumberRange` ← `IntegerRange`/`LongRange`/`DoubleRange`.
- Tests mirror main packages; per-feature test classes such as `StringUtilsAbbreviateTest`.

## Conventions (enforced in review)
- Apache license header on every new file; Javadoc on every public member, `@since 3.19.0` for new API.
- `final` on parameters and locals; no wildcard imports; 4-space indent; Java 8 language level only.
- Tests: JUnit 5, class extends `AbstractLangTest`, package-private test classes and methods.
- Null-safe APIs: document null handling in Javadoc like the surrounding methods.
- Keep public API binary-compatible. Never change existing behaviour unless the task is to fix it.

## Definition of done
1. The change compiles. Targeted and related tests pass.
2. New behaviour has tests; bug fixes have a regression test that failed before the fix.
3. Diff is minimal and focused: no drive-by reformatting, no unrelated files.
4. Summarise what changed and why in your final message.

## Playbooks
Step-by-step workflows exist as skills: `bugfix`, `feature`, `refactor`, `test-writing`,
`code-review`. Load the one that matches the task before starting.
