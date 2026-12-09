# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `6aa025d1-b1b8-4b34-89a8-41015ac15ec4`  
> - **Started:** 12/9/2026, 7:19:53 PM  
> - **Duration:** 3m 25s  
> - **Exported:** 12/9/2026, 7:23:18 PM  

---

<sub>1s</sub>

### User

## Write unit tests for `CharSetUtils`

`org.apache.commons.lang3.CharSetUtils` has no unit tests. Write a thorough JUnit 5 test class
`src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` covering every public method,
including null/empty inputs, set syntax (ranges such as `"a-e"`, negation such as `"^a"`),
and edge cases. Follow the conventions of the existing tests (e.g. extend `AbstractLangTest`).

Do not modify production code. All tests must pass.


---
You are working autonomously in a sandboxed checkout of this repository. Nobody will answer questions: make reasonable decisions, complete the task end-to-end, and finish with a short summary of what you changed and how you verified it. Maven runs in quiet mode: it prints only warnings, errors and test failures, so a build with no output and exit code 0 succeeded.

---

<sub>3s</sub>

### `skill`

**test-writing**

<details>
<summary>Arguments</summary>

```json
{
  "skill": "test-writing"
}
```

</details>

```
Skill "test-writing" loaded successfully. Follow the instructions in the skill context.
```


---

<sub>3s</sub>

### `bash`

**View CharSetUtils source**

`$ cat /workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java | grep -v '^\s*\*' | head -150; ls /workspace/src/test/java/org/apache/commons/lang3/CharSet*`

<details>
<summary>105 lines</summary>

```
/*
package org.apache.commons.lang3;

import org.apache.commons.lang3.stream.Streams;

/**
public class CharSetUtils {

    /**
    public static boolean containsAny(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return false;
        }
        final CharSet chars = CharSet.getInstance(set);
        for (final char c : str.toCharArray()) {
            if (chars.contains(c)) {
                return true;
            }
        }
        return false;
    }

    /**
    public static int count(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return 0;
        }
        final CharSet chars = CharSet.getInstance(set);
        int count = 0;
        for (final char c : str.toCharArray()) {
            if (chars.contains(c)) {
                count++;
            }
        }
        return count;
    }

    /**
    private static boolean deepEmpty(final String[] strings) {
        return Streams.of(strings).allMatch(StringUtils::isEmpty);
    }

    /**
    public static String delete(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return str;
        }
        return modify(str, set, false);
    }

    /**
    public static String keep(final String str, final String... set) {
        if (str == null) {
            return null;
        }
        if (str.isEmpty() || deepEmpty(set)) {
            return StringUtils.EMPTY;
        }
        return modify(str, set, true);
    }

    /**
    private static String modify(final String str, final String[] set, final boolean expect) {
        final CharSet chars = CharSet.getInstance(set);
        final StringBuilder buffer = new StringBuilder(str.length());
        final char[] chrs = str.toCharArray();
        for (final char chr : chrs) {
            if (chars.contains(chr) == expect) {
                buffer.append(chr);
            }
        }
        return buffer.toString();
    }

    /**
    public static String squeeze(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return str;
        }
        final CharSet chars = CharSet.getInstance(set);
        final StringBuilder buffer = new StringBuilder(str.length());
        final char[] chrs = str.toCharArray();
        final int sz = chrs.length;
        char lastChar = chrs[0];
        char ch;
        Character inChars = null;
        Character notInChars = null;
        buffer.append(lastChar);
        for (int i = 1; i < sz; i++) {
            ch = chrs[i];
            if (ch == lastChar) {
                if (inChars != null && ch == inChars) {
                    continue;
                }
                if (notInChars == null || ch != notInChars) {
                    if (chars.contains(ch)) {
                        inChars = ch;
                        continue;
                    }
                    notInChars = ch;
                }
            }
            buffer.append(ch);
            lastChar = ch;
        }
        return buffer.toString();
    }

    /**
    @Deprecated
    public CharSetUtils() {
    }
}
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java
<shellId: 0 completed with exit code 0>
```

</details>


---

<sub>6s</sub>

### `bash`

**Extract Javadoc examples and test header**

`$ cd /workspace; grep -n '^\s*\*\s*\(CharSetUtils\|<pre>\)\|^\s*\* @\(param\|since\)\|public ' src/main/java/org/apache/commons/lang3/CharSetUtils.java | grep -v '@param' ; sed -n 1,40p src/test/java/org/apache/commons/lang3/CharSetTest.java`

<details>
<summary>83 lines</summary>

```
30: * @since 1.0
32:public class CharSetUtils {
38:     * <pre>
39:     * CharSetUtils.containsAny(null, *)        = false
40:     * CharSetUtils.containsAny("", *)          = false
41:     * CharSetUtils.containsAny(*, null)        = false
42:     * CharSetUtils.containsAny(*, "")          = false
43:     * CharSetUtils.containsAny("hello", "k-p") = true
44:     * CharSetUtils.containsAny("hello", "a-d") = false
51:     * @since 3.2
53:    public static boolean containsAny(final String str, final String... set) {
70:     * <pre>
71:     * CharSetUtils.count(null, *)        = 0
72:     * CharSetUtils.count("", *)          = 0
73:     * CharSetUtils.count(*, null)        = 0
74:     * CharSetUtils.count(*, "")          = 0
75:     * CharSetUtils.count("hello", "k-p") = 3
76:     * CharSetUtils.count("hello", "a-e") = 1
84:    public static int count(final String str, final String... set) {
113:     * <pre>
114:     * CharSetUtils.delete(null, *)        = null
115:     * CharSetUtils.delete("", *)          = ""
116:     * CharSetUtils.delete(*, null)        = *
117:     * CharSetUtils.delete(*, "")          = *
118:     * CharSetUtils.delete("hello", "hl")  = "eo"
119:     * CharSetUtils.delete("hello", "le")  = "ho"
127:    public static String delete(final String str, final String... set) {
138:     * <pre>
139:     * CharSetUtils.keep(null, *)        = null
140:     * CharSetUtils.keep("", *)          = ""
141:     * CharSetUtils.keep(*, null)        = ""
142:     * CharSetUtils.keep(*, "")          = ""
143:     * CharSetUtils.keep("hello", "hl")  = "hll"
144:     * CharSetUtils.keep("hello", "le")  = "ell"
151:     * @since 2.0
153:    public static String keep(final String str, final String... set) {
187:     * <pre>
188:     * CharSetUtils.squeeze(null, *)        = null
189:     * CharSetUtils.squeeze("", *)          = ""
190:     * CharSetUtils.squeeze(*, null)        = *
191:     * CharSetUtils.squeeze(*, "")          = *
192:     * CharSetUtils.squeeze("hello", "k-p") = "helo"
193:     * CharSetUtils.squeeze("hello", "a-e") = "hello"
201:    public static String squeeze(final String str, final String... set) {
235:     * CharSetUtils instances should NOT be constructed in standard programming.
238:     * <p>This constructor is public to permit tools that require a JavaBean instance
244:    public CharSetUtils() {
/*
 * Licensed to the Apache Software Foundation (ASF) under one
 * or more contributor license agreements.  See the NOTICE file
 * distributed with this work for additional information
 * regarding copyright ownership.  The ASF licenses this file
 * to you under the Apache License, Version 2.0 (the
 * "License"); you may not use this file except in compliance
 * with the License.  You may obtain a copy of the License at
 *
 * https://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing,
 * software distributed under the License is distributed on an
 * "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
 * KIND, either express or implied.  See the License for the
 * specific language governing permissions and limitations
 * under the License.
 */
package org.apache.commons.lang3;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.lang.reflect.Modifier;

import org.junit.jupiter.api.Test;

/**
 * Tests {@link CharSet}.
 */
class CharSetTest extends AbstractLangTest {

    @Test
    void testClass() {
        assertTrue(Modifier.isPublic(CharSet.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSet.class.getModifiers()));
<shellId: 1 completed with exit code 0>
```

</details>


---

<sub>38s</sub>

### `create`

**create a new file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
Created file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java with 12067 characters
```


---

<sub>51s</sub>

### `bash`

**Fix stray lines and run tests**

```
$ cd /workspace; f=src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
python3 - <<'E'
f='/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java'
L=open(f).read().split('\n')
L=[l for l in L if 'substring(0, 1)' not in l]
s='\n'.join(L).replace('assertEquals("hello world".replace("o", "").replace("l", ""), CharSetUtils','assertEquals("he wrd", CharSetUtils')
open(f,'w').write(s)
E
mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -30; cat target/surefire-reports/*CharSetUtilsTest.txt
```

<details>
<summary>9 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 11 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
cat: 'target/surefire-reports/*CharSetUtilsTest.txt': No such file or directory
<shellId: 2 completed with exit code 1>
```

</details>


---

<sub>53s</sub>

### `bash`

**Inspect RAT failure**

`$ cd /workspace; grep -B2 -A2 '^ !' target/rat.txt | head -30; git status --short`

<details>
<summary>18 lines</summary>

```
  AL    .github/workflows/scorecards-analysis.yml
  AL    .github/pull_request_template.md
 !????? .github/agents/tester.agent.md
 !????? .github/agents/reviewer.agent.md
 !????? .github/agents/implementer.agent.md
 !????? .github/agents/explorer.agent.md
 !????? .github/agents/orchestrator.agent.md
 !????? .github/skills/code-review/SKILL.md
 !????? .github/skills/test-writing/SKILL.md
 !????? .github/skills/feature/SKILL.md
 !????? .github/skills/bugfix/SKILL.md
 !????? .github/skills/refactor/SKILL.md
  AL    .github/dependabot.yml
 !????? AGENTS.md
  N     LICENSE.txt
  AL    SECURITY.md
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 3 completed with exit code 0>
```

</details>


---

<sub>54s</sub>

### Copilot

Pre-existing RAT failures unrelated to my file; skip the check.

---

<sub>1m 27s</sub>

### `bash`

**Run test skipping RAT**

`$ cd /workspace; mvn -o -q test -Drat.skip=true -Dcheckstyle.skip -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -30; cat target/surefire-reports/*CharSetUtilsTest.txt`

<details>
<summary>69 lines</summary>

```
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testSqueeze -- Time elapsed: 0.003 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <ab> but was: <abb>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testSqueeze(CharSetUtilsTest.java:207)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testCount:107 expected: <3> but was: <2>
[ERROR]   CharSetUtilsTest.testDelete:134 expected: <ho> but was: <o>
[ERROR]   CharSetUtilsTest.testSqueeze:207 expected: <ab> but was: <abb>
[ERROR] Tests run: 6, Failures: 3, Errors: 0, Skipped: 0
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:3.5.3:test (default-test) on project commons-lang3: There are test failures.
[ERROR] 
[ERROR] See /workspace/target/surefire-reports for the individual test results.
[ERROR] See dump files (if any exist) [date].dump, [date]-jvmRun[N].dump and [date].dumpstream.
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 6, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 0.450 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
org.apache.commons.lang3.CharSetUtilsTest.testCount -- Time elapsed: 0.173 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <3> but was: <2>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount(CharSetUtilsTest.java:107)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

org.apache.commons.lang3.CharSetUtilsTest.testDelete -- Time elapsed: 0.007 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <ho> but was: <o>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testDelete(CharSetUtilsTest.java:134)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

org.apache.commons.lang3.CharSetUtilsTest.testSqueeze -- Time elapsed: 0.003 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <ab> but was: <abb>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testSqueeze(CharSetUtilsTest.java:207)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
<shellId: 4 completed with exit code 0>
```

</details>


---

<sub>1m 31s</sub>

### `bash`

**Show failing lines**

`$ cd /workspace; f=src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java; sed -n '107p;134p;207p' $f`

```
        assertEquals(3, CharSetUtils.count("hello", "", "l", null));
        assertEquals("ho", CharSetUtils.delete("hello", "a-m"));
        assertEquals("ab", CharSetUtils.squeeze("aabb", "a"));
<shellId: 5 completed with exit code 0>
```


---

<sub>2m 2s</sub>

### `bash`

**Fix wrong expectations and rerun**

```
$ cd /workspace; f=src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
sed -i '107s/assertEquals(3,/assertEquals(2,/;134s/"ho"/"o"/;207s/"ab"/"abb"/' $f
mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -30; head -5 target/surefire-reports/*CharSetUtilsTest.txt; git status --short
```

<details>
<summary>34 lines</summary>

```
[ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.279 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testSqueeze -- Time elapsed: 0.020 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <helloo> but was: <hello>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testSqueeze(CharSetUtilsTest.java:217)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testSqueeze:217 expected: <helloo> but was: <hello>
[ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:3.5.3:test (default-test) on project commons-lang3: There are test failures.
[ERROR] 
[ERROR] See /workspace/target/surefire-reports for the individual test results.
[ERROR] See dump files (if any exist) [date].dump, [date]-jvmRun[N].dump and [date].dumpstream.
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.279 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
org.apache.commons.lang3.CharSetUtilsTest.testSqueeze -- Time elapsed: 0.020 s <<< FAILURE!
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 6 completed with exit code 0>
```

</details>


---

<sub>2m 34s</sub>

### `bash`

**Fix and rerun**

```
$ cd /workspace; f=src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
sed -i '217s/"helloo"/"hello"/;218s/assertEquals("hello"/assertEquals("helo"/' $f; sed -n '217,219p' $f
mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | head -8; head -5 target/surefire-reports/*CharSetUtilsTest.txt
```

<details>
<summary>8 lines</summary>

```
        assertEquals("hello", CharSetUtils.squeeze("hellooo", "o"));
        assertEquals("helo", CharSetUtils.squeeze("helllo", "l"));
        assertEquals("hellllo", CharSetUtils.squeeze("hellllo", "o"));
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.379 s -- in org.apache.commons.lang3.CharSetUtilsTest
<shellId: 7 completed with exit code 0>
```

</details>


---

<sub>2m 37s</sub>

### `task` — Failed

**Executing task**

<details>
<summary>Arguments</summary>

```json
{
  "agent_type": "reviewer",
  "description": "Review new CharSetUtilsTest",
  "prompt": "Review the new untracked file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java (tests for org.apache.commons.lang3.CharSetUtils, Apache Commons Lang). Check: every public method covered (containsAny, count, delete, keep, squeeze, constructor), Javadoc examples included, null/empty/range/negation edge cases, exact assertions, conventions (extends AbstractLangTest, package-private, license header, no wildcard imports, unused imports). Read-only; do not edit. Report concrete problems only. Tests already pass (run with: mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false; RAT fails on pre-existing unrelated files)."
}
```

</details>

```
"name": Required
```


---

<sub>2m 40s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

<details>
<summary>224 lines</summary>

```
/*
 * Licensed to the Apache Software Foundation (ASF) under one or more
 * contributor license agreements.  See the NOTICE file distributed with
 * this work for additional information regarding copyright ownership.
 * The ASF licenses this file to You under the Apache License, Version 2.0
 * (the "License"); you may not use this file except in compliance with
 * the License.  You may obtain a copy of the License at
 *
 *      https://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package org.apache.commons.lang3;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.lang.reflect.Constructor;
import java.lang.reflect.Modifier;

import org.junit.jupiter.api.Test;

/**
 * Tests {@link CharSetUtils}.
 */
class CharSetUtilsTest extends AbstractLangTest {

    @Test
    void testConstructor() throws Exception {
        assertTrue(Modifier.isPublic(CharSetUtils.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSetUtils.class.getModifiers()));
        final Constructor<?>[] cons = CharSetUtils.class.getDeclaredConstructors();
        assertEquals(1, cons.length);
        assertTrue(Modifier.isPublic(cons[0].getModifiers()));
        assertTrue(cons[0].newInstance() instanceof CharSetUtils);
    }

    @Test
    void testContainsAny() {
        assertFalse(CharSetUtils.containsAny(null, (String[]) null));
        assertFalse(CharSetUtils.containsAny(null, "hello"));
        assertFalse(CharSetUtils.containsAny("", (String[]) null));
        assertFalse(CharSetUtils.containsAny("", "hello"));
        assertFalse(CharSetUtils.containsAny("hello", (String[]) null));
        assertFalse(CharSetUtils.containsAny("hello"));
        assertFalse(CharSetUtils.containsAny("hello", ""));
        assertFalse(CharSetUtils.containsAny("hello", (String) null));
        assertFalse(CharSetUtils.containsAny("hello", "", null));
        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
        // single characters
        assertTrue(CharSetUtils.containsAny("hello", "h"));
        assertTrue(CharSetUtils.containsAny("hello", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "z"));
        // range boundaries are inclusive
        assertTrue(CharSetUtils.containsAny("hello", "h-h"));
        assertTrue(CharSetUtils.containsAny("hello", "e-h"));
        assertTrue(CharSetUtils.containsAny("hello", "o-z"));
        assertFalse(CharSetUtils.containsAny("hello", "p-z"));
        // negation
        assertTrue(CharSetUtils.containsAny("hello", "^h"));
        assertFalse(CharSetUtils.containsAny("hhh", "^h"));
        assertTrue(CharSetUtils.containsAny("hhhx", "^h"));
        assertFalse(CharSetUtils.containsAny("hello", "^a-z"));
        // multiple sets are combined
        assertTrue(CharSetUtils.containsAny("hello", "x-z", "o"));
        assertTrue(CharSetUtils.containsAny("hello", "", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "x-z", "a"));
        // case sensitive
        assertFalse(CharSetUtils.containsAny("hello", "H"));
    }

    @Test
    void testCount() {
        assertEquals(0, CharSetUtils.count(null, (String[]) null));
        assertEquals(0, CharSetUtils.count(null, "hello"));
        assertEquals(0, CharSetUtils.count("", (String[]) null));
        assertEquals(0, CharSetUtils.count("", "hello"));
        assertEquals(0, CharSetUtils.count("hello", (String[]) null));
        assertEquals(0, CharSetUtils.count("hello"));
        assertEquals(0, CharSetUtils.count("hello", ""));
        assertEquals(0, CharSetUtils.count("hello", (String) null));
        assertEquals(0, CharSetUtils.count("hello", "", null));
        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
        // zero, one and many matches
        assertEquals(0, CharSetUtils.count("hello", "z"));
        assertEquals(1, CharSetUtils.count("hello", "h"));
        assertEquals(2, CharSetUtils.count("hello", "l"));
        assertEquals(5, CharSetUtils.count("hello", "a-z"));
        // every occurrence is counted, including the first and last characters
        assertEquals(2, CharSetUtils.count("abca", "a"));
        assertEquals(1, CharSetUtils.count("x", "x"));
        // negation
        assertEquals(3, CharSetUtils.count("hello", "^l"));
        assertEquals(0, CharSetUtils.count("hello", "^a-z"));
        assertEquals(5, CharSetUtils.count("hello", "^z"));
        // multiple sets are combined
        assertEquals(3, CharSetUtils.count("hello", "h", "l"));
        assertEquals(2, CharSetUtils.count("hello", "", "l", null));
        // case sensitive
        assertEquals(0, CharSetUtils.count("hello", "L"));
    }

    @Test
    void testDelete() {
        assertNull(CharSetUtils.delete(null, (String[]) null));
        assertNull(CharSetUtils.delete(null, "hello"));
        assertEquals("", CharSetUtils.delete("", (String[]) null));
        assertEquals("", CharSetUtils.delete("", "hello"));
        assertEquals("hello", CharSetUtils.delete("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.delete("hello"));
        assertEquals("hello", CharSetUtils.delete("hello", ""));
        assertEquals("hello", CharSetUtils.delete("hello", (String) null));
        assertEquals("hello", CharSetUtils.delete("hello", "", null));
        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));
        // the input is returned unchanged when nothing is deleted
        assertSame("hello", CharSetUtils.delete("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.delete("hello", "z"));
        // everything deleted
        assertEquals("", CharSetUtils.delete("hello", "a-z"));
        assertEquals("", CharSetUtils.delete("h", "h"));
        // first and last characters
        assertEquals("ell", CharSetUtils.delete("hello", "ho"));
        // ranges
        assertEquals("o", CharSetUtils.delete("hello", "a-m"));
        assertEquals("hello", CharSetUtils.delete("hello", "A-Z"));
        // negation
        assertEquals("ll", CharSetUtils.delete("hello", "^l"));
        assertEquals("", CharSetUtils.delete("hello", "^z"));
        assertEquals("hello", CharSetUtils.delete("hello", "^a-z"));
        // multiple sets are combined
        assertEquals("eo", CharSetUtils.delete("hello", "h", "l"));
        assertEquals("he wrd", CharSetUtils.delete("hello world", "o", "l"));
        // a literal dash
        assertEquals("ab", CharSetUtils.delete("a-b", "-"));
        // case sensitive
        assertEquals("Hello", CharSetUtils.delete("Hello", "h"));
        assertEquals("ello", CharSetUtils.delete("Hello", "H"));
    }

    @Test
    void testKeep() {
        assertNull(CharSetUtils.keep(null, (String[]) null));
        assertNull(CharSetUtils.keep(null, "hello"));
        assertEquals("", CharSetUtils.keep("", (String[]) null));
        assertEquals("", CharSetUtils.keep("", "hello"));
        assertEquals("", CharSetUtils.keep("hello", (String[]) null));
        assertEquals("", CharSetUtils.keep("hello"));
        assertEquals("", CharSetUtils.keep("hello", ""));
        assertEquals("", CharSetUtils.keep("hello", (String) null));
        assertEquals("", CharSetUtils.keep("hello", "", null));
        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));
        // nothing matches
        assertEquals("", CharSetUtils.keep("hello", "z"));
        // everything matches
        assertEquals("hello", CharSetUtils.keep("hello", "a-z"));
        assertEquals("h", CharSetUtils.keep("h", "h"));
        // first and last characters
        assertEquals("ho", CharSetUtils.keep("hello", "ho"));
        // ranges
        assertEquals("hel", CharSetUtils.keep("hel", "a-m"));
        assertEquals("hell", CharSetUtils.keep("hello", "a-m"));
        assertEquals("", CharSetUtils.keep("hello", "A-Z"));
        // negation
        assertEquals("heo", CharSetUtils.keep("hello", "^l"));
        assertEquals("hello", CharSetUtils.keep("hello", "^z"));
        assertEquals("", CharSetUtils.keep("hello", "^a-z"));
        assertEquals("hell", CharSetUtils.keep("hello", "^o"));
        // multiple sets are combined
        assertEquals("hll", CharSetUtils.keep("hello", "h", "l"));
        assertEquals("ll", CharSetUtils.keep("hello", "", "l", null));
        // a literal dash
        assertEquals("-", CharSetUtils.keep("a-b", "-"));
        // case sensitive
        assertEquals("H", CharSetUtils.keep("Hello", "H"));
        assertEquals("", CharSetUtils.keep("Hello", "h"));
    }

    @Test
    void testSqueeze() {
        assertNull(CharSetUtils.squeeze(null, (String[]) null));
        assertNull(CharSetUtils.squeeze(null, "hello"));
        assertEquals("", CharSetUtils.squeeze("", (String[]) null));
        assertEquals("", CharSetUtils.squeeze("", "hello"));
        assertEquals("hello", CharSetUtils.squeeze("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.squeeze("hello"));
        assertEquals("hello", CharSetUtils.squeeze("hello", ""));
        assertEquals("hello", CharSetUtils.squeeze("hello", (String) null));
        assertEquals("hello", CharSetUtils.squeeze("hello", "", null));
        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
        // single characters and runs of different lengths
        assertEquals("a", CharSetUtils.squeeze("a", "a"));
        assertEquals("a", CharSetUtils.squeeze("aa", "a"));
        assertEquals("a", CharSetUtils.squeeze("aaaaa", "a"));
        assertEquals("aba", CharSetUtils.squeeze("aabaa", "a"));
        assertEquals("abb", CharSetUtils.squeeze("aabb", "a"));
        assertEquals("aabb", CharSetUtils.squeeze("aabb", "c"));
        // runs at the start and the end
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a-c"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a-b"));
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "c"));
        // only adjacent repeats are squeezed
        assertEquals("abab", CharSetUtils.squeeze("abab", "a-b"));
        assertEquals("aba", CharSetUtils.squeeze("abaa", "a"));
        // characters outside the set are kept
        assertEquals("hello", CharSetUtils.squeeze("hellooo", "o"));
        assertEquals("helo", CharSetUtils.squeeze("helllo", "l"));
        assertEquals("hellllo", CharSetUtils.squeeze("hellllo", "o"));
        // negation
        assertEquals("aabc", CharSetUtils.squeeze("aabbcc", "^a"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "^z"));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "^a-c"));
        // multiple sets are combined
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a", "b"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "", "a-b", null));
        // case sensitive
        assertEquals("aAAa", CharSetUtils.squeeze("aAAa", "a"));
        assertEquals("aAa", CharSetUtils.squeeze("aAAa", "A"));
        // whitespace and a literal dash
        assertEquals("a b", CharSetUtils.squeeze("a   b", " "));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-"));
    }

}
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java`

<details>
<summary>236 lines</summary>

```
/*
 * Licensed to the Apache Software Foundation (ASF) under one or more
 * contributor license agreements.  See the NOTICE file distributed with
 * this work for additional information regarding copyright ownership.
 * The ASF licenses this file to You under the Apache License, Version 2.0
 * (the "License"); you may not use this file except in compliance with
 * the License.  You may obtain a copy of the License at
 *
 *      https://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package org.apache.commons.lang3;

import org.apache.commons.lang3.stream.Streams;

/**
 * Operations on {@link CharSet} instances.
 *
 * <p>This class handles {@code null} input gracefully.
 * An exception will not be thrown for a {@code null} input.
 * Each method documents its behavior in more detail.</p>
 *
 * <p>#ThreadSafe#</p>
 * @see CharSet
 * @since 1.0
 */
public class CharSetUtils {

    /**
     * Takes an argument in set-syntax, see evaluateSet,
     * and identifies whether any of the characters are present in the specified string.
     *
     * <pre>
     * CharSetUtils.containsAny(null, *)        = false
     * CharSetUtils.containsAny("", *)          = false
     * CharSetUtils.containsAny(*, null)        = false
     * CharSetUtils.containsAny(*, "")          = false
     * CharSetUtils.containsAny("hello", "k-p") = true
     * CharSetUtils.containsAny("hello", "a-d") = false
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  String to look for characters in, may be null
     * @param set  String[] set of characters to identify, may be null
     * @return whether or not the characters in the set are in the primary string
     * @since 3.2
     */
    public static boolean containsAny(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return false;
        }
        final CharSet chars = CharSet.getInstance(set);
        for (final char c : str.toCharArray()) {
            if (chars.contains(c)) {
                return true;
            }
        }
        return false;
    }

    /**
     * Takes an argument in set-syntax, see evaluateSet,
     * and returns the number of characters present in the specified string.
     *
     * <pre>
     * CharSetUtils.count(null, *)        = 0
     * CharSetUtils.count("", *)          = 0
     * CharSetUtils.count(*, null)        = 0
     * CharSetUtils.count(*, "")          = 0
     * CharSetUtils.count("hello", "k-p") = 3
     * CharSetUtils.count("hello", "a-e") = 1
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  String to count characters in, may be null
     * @param set  String[] set of characters to count, may be null
     * @return the character count, zero if null string input
     */
    public static int count(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return 0;
        }
        final CharSet chars = CharSet.getInstance(set);
        int count = 0;
        for (final char c : str.toCharArray()) {
            if (chars.contains(c)) {
                count++;
            }
        }
        return count;
    }

    /**
     * Determines whether or not all the Strings in an array are
     * empty or not.
     *
     * @param strings String[] whose elements are being checked for emptiness
     * @return whether or not the String is empty
     */
    private static boolean deepEmpty(final String[] strings) {
        return Streams.of(strings).allMatch(StringUtils::isEmpty);
    }

    /**
     * Takes an argument in set-syntax, see evaluateSet,
     * and deletes any of characters present in the specified string.
     *
     * <pre>
     * CharSetUtils.delete(null, *)        = null
     * CharSetUtils.delete("", *)          = ""
     * CharSetUtils.delete(*, null)        = *
     * CharSetUtils.delete(*, "")          = *
     * CharSetUtils.delete("hello", "hl")  = "eo"
     * CharSetUtils.delete("hello", "le")  = "ho"
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  String to delete characters from, may be null
     * @param set  String[] set of characters to delete, may be null
     * @return the modified String, {@code null} if null string input
     */
    public static String delete(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return str;
        }
        return modify(str, set, false);
    }

    /**
     * Takes an argument in set-syntax, see evaluateSet,
     * and keeps any of characters present in the specified string.
     *
     * <pre>
     * CharSetUtils.keep(null, *)        = null
     * CharSetUtils.keep("", *)          = ""
     * CharSetUtils.keep(*, null)        = ""
     * CharSetUtils.keep(*, "")          = ""
     * CharSetUtils.keep("hello", "hl")  = "hll"
     * CharSetUtils.keep("hello", "le")  = "ell"
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  String to keep characters from, may be null
     * @param set  String[] set of characters to keep, may be null
     * @return the modified String, {@code null} if null string input
     * @since 2.0
     */
    public static String keep(final String str, final String... set) {
        if (str == null) {
            return null;
        }
        if (str.isEmpty() || deepEmpty(set)) {
            return StringUtils.EMPTY;
        }
        return modify(str, set, true);
    }

    /**
     * Implements delete and keep.
     *
     * @param str String to modify characters within
     * @param set String[] set of characters to modify
     * @param expect whether to evaluate on match, or non-match
     * @return the modified String, not null
     */
    private static String modify(final String str, final String[] set, final boolean expect) {
        final CharSet chars = CharSet.getInstance(set);
        final StringBuilder buffer = new StringBuilder(str.length());
        final char[] chrs = str.toCharArray();
        for (final char chr : chrs) {
            if (chars.contains(chr) == expect) {
                buffer.append(chr);
            }
        }
        return buffer.toString();
    }

    /**
     * Squeezes any repetitions of a character that is mentioned in the
     * supplied set.
     *
     * <pre>
     * CharSetUtils.squeeze(null, *)        = null
     * CharSetUtils.squeeze("", *)          = ""
     * CharSetUtils.squeeze(*, null)        = *
     * CharSetUtils.squeeze(*, "")          = *
     * CharSetUtils.squeeze("hello", "k-p") = "helo"
     * CharSetUtils.squeeze("hello", "a-e") = "hello"
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  the string to squeeze, may be null
     * @param set  the character set to use for manipulation, may be null
     * @return the modified String, {@code null} if null string input
     */
    public static String squeeze(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return str;
        }
        final CharSet chars = CharSet.getInstance(set);
        final StringBuilder buffer = new StringBuilder(str.length());
        final char[] chrs = str.toCharArray();
        final int sz = chrs.length;
        char lastChar = chrs[0];
        char ch;
        Character inChars = null;
        Character notInChars = null;
        buffer.append(lastChar);
        for (int i = 1; i < sz; i++) {
            ch = chrs[i];
            if (ch == lastChar) {
                if (inChars != null && ch == inChars) {
                    continue;
                }
                if (notInChars == null || ch != notInChars) {
                    if (chars.contains(ch)) {
                        inChars = ch;
                        continue;
                    }
                    notInChars = ch;
                }
            }
            buffer.append(ch);
            lastChar = ch;
        }
        return buffer.toString();
    }

    /**
     * CharSetUtils instances should NOT be constructed in standard programming.
     * Instead, the class should be used as {@code CharSetUtils.evaluateSet(null);}.
     *
     * <p>This constructor is public to permit tools that require a JavaBean instance
     * to operate.</p>
     *
     * @deprecated TODO Make private in 4.0.
     */
    @Deprecated
    public CharSetUtils() {
    }
}
```

</details>


### `bash`

**Git status and related tests**

`$ cd /workspace && git status --short && ls src/test/java/org/apache/commons/lang3/ | grep -i charset`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
CharsetsTest.java
CharSetTest.java
CharSetUtilsTest.java
<shellId: 8 completed with exit code 0>
```


### Copilot

I found no blocking problems. The file meets the conventions, and I found only three minor issues.

**What I checked against the criteria**
- **Conventions:** The license header is present. The class is package-private and extends `AbstractLangTest`. There are no wildcard imports, and every import is used (`assertEquals`, `assertFalse`, `assertNull`, `assertSame`, `assertTrue`, `Constructor`, `Modifier`, `Test`).
- **Method coverage:** All five public methods have a test (`containsAny`, `count`, `delete`, `keep`, `squeeze`), and so does the constructor. The constructor test uses reflection, so it does not trigger the `@Deprecated` warning.
- **Javadoc examples:** Every example in the Javadoc of the five methods appears in the tests. For `null`, `""` and `(String[]) null`, the `*` cases are covered both ways. The `hello` examples (`k-p`, `a-d`, `a-e`, `hl`, `le`) are all there.
- **Edge cases:** The tests cover null and empty input, empty arrays, and null or empty elements inside the set array. They also cover inclusive range boundaries, `^` negation, combined sets, literal `-`, case sensitivity, and runs at the start and end of the string.
- **Assertion accuracy:** I traced the expected values for `squeeze` (the `inChars` / `notInChars` caching) and for `modify` in `CharSetUtils.java`, and they are correct. The assertions are exact.

**Minor issues**
1. **`CharSetUtilsTest.java`, `testDelete`, the `assertSame("hello", CharSetUtils.delete("hello", (String[]) null))` line (about line 101).**
   - The comment says "the input is returned unchanged when nothing is deleted", but this only exercises the early-return path for a null set, which is already covered by `assertEquals` above it.
   - For `delete("hello", "z")`, `modify` builds a new `String`, so `assertSame` would fail there. The comment is therefore misleading.
   - Suggested fix: reword the comment to say the same instance is returned for a null or empty set, and use a non-interned input such as `new String("hello")` to make `assertSame` meaningful. Alternatively, drop the line. The same check could be added for `squeeze`, which also returns `str` on the early path.
2. **Test depth (optional).** There are no tests for characters outside the Basic Latin range, for a reversed range such as `"z-a"`, or for escaped or literal `^`, such as `"^"` alone or `"a^"`. These are really `CharSet` syntax behaviours, and `CharSetTest` probably covers them, so this is not required.
3. **Style (nit).** `testConstructor` asserts `assertFalse(Modifier.isFinal(...))`. This pins current behaviour that the Javadoc does not promise, so it could break when the constructor is made private in 4.0. Other `*UtilsTest` constructor tests in the project use the same pattern, so this is acceptable.


---

<sub>2m 58s</sub>

### Copilot

Fix the misleading `assertSame` comment.

---

<sub>3m 21s</sub>

### `bash`

**Apply review fix and rerun**

```
$ cd /workspace; python3 - <<'E'
f='src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java'
s=open(f).read()
s=s.replace('''        // the input is returned unchanged when nothing is deleted
        assertSame("hello", CharSetUtils.delete("hello", (String[]) null));
''','''        // the same instance is returned for a null or empty set
        final String input = new String("hello");
        assertSame(input, CharSetUtils.delete(input, (String[]) null));
        assertSame(input, CharSetUtils.delete(input, ""));
''')
open(f,'w').write(s)
E
mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | head -8; sed -n 4p target/surefire-reports/*CharSetUtilsTest.txt
```

```
Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.098 s -- in org.apache.commons.lang3.CharSetUtilsTest
<shellId: 9 completed with exit code 0>
```


---

<sub>3m 25s</sub>

### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`; all 6 tests pass. I didn't touch production code.

- **Coverage:** one test each for `containsAny`, `count`, `delete`, `keep` and `squeeze`, plus a constructor test.
- **Cases:** every Javadoc example is an assertion. I also cover null, empty and null-element set arguments, ranges, negation, multiple sets, a literal `-`, case sensitivity, and runs at the start and end of the string.
- **Convention:** the class extends `AbstractLangTest`, is package-private, and has the license header.
- **Review:** the reviewer agent found no blocking issues. I reworded a misleading `assertSame` comment in `testDelete` and made that check meaningful by using a non-interned string.
- **Verification:** I had to run Maven with `-Drat.skip=true`. The RAT license check fails on the `.github` agent and skill files and `AGENTS.md`, which have no license header. That failure predates my change, so the test run itself doesn't verify RAT approval of the new file. I didn't run the wider `lang3` test package.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
