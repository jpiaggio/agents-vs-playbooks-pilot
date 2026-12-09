# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `68502b63-7754-435a-89c4-298cdaade1fa`  
> - **Started:** 12/9/2026, 7:33:28 PM  
> - **Duration:** 3m 57s  
> - **Exported:** 12/9/2026, 7:37:25 PM  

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

### Copilot

Starting with the explorer to gather the contract of `CharSetUtils`.

---

<sub>5s</sub>

### task (Completed)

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


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharSet.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharSet.java`

<details>
<summary>262 lines</summary>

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

import java.io.Serializable;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.stream.Stream;

/**
 * A set of characters.
 *
 * <p>Instances are immutable, but instances of subclasses may not be.</p>
 *
 * <p>#ThreadSafe#</p>
 * @since 1.0
 */
public class CharSet implements Serializable {

    /**
     * Required for serialization support. Lang version 2.0.
     *
     * @see java.io.Serializable
     */
    private static final long serialVersionUID = 5947847346149275958L;

    /**
     * A CharSet defining no characters.
     * @since 2.0
     */
    public static final CharSet EMPTY = new CharSet((String) null);

    /**
     * A CharSet defining ASCII alphabetic characters "a-zA-Z".
     * @since 2.0
     */
    public static final CharSet ASCII_ALPHA = new CharSet("a-zA-Z");

    /**
     * A CharSet defining ASCII alphabetic characters "a-z".
     * @since 2.0
     */
    public static final CharSet ASCII_ALPHA_LOWER = new CharSet("a-z");

    /**
     * A CharSet defining ASCII alphabetic characters "A-Z".
     * @since 2.0
     */
    public static final CharSet ASCII_ALPHA_UPPER = new CharSet("A-Z");

    /**
     * A CharSet defining ASCII alphabetic characters "0-9".
     * @since 2.0
     */
    public static final CharSet ASCII_NUMERIC = new CharSet("0-9");

    /**
     * A Map of the common cases used in the factory.
     * Subclasses can add more common patterns if desired
     * @since 2.0
     */
    protected static final Map<String, CharSet> COMMON = Collections.synchronizedMap(new HashMap<>());

    static {
        COMMON.put(null, EMPTY);
        COMMON.put(StringUtils.EMPTY, EMPTY);
        COMMON.put("a-zA-Z", ASCII_ALPHA);
        COMMON.put("A-Za-z", ASCII_ALPHA);
        COMMON.put("a-z", ASCII_ALPHA_LOWER);
        COMMON.put("A-Z", ASCII_ALPHA_UPPER);
        COMMON.put("0-9", ASCII_NUMERIC);
    }

    /**
     * Factory method to create a new CharSet using a special syntax.
     *
     * <ul>
     *  <li>{@code null} or empty string ("")
     * - set containing no characters</li>
     *  <li>Single character, such as "a"
     *  - set containing just that character</li>
     *  <li>Multi character, such as "a-e"
     *  - set containing characters from one character to the other</li>
     *  <li>Negated, such as "^a" or "^a-e"
     *  - set containing all characters except those defined</li>
     *  <li>Combinations, such as "abe-g"
     *  - set containing all the characters from the individual sets</li>
     * </ul>
     *
     * <p>The matching order is:</p>
     * <ol>
     *  <li>Negated multi character range, such as "^a-e"
     *  <li>Ordinary multi character range, such as "a-e"
     *  <li>Negated single character, such as "^a"
     *  <li>Ordinary single character, such as "a"
     * </ol>
     *
     * <p>Matching works left to right. Once a match is found the
     * search starts again from the next character.</p>
     *
     * <p>If the same range is defined twice using the same syntax, only
     * one range will be kept.
     * Thus, "a-ca-c" creates only one range of "a-c".</p>
     *
     * <p>If the start and end of a range are in the wrong order,
     * they are reversed. Thus "a-e" is the same as "e-a".
     * As a result, "a-ee-a" would create only one range,
     * as the "a-e" and "e-a" are the same.</p>
     *
     * <p>The set of characters represented is the union of the specified ranges.</p>
     *
     * <p>There are two ways to add a literal negation character ({@code ^}):</p>
     * <ul>
     *     <li>As the last character in a string, e.g. {@code CharSet.getInstance("a-z^")}</li>
     *     <li>As a separate element, e.g. {@code CharSet.getInstance("^", "a-z")}</li>
     * </ul>
     *
     * <p>Examples using the negation character:</p>
     * <pre>
     *     CharSet.getInstance("^a-c").contains('a') = false
     *     CharSet.getInstance("^a-c").contains('d') = true
     *     CharSet.getInstance("^^a-c").contains('a') = true // (only '^' is negated)
     *     CharSet.getInstance("^^a-c").contains('^') = false
     *     CharSet.getInstance("^a-cd-f").contains('d') = true
     *     CharSet.getInstance("a-c^").contains('^') = true
     *     CharSet.getInstance("^", "a-c").contains('^') = true
     * </pre>
     *
     * <p>All CharSet objects returned by this method will be immutable.</p>
     *
     * @param setStrs  Strings to merge into the set, may be null
     * @return a CharSet instance
     * @since 2.4
     */
    public static CharSet getInstance(final String... setStrs) {
        if (setStrs == null) {
            return null;
        }
        if (setStrs.length == 1) {
            final CharSet common = COMMON.get(setStrs[0]);
            if (common != null) {
                return common;
            }
        }
        return new CharSet(setStrs);
    }

    /** The set of CharRange objects. */
    private final Set<CharRange> set = Collections.synchronizedSet(new HashSet<>());

    /**
     * Constructs a new CharSet using the set syntax.
     * Each string is merged in with the set.
     *
     * @param set  Strings to merge into the initial set
     * @throws NullPointerException if set is {@code null}
     */
    protected CharSet(final String... set) {
        Stream.of(set).forEach(this::add);
    }

    /**
     * Add a set definition string to the {@link CharSet}.
     *
     * @param str  set definition string
     */
    protected void add(final String str) {
        if (str == null) {
            return;
        }

        final int len = str.length();
        int pos = 0;
        while (pos < len) {
            final int remainder = len - pos;
            if (remainder >= 4 && str.charAt(pos) == '^' && str.charAt(pos + 2) == '-') {
                // negated range
                set.add(CharRange.isNotIn(str.charAt(pos + 1), str.charAt(pos + 3)));
                pos += 4;
            } else if (remainder >= 3 && str.charAt(pos + 1) == '-') {
                // range
                set.add(CharRange.isIn(str.charAt(pos), str.charAt(pos + 2)));
                pos += 3;
            } else if (remainder >= 2 && str.charAt(pos) == '^') {
                // negated char
                set.add(CharRange.isNot(str.charAt(pos + 1)));
                pos += 2;
            } else {
                // char
                set.add(CharRange.is(str.charAt(pos)));
                pos += 1;
            }
        }
    }

    /**
     * Does the {@link CharSet} contain the specified
     * character {@code ch}.
     *
     * @param ch  the character to check for
     * @return {@code true} if the set contains the characters
     */
    public boolean contains(final char ch) {
        synchronized (set) {
            return set.stream().anyMatch(range -> range.contains(ch));
        }
    }

    // Basics
    /**
     * Compares two {@link CharSet} objects, returning true if they represent
     * exactly the same set of characters defined in the same way.
     *
     * <p>The two sets {@code abc} and {@code a-c} are <em>not</em>
     * equal according to this method.</p>
     *
     * @param obj  the object to compare to
     * @return true if equal
     * @since 2.0
     */
    @Override
    public boolean equals(final Object obj) {
        if (obj == this) {
            return true;
        }
        if (!(obj instanceof CharSet)) {
            return false;
        }
        final CharSet other = (CharSet) obj;
        return set.equals(other.set);
    }

    /**
     * Gets the internal set as an array of CharRange objects.
     *
     * @return an array of immutable CharRange objects
     * @since 2.0
     */
// NOTE: This is no longer public as CharRange is no longer a public class.
//       It may be replaced when CharSet moves to Range.
    /*public*/ CharRange[] getCharRanges() {
        return set.toArray(CharRange.EMPTY_ARRAY);
    }

    /**
     * Gets a hash code compatible with the equals method.
     *
     * @return a suitable hash code
     * @since 2.0
     */
    @Override
    public int hashCode() {
        return 89 + set.hashCode();
    }

    /**
     * Gets a string representation of the set.
     *
     * @return string representation of the set
     */
    @Override
    public String toString() {
        return set.toString();
    }

}
```

</details>


### `glob`

**src/test/java/org/apache/commons/lang3/{CharSetUtilsTest,CharSetTest,AbstractLangTest}.java**

`"src/test/java/org/apache/commons/lang3/{CharSetUtilsTest,CharSetTest,AbstractLangTest}.java"`

```
./src/test/java/org/apache/commons/lang3/AbstractLangTest.java
./src/test/java/org/apache/commons/lang3/CharSetTest.java
```


### `glob`

**\*\*/CharSetUtils\***

`"**/CharSetUtils*"`

```
./src/main/java/org/apache/commons/lang3/CharSetUtils.java
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 1-120)`

<details>
<summary>103 lines</summary>

```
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
    }

    @Test
    void testConstructor_String_combo() {
        CharSet set;
        CharRange[] array;

        set = CharSet.getInstance("abc");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("a-ce-f");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', 'c')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("ae-f");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("e-fa");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("ae-fm-pz");
        array = set.getCharRanges();
        assertEquals(4, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('m', 'p')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('z')));
    }

    @Test
    void testConstructor_String_comboNegated() {
        CharSet set;
        CharRange[] array;

        set = CharSet.getInstance("^abc");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("b^ac");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("db^ac");
        array = set.getCharRanges();
        assertEquals(4, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('d')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("^b^a");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a')));

        set = CharSet.getInstance("b^a-c^z");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('a', 'c')));
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('z')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java`

<details>
<summary>33 lines</summary>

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

import static org.junit.jupiter.api.Assertions.assertTrue;

import org.apache.commons.lang3.builder.ToStringStyle;
import org.junit.jupiter.api.AfterEach;

/**
 * All tests subclass this test.
 */
public class AbstractLangTest {

    /**
     * All tests should leave the {@link ToStringStyle} registry empty.
     */
    @AfterEach
    public void after() {
        assertTrue(ToStringStyle.getRegistry().isEmpty(), "Expected null, actual: " + ToStringStyle.getRegistry());
        // TODO Do more to make sure memory is not retained, maybe like Log4j checks for it.
    }

}
```

</details>


### `grep`

**CharSetUtils**

`"CharSetUtils" (src)`

<details>
<summary>20 matches</summary>

```
/workspace/src/changes/changes.xml
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java
/workspace/src/main/java/org/apache/commons/lang3/package-info.java
/workspace/src/site/xdoc/upgradeto2_0.xml
/workspace/src/site/resources/release-notes/RELEASE-NOTES-2.0.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.1.txt
/workspace/src/site/xdoc/article2_4.xml
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.0.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.5.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.4.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.6.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.7.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.2.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.1.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.9.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.1.txt
/workspace/src/site/resources/lang2-lang3-clirr-report.html
```

</details>


### `grep`

**void test|@Test|@SuppressWarnings|assertThrows|assertSame|assertNull**

`"void test|@Test|@SuppressWarnings|assertThrows|assertSame|assertNull" (src/test/java/org/apache/commons/lang3/CharSetTest.java)`

<details>
<summary>42 matches</summary>

```
[grep content: 40 matches across 1 file(s) under /workspace/src/test/java/org/apache/commons/lang3; delimited groups]

CharSetTest.java (40 match(es)):
  24: import static org.junit.jupiter.api.Assertions.assertNull;
  25: import static org.junit.jupiter.api.Assertions.assertSame;
  37:     @Test
  38:     void testClass() {
  43:     @Test
  44:     void testConstructor_String_combo() {
  82:     @Test
  83:     void testConstructor_String_comboNegated() {
  123:     @Test
  124:     void testConstructor_String_oddCombinations() {
  172:     @Test
  173:     void testConstructor_String_oddDash() {
  220:     @Test
  221:     void testConstructor_String_oddNegate() {
  280:     @Test
  281:     void testConstructor_String_simple() {
  320:     @Test
  321:     void testContains_Char() {
  363:     @Test
  364:     void testEquals_Object() {
  390:     @Test
  391:     void testGetInstance() {
  392:         assertSame(CharSet.EMPTY, CharSet.getInstance((String) null));
  393:         assertSame(CharSet.EMPTY, CharSet.getInstance(""));
  394:         assertSame(CharSet.ASCII_ALPHA, CharSet.getInstance("a-zA-Z"));
  395:         assertSame(CharSet.ASCII_ALPHA, CharSet.getInstance("A-Za-z"));
  396:         assertSame(CharSet.ASCII_ALPHA_LOWER, CharSet.getInstance("a-z"));
  397:         assertSame(CharSet.ASCII_ALPHA_UPPER, CharSet.getInstance("A-Z"));
  398:         assertSame(CharSet.ASCII_NUMERIC, CharSet.getInstance("0-9"));
  401:     @Test
  402:     void testGetInstance_Stringarray() {
  403:         assertNull(CharSet.getInstance((String[]) null));
  409:     @Test
  410:     void testHashCode() {
  426:     @Test
  427:     void testJavadocExamples() {
  437:     @Test
  438:     void testSerialization() {
  447:     @Test
  448:     void testStatics() {
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 270-340)`

<details>
<summary>59 lines</summary>

```
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('c', '^'))); // "^c-^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('d'))); // "d"

        set = CharSet.getInstance("^^-");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('^'))); // "^^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('-'))); // "-"
    }

    @Test
    void testConstructor_String_simple() {
        CharSet set;
        CharRange[] array;

        set = CharSet.getInstance((String) null);
        array = set.getCharRanges();
        assertEquals("[]", set.toString());
        assertEquals(0, array.length);

        set = CharSet.getInstance("");
        array = set.getCharRanges();
        assertEquals("[]", set.toString());
        assertEquals(0, array.length);

        set = CharSet.getInstance("a");
        array = set.getCharRanges();
        assertEquals("[a]", set.toString());
        assertEquals(1, array.length);
        assertEquals("a", array[0].toString());

        set = CharSet.getInstance("^a");
        array = set.getCharRanges();
        assertEquals("[^a]", set.toString());
        assertEquals(1, array.length);
        assertEquals("^a", array[0].toString());

        set = CharSet.getInstance("a-e");
        array = set.getCharRanges();
        assertEquals("[a-e]", set.toString());
        assertEquals(1, array.length);
        assertEquals("a-e", array[0].toString());

        set = CharSet.getInstance("^a-e");
        array = set.getCharRanges();
        assertEquals("[^a-e]", set.toString());
        assertEquals(1, array.length);
        assertEquals("^a-e", array[0].toString());
    }

    @Test
    void testContains_Char() {
        final CharSet btod = CharSet.getInstance("b-d");
        final CharSet dtob = CharSet.getInstance("d-b");
        final CharSet bcd = CharSet.getInstance("bcd");
        final CharSet bd = CharSet.getInstance("bd");
        final CharSet notbtod = CharSet.getInstance("^b-d");

        assertFalse(btod.contains('a'));
        assertTrue(btod.contains('b'));
        assertTrue(btod.contains('c'));
        assertTrue(btod.contains('d'));
        assertFalse(btod.contains('e'));

        assertFalse(bcd.contains('a'));
        assertTrue(bcd.contains('b'));
        assertTrue(bcd.contains('c'));
        assertTrue(bcd.contains('d'));
        assertFalse(bcd.contains('e'));

        assertFalse(bd.contains('a'));
```

</details>


### Copilot

**Result: `CharSetUtilsTest.java` does not exist.** A glob for `**/CharSetUtils*` returns only `src/main/java/org/apache/commons/lang3/CharSetUtils.java`. A grep for "CharSetUtils" under `src/` finds no test file. The only hits are main code, `package-info.java`, `changes.xml` and site docs.

## CharSetUtils (`src/main/java/org/apache/commons/lang3/CharSetUtils.java`)

The class is `public class CharSetUtils`. Its Javadoc says: "This class handles `null` input gracefully. An exception will not be thrown for a `null` input."

### Public API

All methods are static and take `String str, String... set`. The `set` argument uses `CharSet.getInstance(String...)` syntax.

| Method | Lines | Return | `@since` |
|---|---|---|---|
| `containsAny(final String str, final String... set)` | ~44 | `boolean` | 3.2 |
| `count(final String str, final String... set)` | ~72 | `int` | – |
| `delete(final String str, final String... set)` | ~112 | `String` | – |
| `keep(final String str, final String... set)` | ~139 | `String` | 2.0 |
| `squeeze(final String str, final String... set)` | ~187 | `String` | – |
| `@Deprecated public CharSetUtils()` | ~225 | – | – |

- The constructor is public so JavaBean-style tools can instantiate the class, and is deprecated with "TODO Make private in 4.0".
- The private helpers are `deepEmpty(String[])` and `modify(String, String[], boolean)`.
- `deepEmpty` is `Streams.of(strings).allMatch(StringUtils::isEmpty)`. It is true for a null array, an empty array, or an array whose elements are all null or empty.
- `modify` is shared by `delete` (expect=false) and `keep` (expect=true).

### Javadoc contract

Behaviour from the `<pre>` blocks, where `*` means any value:

- **`containsAny`**
  - `(null, *)`, `("", *)`, `(*, null)` and `(*, "")` return `false`.
  - `("hello","k-p")` returns `true`.
  - `("hello","a-d")` returns `false`.
- **`count`**
  - `(null, *)`, `("", *)`, `(*, null)` and `(*, "")` return `0`.
  - `("hello","k-p")` returns `3`.
  - `("hello","a-e")` returns `1`.
- **`delete`**
  - `(null, *)` returns `null`.
  - `("", *)` returns `""`.
  - `(*, null)` and `(*, "")` return `*`, meaning `str` unchanged.
  - `("hello","hl")` returns `"eo"`.
  - `("hello","le")` returns `"ho"`.
- **`keep`**
  - `(null, *)` returns `null`.
  - `("", *)` returns `""`.
  - `(*, null)` and `(*, "")` return `""`. This is the opposite of `delete`.
  - `("hello","hl")` returns `"hll"`.
  - `("hello","le")` returns `"ell"`.
- **`squeeze`**
  - `(null, *)` returns `null`.
  - `("", *)` returns `""`.
  - `(*, null)` and `(*, "")` return `*`.
  - `("hello","k-p")` returns `"helo"`.
  - `("hello","a-e")` returns `"hello"`.

The Javadoc declares no `@throws` on any method. A null `set` array is handled through `deepEmpty`, and a null `str` is handled up front.

Points the Javadoc doesn't state:

- A varargs call such as `delete("x", (String[]) null)` is the null-array case.
- `delete("x", (String) null)` gives an array containing one null element. That is also treated as empty.
- Multiple set strings are merged into a union by `CharSet.getInstance(set)`.
- `squeeze` only collapses runs of a character that is in the set. A character not in the set is left alone, which is why `"hello"` with `"a-e"` is unchanged.

## CharSet (`src/main/java/org/apache/commons/lang3/CharSet.java`)

The class is `public class CharSet implements Serializable`. Its instances are immutable.

### Public API

- `static CharSet getInstance(String... setStrs)`, `@since 2.4`
  - A null array returns `null`.
  - A single-element array can return a cached common instance.
  - Otherwise it returns a new `CharSet`.
- `boolean contains(char ch)`
- `boolean equals(Object)`, `int hashCode()`, `String toString()`
  - `toString` has the form `"[a-e]"`.
  - `equals` compares how the set was defined, so "abc" is not equal to "a-c".
- Constants: `EMPTY`, `ASCII_ALPHA` ("a-zA-Z"), `ASCII_ALPHA_LOWER`, `ASCII_ALPHA_UPPER`, `ASCII_NUMERIC`.
- Protected members: `COMMON`, `CharSet(String...)` (throws NPE if the array is null), and `add(String)`.
- `getCharRanges()` is package-private, so it is testable from the same package.

### Set syntax

- `null` or `""` gives an empty set.
- A single character, such as `"a"`.
- A range, such as `"a-e"`. A reversed range such as `"e-a"` is equivalent to `"a-e"`.
- A negated character or range, such as `"^a"` or `"^a-e"`. A negation means "all characters except".
- Combinations, such as `"abe-g"`. The result is the union of the parts.
- The parse order is: negated range, then range, then negated char, then char. It runs left to right.
- A literal `^` can be written as the last character (`"a-z^"`) or as a separate varargs element (`getInstance("^", "a-z")`).
- `"^^a-c"` means "not `^`" plus `a-c`.
- Duplicate definitions collapse into one.

`CharSet.add` in the code has the same parse order.

## Test conventions

`CharSetTest.java` is at `src/test/java/org/apache/commons/lang3/CharSetTest.java`. `AbstractLangTest.java` is in the same directory.

- **License header:** the standard ASF block comment, then `package org.apache.commons.lang3;`.
  - `AbstractLangTest` uses the same wording as `CharSetUtils.java`: "Licensed to the Apache Software Foundation (ASF) under one or more contributor license agreements…" with a `*      https://www.apache.org/licenses/LICENSE-2.0` line.
  - `CharSetTest` uses a re-wrapped variant of the same text, with the URL unindented.
  - A new test file can use the `AbstractLangTest` / `CharSetUtils.java` wording.
- **Imports:** static imports first, in alphabetical order, from `org.junit.jupiter.api.Assertions.*`.
  - `CharSetTest` uses `assertEquals`, `assertFalse`, `assertNotEquals`, `assertNull`, `assertSame` and `assertTrue`, one import per line with no wildcards.
  - Then a blank line, then `java.lang.reflect.Modifier`, then a blank line, then `org.junit.jupiter.api.Test`.
- **Class layout:**
  - There is a one-line Javadoc, `/** Tests {@link CharSet}. */`.
  - The class declaration is `class CharSetTest extends AbstractLangTest`. It is package-private with no `public`, and extends `AbstractLangTest`.
  - Tests are JUnit 5 `@Test void testXxx()` methods. They are package-private, have no `public`, and use 4-space indentation.
  - Method names follow `testMethod_ArgType` or `testMethod_Variation`, for example `testContains_Char`, `testGetInstance_Stringarray` and `testConstructor_String_oddNegate`.
  - The tests are in rough alphabetical order. `testClass` comes first, and `testJavadocExamples` checks the Javadoc examples.
  - Locals are declared `final` where they aren't reassigned.
  - Null varargs are cast explicitly: `CharSet.getInstance((String) null)` and `CharSet.getInstance((String[]) null)`.
- **`AbstractLangTest`:** it is `public class AbstractLangTest`, with an `@AfterEach public void after()`. That method asserts `ToStringStyle.getRegistry().isEmpty()`. Every test class is expected to extend it.
- **Assertions:** plain JUnit 5 `Assertions`, with expected value first and no custom messages. `assertThrows` is not used in `CharSetTest`, but would fit any exception test.

The unit test method names `CharSetTest` uses that map onto CharSetUtils are `testGetInstance*`, `testContains_Char` and `testJavadocExamples`. No test exercises `CharSetUtils` directly.


---

<sub>39s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java (lines 17-260)`

<details>
<summary>220 lines</summary>

```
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


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java`

<details>
<summary>33 lines</summary>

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

import static org.junit.jupiter.api.Assertions.assertTrue;

import org.apache.commons.lang3.builder.ToStringStyle;
import org.junit.jupiter.api.AfterEach;

/**
 * All tests subclass this test.
 */
public class AbstractLangTest {

    /**
     * All tests should leave the {@link ToStringStyle} registry empty.
     */
    @AfterEach
    public void after() {
        assertTrue(ToStringStyle.getRegistry().isEmpty(), "Expected null, actual: " + ToStringStyle.getRegistry());
        // TODO Do more to make sure memory is not retained, maybe like Log4j checks for it.
    }

}
```

</details>


### `bash`

**Check existing test file and style**

`$ ls /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java; sed -n 17,60p /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java`

<details>
<summary>37 lines</summary>

```
ls: cannot access '/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java': No such file or directory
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
    }

    @Test
    void testConstructor_String_combo() {
        CharSet set;
        CharRange[] array;

        set = CharSet.getInstance("abc");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("a-ce-f");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', 'c')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));
<shellId: 0 completed with exit code 0>
```

</details>


### `create`

**create a new file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
Created file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java with 19042 characters
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**Run CharSetUtilsTest**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>&1 | tail -60; ls target/surefire-reports | grep CharSetUtils`

<details>
<summary>59 lines</summary>

```
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testKeep_negation -- Time elapsed: 0.002 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <llo> but was: <hllo>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testKeep_negation(CharSetUtilsTest.java:346)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testSqueeze_literalCaret -- Time elapsed: 0.001 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <a^b^> but was: <a^bb^>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testSqueeze_literalCaret(CharSetUtilsTest.java:410)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testCount_multipleSets -- Time elapsed: 0.001 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <4> but was: <3>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount_multipleSets(CharSetUtilsTest.java:176)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testCount_combined:154 expected: <3> but was: <5>
[ERROR]   CharSetUtilsTest.testCount_multipleSets:176 expected: <4> but was: <3>
[ERROR]   CharSetUtilsTest.testCount_negation:183 expected: <4> but was: <3>
[ERROR]   CharSetUtilsTest.testDelete_negation:265 expected: <he> but was: <e>
[ERROR]   CharSetUtilsTest.testKeep_negation:346 expected: <llo> but was: <hllo>
[ERROR]   CharSetUtilsTest.testSqueeze_literalCaret:410 expected: <a^b^> but was: <a^bb^>
[ERROR] Tests run: 45, Failures: 6, Errors: 0, Skipped: 0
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
org.apache.commons.lang3.CharSetUtilsTest.txt
TEST-org.apache.commons.lang3.CharSetUtilsTest.xml
<shellId: 1 completed with exit code 0>
```

</details>


### `bash`

**Show failing lines**

`$ cd /workspace && f=src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java; sed -n '183p;410p' $f`

```
        assertEquals(4, CharSetUtils.count("hello", "^l"));
        assertEquals("a^b^", CharSetUtils.squeeze("aa^^bb^^", "a^"));
<shellId: 2 completed with exit code 0>
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**Rerun tests**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>&1 | tail -30; grep -h "Tests run" target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt`

<details>
<summary>30 lines</summary>

```
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testCount_multipleSets -- Time elapsed: 0.002 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <3> but was: <2>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount_multipleSets(CharSetUtilsTest.java:177)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testCount_multipleSets:177 expected: <3> but was: <2>
[ERROR]   CharSetUtilsTest.testDelete_negation:266 expected: <heo> but was: <he>
[ERROR]   CharSetUtilsTest.testKeep_negation:347 expected: <ll> but was: <llo>
[ERROR] Tests run: 45, Failures: 3, Errors: 0, Skipped: 0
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
Tests run: 45, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 0.347 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
<shellId: 3 completed with exit code 0>
```

</details>


### `grep`

**negat|\\^**

`"negat|\^" (src/main/java/org/apache/commons/lang3/CharSet.java)`

<details>
<summary>15 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:101:     *  <li>Negated, such as "^a" or "^a-e"
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:109:     *  <li>Negated multi character range, such as "^a-e"
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:111:     *  <li>Negated single character, such as "^a"
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:129:     * <p>There are two ways to add a literal negation character ({@code ^}):</p>
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:131:     *     <li>As the last character in a string, e.g. {@code CharSet.getInstance("a-z^")}</li>
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:132:     *     <li>As a separate element, e.g. {@code CharSet.getInstance("^", "a-z")}</li>
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:135:     * <p>Examples using the negation character:</p>
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:137:     *     CharSet.getInstance("^a-c").contains('a') = false
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:138:     *     CharSet.getInstance("^a-c").contains('d') = true
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:139:     *     CharSet.getInstance("^^a-c").contains('a') = true // (only '^' is negated)
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:140:     *     CharSet.getInstance("^^a-c").contains('^') = false
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:141:     *     CharSet.getInstance("^a-cd-f").contains('d') = true
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:142:     *     CharSet.getInstance("a-c^").contains('^') = true
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:143:     *     CharSet.getInstance("^", "a-c").contains('^') = true
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:193:            if (remainder >= 4 && str.charAt(pos) == '^' && str.charAt(pos + 2) == '-') {
```

</details>


### Copilot

Negation applies only to the first element ("^a-cd-f" contains 'd'), which matches the Javadoc. I'll fix my three wrong expectations.

### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**Rerun tests**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>&1 | tail -30; grep -h "Tests run" target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt`

<details>
<summary>29 lines</summary>

```
[ERROR] Tests run: 45, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.172 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testCount_multipleSets -- Time elapsed: 0.010 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <3> but was: <2>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount_multipleSets(CharSetUtilsTest.java:178)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testCount_multipleSets:178 expected: <3> but was: <2>
[ERROR] Tests run: 45, Failures: 1, Errors: 0, Skipped: 0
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
Tests run: 45, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.172 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
<shellId: 4 completed with exit code 0>
```

</details>


### Copilot

My mistake again: `count("hello","","l",null)` is 2, since "hello" has two l's.

### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**Rerun tests and checkstyle**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>&1 | tail -30; grep -h "Tests run" target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt; echo ---; mvn -o -q checkstyle:check -Drat.skip 2>&1 | tail -20; echo checkstyle-exit=$?`

<details>
<summary>14 lines</summary>

```
Tests run: 45, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.135 s -- in org.apache.commons.lang3.CharSetUtilsTest
---
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-checkstyle-plugin:3.6.0:check (default-cli) on project commons-lang3: Execution default-cli of goal org.apache.maven.plugins:maven-checkstyle-plugin:3.6.0:check failed: Plugin org.apache.maven.plugins:maven-checkstyle-plugin:3.6.0 or one of its dependencies could not be resolved:
[ERROR] 	Cannot access central (https://repo.maven.apache.org/maven2) in offline mode and the artifact com.puppycrawl.tools:checkstyle:jar:10.25.0 has not been downloaded from it before.
[ERROR] 
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/PluginResolutionException
checkstyle-exit=0
<shellId: 5 completed with exit code 0>
```

</details>


### `grep`

**\\.replace\\(|\\.concat\\(**

`"\.replace\(|\.concat\(" (src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java)`

```
No matches found.
```


### `bash`

**Confirm only test file added**

`$ cd /workspace && git status --short`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 6 completed with exit code 0>
```


### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 45 tests. All 45 pass, and I changed no production code. Checkstyle could not run, so the style checks are unverified.

**Command run:** `mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip`

**Result:** Surefire reports `Tests run: 45, Failures: 0, Errors: 0, Skipped: 0`. `git status` shows only the new test file.

**Checkstyle:** `mvn -o checkstyle:check` failed because `com.puppycrawl.tools:checkstyle:10.25.0` isn't in the offline repository. I followed the requested conventions by hand: license header, package-private class extending `AbstractLangTest`, one-line Javadoc, one static import per line, `final` locals, and explicit `(String)` / `(String[])` casts for null varargs.

**Coverage:**
- **Constructor:** `testConstructor` checks the class is public and non-final, has exactly one declared constructor, that it is public, and that it can be instantiated (with `@SuppressWarnings("deprecation")`).
- **Methods:** `containsAny`, `count`, `delete`, `keep` and `squeeze` each have a base test and a set of themed tests. The base test covers null, empty, null set array, empty set array, null element and empty-string set. The themed tests cover:
  - the Javadoc examples;
  - ranges, including reversed ones;
  - negation;
  - combined syntax such as `"a-cx"`;
  - multiple set arguments, including null and empty elements mixed in;
  - a literal `^` as the last character or as a separate argument;
  - special characters (space, `.`, `-`, `é`);
  - all-match and no-match cases;
  - squeeze of runs such as `"aabbcc"` with `"a-b"`, and squeeze with negation.
- **Null and empty `str`:** `keep` with a null or empty set returns `""`, `delete` and `squeeze` return `str` unchanged, and all three return `null` for a null `str` and `""` for `""`.

**Corrections along the way:** The first runs had 6, then 3, then 1 failing tests. In every case my hand-computed expectation was wrong, not the code, and I fixed it. I checked each against the `CharSet` Javadoc.

**Negation behaviour to know about:** Negation applies only to the first element of a set string. So `"^a-ho"` means "not a–h, plus 'o'". `delete("hello", "^a-ho")` is therefore `"he"` and `keep("hello", "^a-ho")` is `"llo"`. This matches the `CharSet` Javadoc example `"^a-cd-f".contains('d') = true`, and I put a comment in the tests explaining it.


---

<sub>3m 37s</sub>

### task (Completed)

### `bash`

**Git status**

`$ cd /workspace && git status --short && git diff --stat && wc -l src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
453 src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 7 completed with exit code 0>
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

<details>
<summary>403 lines</summary>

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
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.lang.reflect.Constructor;
import java.lang.reflect.Modifier;

import org.junit.jupiter.api.Test;

/** Tests {@link CharSetUtils}. */
class CharSetUtilsTest extends AbstractLangTest {

    @Test
    @SuppressWarnings("deprecation")
    void testConstructor() {
        assertNotNull(new CharSetUtils());
        final Constructor<?>[] cons = CharSetUtils.class.getDeclaredConstructors();
        assertEquals(1, cons.length);
        assertTrue(Modifier.isPublic(cons[0].getModifiers()));
        assertTrue(Modifier.isPublic(CharSetUtils.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSetUtils.class.getModifiers()));
    }

    @Test
    void testContainsAny() {
        assertFalse(CharSetUtils.containsAny(null, (String[]) null));
        assertFalse(CharSetUtils.containsAny(null, (String) null));
        assertFalse(CharSetUtils.containsAny(null));
        assertFalse(CharSetUtils.containsAny(null, "a-z"));
        assertFalse(CharSetUtils.containsAny("", (String[]) null));
        assertFalse(CharSetUtils.containsAny(""));
        assertFalse(CharSetUtils.containsAny("", "a-z"));
        assertFalse(CharSetUtils.containsAny("hello", (String[]) null));
        assertFalse(CharSetUtils.containsAny("hello", (String) null));
        assertFalse(CharSetUtils.containsAny("hello"));
        assertFalse(CharSetUtils.containsAny("hello", ""));
        assertFalse(CharSetUtils.containsAny("hello", "", ""));
        assertFalse(CharSetUtils.containsAny("hello", null, ""));
    }

    @Test
    void testContainsAny_combined() {
        assertTrue(CharSetUtils.containsAny("hello", "a-cx", "o"));
        assertTrue(CharSetUtils.containsAny("xyz", "a-cx"));
        assertTrue(CharSetUtils.containsAny("zzb", "a-cx"));
        assertFalse(CharSetUtils.containsAny("hello", "a-cx"));
        assertTrue(CharSetUtils.containsAny("hello", "", "l"));
        assertTrue(CharSetUtils.containsAny("hello", null, "l"));
    }

    @Test
    void testContainsAny_examples() {
        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
    }

    @Test
    void testContainsAny_literalCaret() {
        assertTrue(CharSetUtils.containsAny("a^b", "a^"));
        assertTrue(CharSetUtils.containsAny("x^y", "a^"));
        assertFalse(CharSetUtils.containsAny("xyz", "a^"));
        assertTrue(CharSetUtils.containsAny("x^y", "^"));
        assertFalse(CharSetUtils.containsAny("xyz", "^"));
        assertTrue(CharSetUtils.containsAny("x^y", "a", "^"));
        assertFalse(CharSetUtils.containsAny("xyz", "a", "^"));
    }

    @Test
    void testContainsAny_multipleSets() {
        assertTrue(CharSetUtils.containsAny("hello", "a-d", "o"));
        assertTrue(CharSetUtils.containsAny("hello", "a-d", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d", "x-z"));
    }

    @Test
    void testContainsAny_negation() {
        assertTrue(CharSetUtils.containsAny("hello", "^a"));
        assertFalse(CharSetUtils.containsAny("aaa", "^a"));
        assertTrue(CharSetUtils.containsAny("abcf", "^a-e"));
        assertFalse(CharSetUtils.containsAny("abcde", "^a-e"));
    }

    @Test
    void testContainsAny_ranges() {
        assertTrue(CharSetUtils.containsAny("hello", "a-e"));
        assertTrue(CharSetUtils.containsAny("hello", "e-a"));
        assertFalse(CharSetUtils.containsAny("hello", "x-z"));
        assertFalse(CharSetUtils.containsAny("hello", "z-x"));
        assertTrue(CharSetUtils.containsAny("hello", "h-h"));
        assertTrue(CharSetUtils.containsAny("hello", "a-z"));
    }

    @Test
    void testContainsAny_specialChars() {
        assertTrue(CharSetUtils.containsAny("a b", " "));
        assertFalse(CharSetUtils.containsAny("ab", " "));
        assertTrue(CharSetUtils.containsAny("a.b", "."));
        assertFalse(CharSetUtils.containsAny("ab", "."));
        assertTrue(CharSetUtils.containsAny("a-b", "a-"));
        assertTrue(CharSetUtils.containsAny("x-y", "a-"));
        assertFalse(CharSetUtils.containsAny("xyz", "a-"));
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "\u00e0-\u00ff"));
        assertFalse(CharSetUtils.containsAny("cafe", "\u00e0-\u00ff"));
    }

    @Test
    void testCount() {
        assertEquals(0, CharSetUtils.count(null, (String[]) null));
        assertEquals(0, CharSetUtils.count(null, (String) null));
        assertEquals(0, CharSetUtils.count(null));
        assertEquals(0, CharSetUtils.count(null, "a-z"));
        assertEquals(0, CharSetUtils.count("", (String[]) null));
        assertEquals(0, CharSetUtils.count(""));
        assertEquals(0, CharSetUtils.count("", "a-z"));
        assertEquals(0, CharSetUtils.count("hello", (String[]) null));
        assertEquals(0, CharSetUtils.count("hello", (String) null));
        assertEquals(0, CharSetUtils.count("hello"));
        assertEquals(0, CharSetUtils.count("hello", ""));
        assertEquals(0, CharSetUtils.count("hello", "", ""));
        assertEquals(0, CharSetUtils.count("hello", null, ""));
    }

    @Test
    void testCount_allAndNoMatch() {
        assertEquals(5, CharSetUtils.count("hello", "a-z"));
        assertEquals(5, CharSetUtils.count("hello", "helo"));
        assertEquals(0, CharSetUtils.count("hello", "x-z"));
        assertEquals(0, CharSetUtils.count("hello", "A-Z"));
        assertEquals(4, CharSetUtils.count("aaaa", "a"));
    }

    @Test
    void testCount_combined() {
        assertEquals(5, CharSetUtils.count("abcxxyz", "a-cx"));
        assertEquals(5, CharSetUtils.count("axbxc", "a-cx", "q"));
        assertEquals(0, CharSetUtils.count("hello", "a-cx"));
    }

    @Test
    void testCount_examples() {
        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
    }

    @Test
    void testCount_literalCaret() {
        assertEquals(2, CharSetUtils.count("a^b^", "^"));
        assertEquals(3, CharSetUtils.count("a^b^", "a^"));
        assertEquals(3, CharSetUtils.count("a^b^", "a", "^"));
        assertEquals(0, CharSetUtils.count("xyz", "^"));
    }

    @Test
    void testCount_multipleSets() {
        assertEquals(3, CharSetUtils.count("hello", "h", "l"));
        assertEquals(3, CharSetUtils.count("hello", "a-e", "l-m"));
        assertEquals(2, CharSetUtils.count("hello", "l", "l", "l"));
        assertEquals(2, CharSetUtils.count("hello", "", "l", null));
    }

    @Test
    void testCount_negation() {
        assertEquals(3, CharSetUtils.count("hello", "^l"));
        assertEquals(0, CharSetUtils.count("llll", "^l"));
        assertEquals(4, CharSetUtils.count("hello", "^a-g"));
        assertEquals(1, CharSetUtils.count("hello", "^h-z"));
        assertEquals(5, CharSetUtils.count("hello", "^a"));
    }

    @Test
    void testCount_ranges() {
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
        assertEquals(1, CharSetUtils.count("hello", "e-a"));
        assertEquals(3, CharSetUtils.count("hello", "p-k"));
        assertEquals(2, CharSetUtils.count("hello", "l-l"));
    }

    @Test
    void testCount_specialChars() {
        assertEquals(2, CharSetUtils.count("a b c", " "));
        assertEquals(3, CharSetUtils.count("a.b.c.", "."));
        assertEquals(2, CharSetUtils.count("a-b-c", "-"));
        assertEquals(3, CharSetUtils.count("a-b-c", "a-"));
        assertEquals(1, CharSetUtils.count("caf\u00e9", "\u00e0-\u00ff"));
    }

    @Test
    void testDelete() {
        assertNull(CharSetUtils.delete(null, (String[]) null));
        assertNull(CharSetUtils.delete(null, (String) null));
        assertNull(CharSetUtils.delete(null));
        assertNull(CharSetUtils.delete(null, "a-z"));
        assertEquals("", CharSetUtils.delete("", (String[]) null));
        assertEquals("", CharSetUtils.delete(""));
        assertEquals("", CharSetUtils.delete("", "a-z"));
        assertEquals("hello", CharSetUtils.delete("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.delete("hello", (String) null));
        assertEquals("hello", CharSetUtils.delete("hello"));
        assertEquals("hello", CharSetUtils.delete("hello", ""));
        assertEquals("hello", CharSetUtils.delete("hello", "", ""));
        assertEquals("hello", CharSetUtils.delete("hello", null, ""));
    }

    @Test
    void testDelete_allAndNoMatch() {
        assertEquals("", CharSetUtils.delete("hello", "a-z"));
        assertEquals("", CharSetUtils.delete("hello", "helo"));
        assertEquals("hello", CharSetUtils.delete("hello", "x-z"));
        assertEquals("hello", CharSetUtils.delete("hello", "A-Z"));
        assertEquals("", CharSetUtils.delete("aaaa", "a"));
    }

    @Test
    void testDelete_combined() {
        assertEquals("hello", CharSetUtils.delete("abcxhello", "a-cx"));
        assertEquals("yz", CharSetUtils.delete("axbycz", "a-cx"));
    }

    @Test
    void testDelete_examples() {
        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));
    }

    @Test
    void testDelete_literalCaret() {
        assertEquals("b", CharSetUtils.delete("a^b^", "a^"));
        assertEquals("ab", CharSetUtils.delete("a^b^", "^"));
        assertEquals("b", CharSetUtils.delete("a^b^", "a", "^"));
        assertEquals("xyz", CharSetUtils.delete("xyz", "^"));
    }

    @Test
    void testDelete_multipleSets() {
        assertEquals("eo", CharSetUtils.delete("hello", "h", "l"));
        assertEquals("o", CharSetUtils.delete("hello", "a-f", "h", "l"));
        assertEquals("eo", CharSetUtils.delete("hello", "", "h", null, "l"));
    }

    @Test
    void testDelete_negation() {
        assertEquals("ll", CharSetUtils.delete("hello", "^l"));
        assertEquals("", CharSetUtils.delete("hello", "^a"));
        assertEquals("hello", CharSetUtils.delete("hello", "^a-z"));
        assertEquals("e", CharSetUtils.delete("hello", "^a-f"));
        // negation applies only to the first range "a-h"; 'o' is a separate, non-negated member
        assertEquals("he", CharSetUtils.delete("hello", "^a-ho"));
    }

    @Test
    void testDelete_ranges() {
        assertEquals("hllo", CharSetUtils.delete("hello", "a-e"));
        assertEquals("hllo", CharSetUtils.delete("hello", "e-a"));
        assertEquals("he", CharSetUtils.delete("hello", "l-p"));
        assertEquals("he", CharSetUtils.delete("hello", "p-l"));
        assertEquals("heo", CharSetUtils.delete("hello", "l-l"));
    }

    @Test
    void testDelete_specialChars() {
        assertEquals("abc", CharSetUtils.delete("a b c", " "));
        assertEquals("abc", CharSetUtils.delete("a.b.c.", "."));
        assertEquals("abc", CharSetUtils.delete("a-b-c", "-"));
        assertEquals("bc", CharSetUtils.delete("a-b-c", "a-"));
        assertEquals("caf", CharSetUtils.delete("caf\u00e9", "\u00e0-\u00ff"));
    }

    @Test
    void testKeep() {
        assertNull(CharSetUtils.keep(null, (String[]) null));
        assertNull(CharSetUtils.keep(null, (String) null));
        assertNull(CharSetUtils.keep(null));
        assertNull(CharSetUtils.keep(null, "a-z"));
        assertEquals("", CharSetUtils.keep("", (String[]) null));
        assertEquals("", CharSetUtils.keep(""));
        assertEquals("", CharSetUtils.keep("", "a-z"));
        assertEquals("", CharSetUtils.keep("hello", (String[]) null));
        assertEquals("", CharSetUtils.keep("hello", (String) null));
        assertEquals("", CharSetUtils.keep("hello"));
        assertEquals("", CharSetUtils.keep("hello", ""));
        assertEquals("", CharSetUtils.keep("hello", "", ""));
        assertEquals("", CharSetUtils.keep("hello", null, ""));
    }

    @Test
    void testKeep_allAndNoMatch() {
        assertEquals("hello", CharSetUtils.keep("hello", "a-z"));
        assertEquals("hello", CharSetUtils.keep("hello", "helo"));
        assertEquals("", CharSetUtils.keep("hello", "x-z"));
        assertEquals("", CharSetUtils.keep("hello", "A-Z"));
        assertEquals("aaaa", CharSetUtils.keep("aaaa", "a"));
    }

    @Test
    void testKeep_combined() {
        assertEquals("abcx", CharSetUtils.keep("abcxyz", "a-cx"));
        assertEquals("axbxc", CharSetUtils.keep("axbxcyz", "a-cx"));
        assertEquals("", CharSetUtils.keep("hello", "a-cx"));
    }

    @Test
    void testKeep_examples() {
        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));
    }

    @Test
    void testKeep_literalCaret() {
        assertEquals("a^^", CharSetUtils.keep("a^b^", "a^"));
        assertEquals("^^", CharSetUtils.keep("a^b^", "^"));
        assertEquals("a^^", CharSetUtils.keep("a^b^", "a", "^"));
        assertEquals("", CharSetUtils.keep("xyz", "^"));
    }

    @Test
    void testKeep_multipleSets() {
        assertEquals("hll", CharSetUtils.keep("hello", "h", "l"));
        assertEquals("hell", CharSetUtils.keep("hello", "a-f", "h", "l"));
        assertEquals("hll", CharSetUtils.keep("hello", "", "h", null, "l"));
    }

    @Test
    void testKeep_negation() {
        assertEquals("heo", CharSetUtils.keep("hello", "^l"));
        assertEquals("hello", CharSetUtils.keep("hello", "^a"));
        assertEquals("", CharSetUtils.keep("hello", "^a-z"));
        assertEquals("hllo", CharSetUtils.keep("hello", "^a-f"));
        // negation applies only to the first range "a-h"; 'o' is a separate, non-negated member
        assertEquals("llo", CharSetUtils.keep("hello", "^a-ho"));
    }

    @Test
    void testKeep_ranges() {
        assertEquals("e", CharSetUtils.keep("hello", "a-e"));
        assertEquals("e", CharSetUtils.keep("hello", "e-a"));
        assertEquals("llo", CharSetUtils.keep("hello", "l-p"));
        assertEquals("llo", CharSetUtils.keep("hello", "p-l"));
        assertEquals("ll", CharSetUtils.keep("hello", "l-l"));
    }

    @Test
    void testKeep_specialChars() {
        assertEquals("  ", CharSetUtils.keep("a b c", " "));
        assertEquals("...", CharSetUtils.keep("a.b.c.", "."));
        assertEquals("--", CharSetUtils.keep("a-b-c", "-"));
        assertEquals("a--", CharSetUtils.keep("a-b-c", "a-"));
        assertEquals("\u00e9", CharSetUtils.keep("caf\u00e9", "\u00e0-\u00ff"));
    }

    @Test
    void testSqueeze() {
        assertNull(CharSetUtils.squeeze(null, (String[]) null));
        assertNull(CharSetUtils.squeeze(null, (String) null));
        assertNull(CharSetUtils.squeeze(null));
        assertNull(CharSetUtils.squeeze(null, "a-z"));
        assertEquals("", CharSetUtils.squeeze("", (String[]) null));
        assertEquals("", CharSetUtils.squeeze(""));
        assertEquals("", CharSetUtils.squeeze("", "a-z"));
        assertEquals("hello", CharSetUtils.squeeze("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.squeeze("hello", (String) null));
        assertEquals("hello", CharSetUtils.squeeze("hello"));
        assertEquals("hello", CharSetUtils.squeeze("hello", ""));
        assertEquals("hello", CharSetUtils.squeeze("hello", "", ""));
        assertEquals("hello", CharSetUtils.squeeze("hello", null, ""));
    }

    @Test
    void testSqueeze_allAndNoMatch() {
        assertEquals("helo", CharSetUtils.squeeze("hello", "a-z"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "x-z"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "A-Z"));
        assertEquals("a", CharSetUtils.squeeze("aaaa", "a"));
        assertEquals("aaaa", CharSetUtils.squeeze("aaaa", "b"));
        assertEquals("a", CharSetUtils.squeeze("a", "a"));
    }

    @Test
    void testSqueeze_combined() {
        assertEquals("abcxyyz", CharSetUtils.squeeze("aabbccxxyyz", "a-cx"));
        assertEquals("abxyz", CharSetUtils.squeeze("aabbxxyz", "a-cx"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-cx"));
    }

    @Test
    void testSqueeze_examples() {
        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
    }

    @Test
    void testSqueeze_literalCaret() {
        assertEquals("a^bb^", CharSetUtils.squeeze("aa^^bb^^", "a^"));
        assertEquals("aa^bb^", CharSetUtils.squeeze("aa^^bb^^", "^"));
        assertEquals("a^bb^", CharSetUtils.squeeze("aa^^bb^^", "a", "^"));
        assertEquals("xxyy", CharSetUtils.squeeze("xxyy", "^"));
    }

    @Test
    void testSqueeze_multipleSets() {
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a", "b"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a", "", "b", null));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a", "b", "c"));
    }

    @Test
    void testSqueeze_negation() {
        assertEquals("aabc", CharSetUtils.squeeze("aabbcc", "^a"));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "^a-c"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "^b-c"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "^l"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "^a"));
    }

    @Test
    void testSqueeze_ranges() {
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a-b"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "b-a"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a-c"));
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "c-c"));
        assertEquals("abcabc", CharSetUtils.squeeze("aaabbbcccaaabbbccc", "a-c"));
        assertEquals("abab", CharSetUtils.squeeze("aaabbbaaabbb", "a-b"));
    }

    @Test
    void testSqueeze_specialChars() {
        assertEquals("a b", CharSetUtils.squeeze("a   b", " "));
        assertEquals("a.b", CharSetUtils.squeeze("a...b", "."));
        assertEquals("a-b", CharSetUtils.squeeze("a---b", "-"));
        assertEquals("a-b", CharSetUtils.squeeze("aa--b", "a-"));
        assertEquals("caf\u00e9", CharSetUtils.squeeze("caf\u00e9\u00e9\u00e9", "\u00e0-\u00ff"));
    }

}
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java (lines 17-260)`

<details>
<summary>220 lines</summary>

```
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

**Run tests and check conventions**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>&1 | tail -30; grep -c "@Test" src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java; sed -n 17,40p src/test/java/org/apache/commons/lang3/CharSetTest.java; grep -n "Constructor\|Modifier" src/test/java/org/apache/commons/lang3/CharSetTest.java | head; grep -nP "\t| +$" src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java | head; git status --short`

<details>
<summary>31 lines</summary>

```
45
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
28:import java.lang.reflect.Modifier;
39:        assertTrue(Modifier.isPublic(CharSet.class.getModifiers()));
40:        assertFalse(Modifier.isFinal(CharSet.class.getModifiers()));
44:    void testConstructor_String_combo() {
83:    void testConstructor_String_comboNegated() {
124:    void testConstructor_String_oddCombinations() {
173:    void testConstructor_String_oddDash() {
221:    void testConstructor_String_oddNegate() {
281:    void testConstructor_String_simple() {
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 8 completed with exit code 0>
```

</details>


### `bash`

**Confirm test report**

`$ cd /workspace && grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2; ls -la target/surefire-reports/*CharSetUtilsTest.txt && cat target/surefire-reports/*CharSetUtilsTest.txt`

<details>
<summary>7 lines</summary>

```
<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report.xsd" version="3.0.2" name="org.apache.commons.lang3.CharSetUtilsTest" time="0.133" tests="45" errors="0" skipped="0" failures="0">
-rw-r--r-- 1 agent agent 333 Dec  9 19:37 target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 45, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.133 s -- in org.apache.commons.lang3.CharSetUtilsTest
<shellId: 9 completed with exit code 0>
```

</details>


### Copilot

**No problems found.**

- **Tests run:** `CharSetUtilsTest` ran 45 tests with 0 failures, 0 errors and 0 skipped, using the Maven command you gave. I checked the surefire report.
- **Production code:** `git status` shows only the untracked `CharSetUtilsTest.java`. No production code was modified.
- **Coverage:** the file tests `containsAny`, `count`, `delete`, `keep`, `squeeze` and the deprecated constructor.
  - The constructor test carries `@SuppressWarnings("deprecation")`.
  - Each method is exercised with null and empty strings, `(String[]) null`, `(String) null` and empty or null set elements. It also covers ranges (including reversed and single-character ones), negation, a literal `^`, a trailing `-`, spaces, `.` and Unicode ranges.
  - Multiple sets and the Javadoc examples are covered too.
- **Assertions:** I checked them against the Javadoc contracts and the code. `keep` correctly returns `""` for a null or empty set. `delete` and `squeeze` correctly return the input unchanged in that case. The comment about `"^a-ho"` is correct: negation applies only to the first range.
- **Conventions:**
  - The ASF license header is present and the class extends `AbstractLangTest`.
  - Methods are package-private and named `testXxx`, as in `CharSetTest`.
  - Imports are sorted (static first, then `java.*`, then `org.*`). All imports are used.
  - Indentation is 4 spaces, with no tabs or trailing whitespace.

Two optional nits, neither a defect:
- The Javadoc has no `@since`.
- The constructor test asserts `assertFalse(Modifier.isFinal(...))`, which pins the current non-final design.


---

<sub>3m 57s</sub>

### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 45 tests, and all 45 pass. I did not change any production code.

- **Coverage:** every public method (`containsAny`, `count`, `delete`, `keep`, `squeeze`) plus the deprecated public constructor.
- **Inputs:** null and empty strings, null and empty set arrays, null and empty set elements.
- **Set syntax:**
  - ranges, including reversed ones;
  - negation (`"^a"`, `"^a-e"`);
  - a literal `^`;
  - multiple set arguments;
  - runs of repeated characters for `squeeze`.
- **Convention:** the test class follows `CharSetTest` (extends `AbstractLangTest`, ASF license header, sorted imports).

I ran `mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip`, which reported 45 run, 0 failures, 0 errors. Checkstyle couldn't run because its dependency isn't in the offline Maven repository, so I checked style by hand. A reviewer found no problems.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
