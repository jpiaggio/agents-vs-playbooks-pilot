# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `e72636bf-d9b2-4c82-b9e5-9f98314c592a`  
> - **Started:** 12/9/2026, 7:06:33 PM  
> - **Duration:** 4m 18s  
> - **Exported:** 12/9/2026, 7:10:51 PM  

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

I'll start by having the explorer investigate `CharSetUtils` and the existing test conventions.

---

<sub>6s</sub>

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


### `glob`

**src/test/java/org/apache/commons/lang3/CharSet\*Test.java**

`"src/test/java/org/apache/commons/lang3/CharSet*Test.java"`

```
./src/test/java/org/apache/commons/lang3/CharSetTest.java
```


### `grep`

**maven.compiler|\<java|\<maven.compile**

`"maven.compiler|<java|<maven.compile" (pom.xml)`

```
/workspace/pom.xml:119:    <maven.compiler.source>1.8</maven.compiler.source>
/workspace/pom.xml:120:    <maven.compiler.target>1.8</maven.compiler.target>
/workspace/pom.xml:184:            <targetJdk>${maven.compiler.target}</targetJdk>
/workspace/pom.xml:210:            <source>${maven.compiler.source}</source>
/workspace/pom.xml:320:          <source>${maven.compiler.source}</source>
```


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharSet.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharSet.java (lines 17-290)`

<details>
<summary>246 lines</summary>

```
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


### `grep`

**public static .\* of\\(|static .\* of\\(**

`"public static .* of\(|static .* of\(" (src/main/java/org/apache/commons/lang3/stream/Streams.java)`

<details>
<summary>26 matches</summary>

```
[grep content: 6 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3/stream; delimited groups]

Streams.java (6 match(es)):
  675:     public static <E> Stream<E> of(final Collection<E> collection) {
  676-         return collection == null ? Stream.empty() : collection.stream();
  677-     }
  678- 
  687:     public static <E> Stream<E> of(final Enumeration<E> enumeration) {
  688-         return StreamSupport.stream(new EnumerationSpliterator<>(Long.MAX_VALUE, Spliterator.ORDERED, enumeration), false);
  689-     }
  690- 
  699:     public static <E> Stream<E> of(final Iterable<E> iterable) {
  700-         return iterable == null ? Stream.empty() : StreamSupport.stream(iterable.spliterator(), false);
  701-     }
  702- 
  711:     public static <E> Stream<E> of(final Iterator<E> iterator) {
  712-         return iterator == null ? Stream.empty() : StreamSupport.stream(Spliterators.spliteratorUnknownSize(iterator, Spliterator.ORDERED), false);
  713-     }
  714- 
  723:     private static <E> Stream<E> of(final Stream<E> stream) {
  724-         return stream == null ? Stream.empty() : stream;
  725-     }
  726- 
  736:     public static <T> Stream<T> of(final T... values) {
  737-         return values == null ? Stream.empty() : Stream.of(values);
  738-     }
  739-
```

</details>


### `glob`

**src/test/java/org/apache/commons/lang3/AbstractLangTest.java**

`"src/test/java/org/apache/commons/lang3/AbstractLangTest.java"`

```
./src/test/java/org/apache/commons/lang3/AbstractLangTest.java
```


### `grep`

**CharSetUtils**

`"CharSetUtils" (src)`

<details>
<summary>20 matches</summary>

```
/workspace/src/site/xdoc/upgradeto2_0.xml:4
/workspace/src/changes/changes.xml:8
/workspace/src/site/xdoc/article2_4.xml:1
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:34
/workspace/src/main/java/org/apache/commons/lang3/package-info.java:5
/workspace/src/site/resources/release-notes/RELEASE-NOTES-2.0.txt:4
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.1.txt:3
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.txt:2
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.txt:2
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.0.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.5.txt:3
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.4.txt:2
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.6.txt:3
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.7.txt:3
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.2.txt:2
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.1.txt:2
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.9.txt:3
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.txt:3
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.1.txt:2
/workspace/src/site/resources/lang2-lang3-clirr-report.html:1
```

</details>


### `grep`

**void test|assertThrows|assertNull|NullPointer**

`"void test|assertThrows|assertNull|NullPointer" (src/test/java/org/apache/commons/lang3/CharSetTest.java)`

<details>
<summary>17 matches</summary>

```
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:24:import static org.junit.jupiter.api.Assertions.assertNull;
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:38:    void testClass() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:44:    void testConstructor_String_combo() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:83:    void testConstructor_String_comboNegated() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:124:    void testConstructor_String_oddCombinations() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:173:    void testConstructor_String_oddDash() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:221:    void testConstructor_String_oddNegate() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:281:    void testConstructor_String_simple() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:321:    void testContains_Char() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:364:    void testEquals_Object() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:391:    void testGetInstance() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:402:    void testGetInstance_Stringarray() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:403:        assertNull(CharSet.getInstance((String[]) null));
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:410:    void testHashCode() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:427:    void testJavadocExamples() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:438:    void testSerialization() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:448:    void testStatics() {
```

</details>


### `grep`

**junit|\<commons.release.version|\<version>3\\.**

`"junit|<commons.release.version|<version>3\." (pom.xml)`

<details>
<summary>7 matches</summary>

```
/workspace/pom.xml:29:  <version>3.18.0</version>
/workspace/pom.xml:62:      <groupId>org.junit.jupiter</groupId>
/workspace/pom.xml:63:      <artifactId>junit-jupiter</artifactId>
/workspace/pom.xml:67:      <groupId>org.junit-pioneer</groupId>
/workspace/pom.xml:68:      <artifactId>junit-pioneer</artifactId>
/workspace/pom.xml:99:      <version>3.0.2</version>
/workspace/pom.xml:136:    <commons.release.version>3.18.0</commons.release.version>
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java (lines 17-70)`

<details>
<summary>17 lines</summary>

```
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


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 170-280)`

<details>
<summary>91 lines</summary>

```
    }

    @Test
    void testConstructor_String_oddDash() {
        CharSet set;
        CharRange[] array;

        set = CharSet.getInstance("-");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("--");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("---");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("----");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("-a");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));

        set = CharSet.getInstance("a-");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("a--");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', '-')));

        set = CharSet.getInstance("--a");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('-', 'a')));
    }

    @Test
    void testConstructor_String_oddNegate() {
        CharSet set;
        CharRange[] array;
        set = CharSet.getInstance("^");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('^'))); // "^"

        set = CharSet.getInstance("^^");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('^'))); // "^^"

        set = CharSet.getInstance("^^^");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('^'))); // "^^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('^'))); // "^"

        set = CharSet.getInstance("^^^^");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('^'))); // "^^" x2

        set = CharSet.getInstance("a^");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a'))); // "a"
        assertTrue(ArrayUtils.contains(array, CharRange.is('^'))); // "^"

        set = CharSet.getInstance("^a-");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a'))); // "^a"
        assertTrue(ArrayUtils.contains(array, CharRange.is('-'))); // "-"

        set = CharSet.getInstance("^^-c");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('^', 'c'))); // "^^-c"

        set = CharSet.getInstance("^c-^");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('c', '^'))); // "^c-^"

        set = CharSet.getInstance("^c-^d");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('c', '^'))); // "^c-^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('d'))); // "d"

        set = CharSet.getInstance("^^-");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('^'))); // "^^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('-'))); // "-"
    }

    @Test
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 385-460)`

<details>
<summary>66 lines</summary>

```
        assertNotEquals(notatoc, atoc);
        assertEquals(notatoc, notatoc);
        assertEquals(notatoc, notatoc2);
    }

    @Test
    void testGetInstance() {
        assertSame(CharSet.EMPTY, CharSet.getInstance((String) null));
        assertSame(CharSet.EMPTY, CharSet.getInstance(""));
        assertSame(CharSet.ASCII_ALPHA, CharSet.getInstance("a-zA-Z"));
        assertSame(CharSet.ASCII_ALPHA, CharSet.getInstance("A-Za-z"));
        assertSame(CharSet.ASCII_ALPHA_LOWER, CharSet.getInstance("a-z"));
        assertSame(CharSet.ASCII_ALPHA_UPPER, CharSet.getInstance("A-Z"));
        assertSame(CharSet.ASCII_NUMERIC, CharSet.getInstance("0-9"));
    }

    @Test
    void testGetInstance_Stringarray() {
        assertNull(CharSet.getInstance((String[]) null));
        assertEquals("[]", CharSet.getInstance().toString());
        assertEquals("[]", CharSet.getInstance(new String[] {null}).toString());
        assertEquals("[a-e]", CharSet.getInstance("a-e").toString());
    }

    @Test
    void testHashCode() {
        final CharSet abc = CharSet.getInstance("abc");
        final CharSet abc2 = CharSet.getInstance("abc");
        final CharSet atoc = CharSet.getInstance("a-c");
        final CharSet atoc2 = CharSet.getInstance("a-c");
        final CharSet notatoc = CharSet.getInstance("^a-c");
        final CharSet notatoc2 = CharSet.getInstance("^a-c");

        assertEquals(abc.hashCode(), abc.hashCode());
        assertEquals(abc.hashCode(), abc2.hashCode());
        assertEquals(atoc.hashCode(), atoc.hashCode());
        assertEquals(atoc.hashCode(), atoc2.hashCode());
        assertEquals(notatoc.hashCode(), notatoc.hashCode());
        assertEquals(notatoc.hashCode(), notatoc2.hashCode());
    }

    @Test
    void testJavadocExamples() {
        assertFalse(CharSet.getInstance("^a-c").contains('a'));
        assertTrue(CharSet.getInstance("^a-c").contains('d'));
        assertTrue(CharSet.getInstance("^^a-c").contains('a'));
        assertFalse(CharSet.getInstance("^^a-c").contains('^'));
        assertTrue(CharSet.getInstance("^a-cd-f").contains('d'));
        assertTrue(CharSet.getInstance("a-c^").contains('^'));
        assertTrue(CharSet.getInstance("^", "a-c").contains('^'));
    }

    @Test
    void testSerialization() {
        CharSet set = CharSet.getInstance("a");
        assertEquals(set, SerializationUtils.clone(set));
        set = CharSet.getInstance("a-e");
        assertEquals(set, SerializationUtils.clone(set));
        set = CharSet.getInstance("be-f^a-z");
        assertEquals(set, SerializationUtils.clone(set));
    }

    @Test
    void testStatics() {
        CharRange[] array;

        array = CharSet.EMPTY.getCharRanges();
        assertEquals(0, array.length);

        array = CharSet.ASCII_ALPHA.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', 'z')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('A', 'Z')));

        array = CharSet.ASCII_ALPHA_LOWER.getCharRanges();
        assertEquals(1, array.length);
```

</details>


### Copilot

**Summary:** `CharSetUtilsTest.java` does not exist. No test anywhere in `src/` references `CharSetUtils` (grep hits are only in the class itself, `package-info.java`, changes and site docs). `CharSetTest.java` is the closest existing test to copy conventions from.

## (1) `CharSetUtils` (`src/main/java/org/apache/commons/lang3/CharSetUtils.java`)

Class Javadoc: "Operations on CharSet instances. This class handles null input gracefully. An exception will not be thrown for a null input." It is `public class CharSetUtils` (non-final), `@since 1.0`, `#ThreadSafe#`.

**Shared null/empty guard.** The private helper `deepEmpty(String[])` (lines 99-101) is `Streams.of(strings).allMatch(StringUtils::isEmpty)`.
- `Streams.of(T...)` returns `Stream.empty()` for a null array (`Streams.java:736-737`).
- So `deepEmpty` is true for a null array, a zero-length array, and an array whose elements are all null or `""`.
- It is false if at least one element is non-empty. In that case `CharSet.getInstance(set)` is built from all elements, and null or empty elements are ignored by `CharSet.add`.
- `CharSet.getInstance(null)` (which would return null) is never reached, because a null array is caught by `deepEmpty`.

**Public methods:**

| Method | Lines | Javadoc contract | Code behavior |
|---|---|---|---|
| `public static boolean containsAny(String str, String... set)` (`@since 3.2`) | 53-64 | True if any character of `str` is in the set. Javadoc table: `(null,*)=false`, `("",*)=false`, `(*,null)=false`, `(*,"")=false`, `("hello","k-p")=true`, `("hello","a-d")=false`. | Returns false if `StringUtils.isEmpty(str) \|\| deepEmpty(set)`. Otherwise it loops over the characters and returns true on the first match. |
| `public static int count(String str, String... set)` | 82-93 | Number of characters in `str` that are in the set. Table: null/empty `str` gives 0, null/empty set gives 0, `("hello","k-p")=3`, `("hello","a-e")=1`. `@return` is "the character count, zero if null string input". | Returns 0 if `isEmpty(str) \|\| deepEmpty(set)`. Otherwise it counts every character, duplicates included. |
| `public static String delete(String str, String... set)` | 125-130 | Deletes the characters in the set. Table: `(null,*)=null`, `("",*)=""`, `(*,null)=*`, `(*,"")=*`, `("hello","hl")="eo"`, `("hello","le")="ho"`. | Returns `str` itself (same reference) if `isEmpty(str) \|\| deepEmpty(set)`. Otherwise `modify(str, set, false)`, which keeps the characters that are not in the set. |
| `public static String keep(String str, String... set)` (`@since 2.0`) | 148-156 | Keeps only the characters in the set. Table: `(null,*)=null`, `("",*)=""`, `(*,null)=""`, `(*,"")=""`, `("hello","hl")="hll"`, `("hello","le")="ell"`. | Null `str` gives null. Empty `str` or `deepEmpty(set)` gives `StringUtils.EMPTY`. Otherwise `modify(str, set, true)`. |
| `public static String squeeze(String str, String... set)` | 183-212 | Collapses repeated runs of a character that is in the set. Table: `(null,*)=null`, `("",*)=""`, `(*,null)=*`, `(*,"")=*`, `("hello","k-p")="helo"`, `("hello","a-e")="hello"`. | Returns `str` unchanged if `isEmpty(str) \|\| deepEmpty(set)`. Otherwise it walks the string and drops a character equal to the previous one when that character is in the set. Characters not in the set are never squeezed. |
| `@Deprecated public CharSetUtils()` | 221-222 | "should NOT be constructed in standard programming… public to permit tools that require a JavaBean instance… `@deprecated TODO Make private in 4.0.`" | Empty body. |

`private static String modify(String, String[], boolean)` (lines 166-176) implements delete and keep. It appends a character when `chars.contains(chr) == expect`.

**Javadoc quirks:**
- Every Javadoc says "set-syntax, see evaluateSet", but no `evaluateSet` method exists. The real reference is `@see CharSet#getInstance(String...)`.
- The constructor Javadoc example also uses `CharSetUtils.evaluateSet(null)`.
- `count` and `squeeze` have no `@since`.
- Following the Javadoc table, the one asymmetric case is `keep(*, null/"")`. It returns `""`, whereas `delete` and `squeeze` return the original string.

**Call path:** `CharSetUtils.X` → `deepEmpty` → `CharSet.getInstance(String...)` → `CharSet.contains(char)`. `delete` and `keep` go through `modify`.

## (2) `CharSet` set syntax (`src/main/java/org/apache/commons/lang3/CharSet.java`)

`getInstance(String...)` is at lines 119-130. It returns null for a null array. For a one-element array it returns a cached `COMMON` instance when the string matches `null`, `""`, `a-zA-Z`, `A-Za-z`, `a-z`, `A-Z` or `0-9`. Otherwise it builds a new set.

`add(String)` is at lines 155-181. It scans left to right, trying these patterns in order:
1. **Negated range** `^x-y`: needs ≥4 remaining characters, with `^` at pos and `-` at pos+2.
2. **Range** `x-y`: needs ≥3 remaining characters, with `-` at pos+1.
3. **Negated single** `^x`: needs ≥2 remaining characters.
4. **Single character**.

Rules relevant to tests:
- **Null or empty:** `null` and `""` give an empty set (`contains` is always false). A null element is skipped, and `""` adds nothing.
- **Ranges:** a reversed range is normalised, so `a-e` equals `e-a`. Duplicate ranges collapse.
- **Union:** multiple elements in the varargs, and multiple tokens in one string, are unioned.
- **Negation:** `^a` means "any character except a", and `^a-c` means "any character outside a-c".
- **Escapes:** there is no backslash escape syntax.
  - A literal `^` is written as the last character (`"a-z^"`) or as its own element (`"^", "a-z"`). A lone `"^"` is the literal `^`.
  - `"^^a-c"` negates only `^`, because it parses as `^^` and then `a-c`.
- **Dash:** a `-` at the start or end is literal (`"-a"`, `"a-"`). `"a--"` is the range a to `-`. `"--a"` is the range `-` to `a`. `"-"`, `"--"`, `"---"` and `"----"` each give just `-`.
- **Equality:** `equals` is structural, so `"abc"` is not equal to `"a-c"`.
- **Documented `contains` examples:**
  - `"^a-c"`: `a` is false, `d` is true.
  - `"^^a-c"`: `a` is true, `^` is false.
  - `"a-c^"`: `^` is true.
  - `("^", "a-c")`: `^` is true.
  - `"^a-cd-f"`: `d` is true. This happens because `d-f` is a separate positive range, and the set is a union.

## (3) Test conventions (`src/test/java/org/apache/commons/lang3/CharSetTest.java`)

- **Header:** Apache ASF license block (the CharSetTest wording is "Licensed to the Apache Software Foundation (ASF) under one or more…", with `https://www.apache.org/licenses/LICENSE-2.0`), then `package org.apache.commons.lang3;`.
- **Imports:** static imports from `org.junit.jupiter.api.Assertions` (`assertEquals`, `assertFalse`, `assertNotEquals`, `assertNull`, `assertSame`, `assertTrue`), then `org.junit.jupiter.api.Test`. Static imports come first, then a blank line, then regular imports.
- **Class declaration:** a Javadoc line `/** Tests {@link CharSet}. */`, then package-private `class CharSetTest extends AbstractLangTest {`.
  - `AbstractLangTest` is a public class in the same package. It has an `@AfterEach after()` that asserts `ToStringStyle.getRegistry().isEmpty()`.
- **Test methods:** package-private `@Test void testXxx()`, with no `public`. Names follow `testMethod_ArgTypes` or `testMethodName` (e.g. `testGetInstance_Stringarray`, `testJavadocExamples`, `testClass`).
  - `testClass` checks `Modifier.isPublic` and `!Modifier.isFinal` using `java.lang.reflect.Modifier`.
  - `testJavadocExamples` asserts each Javadoc example directly. That is a good model for the `CharSetUtils` tables.
- **Assertions:** plain JUnit 5 `assertEquals(expected, actual)`, `assertTrue`, `assertFalse`, `assertNull` and `assertSame`. There are no AssertJ or Hamcrest assertions.
  - Null arrays are cast, e.g. `CharSet.getInstance((String[]) null)` and `(String) null`. `new String[] {null}` is used for an array containing null.
- **Java and JUnit versions:** `pom.xml` sets `maven.compiler.source` and `maven.compiler.target` to **1.8** (lines 119-120). Tests must not use `var`, text blocks, `List.of` and similar. The project version is 3.18.0.
  - Dependencies include `org.junit.jupiter:junit-jupiter` (pom line 62) and `junit-pioneer`.

## (4) Existing `CharSetUtilsTest`?

No. A glob for `src/test/java/org/apache/commons/lang3/CharSet*Test.java` returns only `CharSetTest.java`. `CharSetUtils` has no direct test coverage in the repo.


---

<sub>44s</sub>

### Copilot

Plan: the tester writes the full test class from this contract, runs it, then the reviewer checks the diff.

---

<sub>52s</sub>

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

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 1-60)`

<details>
<summary>51 lines</summary>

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
```

</details>


### `glob`

**src/test/java/org/apache/commons/lang3/CharSetUtils\***

`"src/test/java/org/apache/commons/lang3/CharSetUtils*"`

```
No files matched the pattern.
```


### `create`

**create a new file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
Created file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java with 25204 characters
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

**cd /workspace \&\& mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Djacoco.skip=true 2>\&1 | tail -60**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Djacoco.skip=true 2>&1 | tail -60`

<details>
<summary>41 lines</summary>

```
[ERROR] Tests run: 50, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.093 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testCount_Duplicates -- Time elapsed: 0.005 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <3> but was: <4>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount_Duplicates(CharSetUtilsTest.java:174)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testSqueeze_Ranges -- Time elapsed: 0.002 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <a-b> but was: <a-bb>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testSqueeze_Ranges(CharSetUtilsTest.java:510)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testCount_Duplicates:174 expected: <3> but was: <4>
[ERROR]   CharSetUtilsTest.testSqueeze_Ranges:510 expected: <a-b> but was: <a-bb>
[ERROR] Tests run: 50, Failures: 2, Errors: 0, Skipped: 0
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
<shellId: 0 completed with exit code 0>
```

</details>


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

**cd /workspace \&\& mvn -o test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Djacoco.skip=true 2>\&1 | grep -E "Tests run|BUILD|ERROR" | head; git status --short; grep -o "void test\[A-Za-z\_\]\*" src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java | tr '\\n' ' '**

`$ cd /workspace && mvn -o test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Djacoco.skip=true 2>&1 | grep -E "Tests run|BUILD|ERROR" | head; git status --short; grep -o "void test[A-Za-z_]*" src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java | tr '\n' ' '`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
void testClass void testConstructor void testContainsAny_Javadoc void testContainsAny_EmptySet void testContainsAny_MixedEmptyElementsIgnored void testContainsAny_Ranges void testContainsAny_Negation void testContainsAny_MultipleSets void testContainsAny_NonAscii void testContainsAny_Whitespace void testCount_Javadoc void testCount_EmptySet void testCount_MixedEmptyElementsIgnored void testCount_Duplicates void testCount_Ranges void testCount_Negation void testCount_MultipleSets void testCount_NonAsciiAndWhitespace void testDelete_Javadoc void testDelete_EmptySetReturnsSameInstance void testDelete_NullAndEmptyString void testDelete_MixedEmptyElementsIgnored void testDelete_AllCharsDeleted void testDelete_NothingDeleted void testDelete_Ranges void testDelete_Negation void testDelete_CaretLiteralAndDoubleCaret void testDelete_MultipleSets void testDelete_NonAsciiAndWhitespace void testKeep_Javadoc void testKeep_EmptySet void testKeep_NullAndEmptyString void testKeep_MixedEmptyElementsIgnored void testKeep_AllAndNone void testKeep_Ranges void testKeep_Negation void testKeep_CaretLiteralAndDoubleCaret void testKeep_MultipleSets void testKeep_NonAsciiAndWhitespace void testSqueeze_Javadoc void testSqueeze_EmptySetReturnsSameInstance void testSqueeze_NullAndEmptyString void testSqueeze_MixedEmptyElementsIgnored void testSqueeze_OnlyCharsInSetAreSqueezed void testSqueeze_NonAdjacentRunsAreSqueezedSeparately void testSqueeze_Ranges void testSqueeze_Negation void testSqueeze_CaretLiteralAndDoubleCaret void testSqueeze_MultipleSets void testSqueeze_NonAsciiAndWhitespace
<shellId: 1 completed with exit code 0>
```


### Copilot

The grep filter returned nothing, so I'll rerun and read the summary line directly.

### `bash`

**cd /workspace \&\& mvn -o test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Djacoco.skip=true 2>\&1 | tail -15; grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2**

`$ cd /workspace && mvn -o test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Djacoco.skip=true 2>&1 | tail -15; grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2`

```
<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report.xsd" version="3.0.2" name="org.apache.commons.lang3.CharSetUtilsTest" time="0.098" tests="50" errors="0" skipped="0" failures="0">
<shellId: 2 completed with exit code 0>
```


### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`, and all 50 tests pass. I did not change any production code.

**Command run:** `mvn -o test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Djacoco.skip=true`

**Result:** The surefire XML report shows `tests="50" errors="0" skipped="0" failures="0"`, and Maven exited with code 0. The first run had 2 failures, both mistakes in my own expected values. I corrected them after checking how the code behaves:
- `count("hello","hel")` is 4, not 3, because `l` appears twice.
- `squeeze("aa--bb","a-")` is `"a-bb"`, because `"a-"` means the literal characters `a` and `-`, so `b` is not squeezed.

**Where your notes differed from the code:**
- `squeeze("aabbcc","^a")` returns `"aabc"`, not `"aabcc"`. `a` is outside the set so it stays doubled, while `b` and `c` are in the set and are squeezed.
- `"-a"`, `"a-"` and `"-a-"` all mean the literal characters `a` and `-`. For example, `delete("a-b-c","-a")` is `"bc"`.
- `"^^a-c"` negates only `^`, so it matches everything except `^`, and the `a-c` part adds nothing new. For example, `delete("a^bz1","^^a-c")` is `"^"`, and `keep("a^bz1","^^a-c")` is `"abz1"`.

**Test methods (50):**
- **General:** `testClass`, `testConstructor` (`@SuppressWarnings("deprecation")`). `testClass` also checks the class is public and non-final and the constructor is public.
- **`containsAny`:** `testContainsAny_Javadoc`, `_EmptySet`, `_MixedEmptyElementsIgnored`, `_Ranges`, `_Negation`, `_MultipleSets`, `_NonAscii`, `_Whitespace`
- **`count`:** `testCount_Javadoc`, `_EmptySet`, `_MixedEmptyElementsIgnored`, `_Duplicates`, `_Ranges`, `_Negation`, `_MultipleSets`, `_NonAsciiAndWhitespace`
- **`delete`:** `testDelete_Javadoc`, `_EmptySetReturnsSameInstance` (`assertSame`), `_NullAndEmptyString`, `_MixedEmptyElementsIgnored`, `_AllCharsDeleted`, `_NothingDeleted`, `_Ranges`, `_Negation`, `_CaretLiteralAndDoubleCaret`, `_MultipleSets`, `_NonAsciiAndWhitespace`
- **`keep`:** `testKeep_Javadoc`, `_EmptySet`, `_NullAndEmptyString`, `_MixedEmptyElementsIgnored`, `_AllAndNone`, `_Ranges`, `_Negation`, `_CaretLiteralAndDoubleCaret`, `_MultipleSets`, `_NonAsciiAndWhitespace`
- **`squeeze`:** `testSqueeze_Javadoc`, `_EmptySetReturnsSameInstance` (`assertSame`), `_NullAndEmptyString`, `_MixedEmptyElementsIgnored`, `_OnlyCharsInSetAreSqueezed`, `_NonAdjacentRunsAreSqueezedSeparately`, `_Ranges`, `_Negation`, `_CaretLiteralAndDoubleCaret`, `_MultipleSets`, `_NonAsciiAndWhitespace`

Null varargs are cast as `(String[]) null` or `(String) null`, or passed as `new String[] {null}`. `git status` shows only the new test file as untracked.


---

<sub>3m 32s</sub>

### Copilot

Now the independent review.

---

<sub>3m 35s</sub>

### task (Completed)

### `bash`

**Git status and view test file**

`$ cd /workspace && git status --short && git diff --stat && cat -n src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

<details>
<summary>13 lines</summary>

```
Output too large to read at once (27.8 KB). Saved to: /tmp/1796843410601-copilot-tool-output-22-4408bae0-620d-48b6-bc63-03513dc8544d.txt
Consider using tools like grep (for searching), head/tail (for viewing start/end), view with view_range (for specific sections), or jq (for JSON) to examine portions of the output.

Preview (first 500 chars):
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
     1	/*
     2	 * Licensed to the Apache Software Foundation (ASF) under one
     3	 * or more contributor license agreements.  See the NOTICE file
     4	 * distributed with this work for additional information
     5	 * regarding copyright ownership.  The ASF licenses this file
     6	 * to you under the Apache License, Version 2.0 (the
     7	 * "License"); you may not use this file except in compliance
     8	 * with the Licen
<shellId: 3 completed with exit code 0>
```

</details>


### `bash`

**View production code and CharSetTest header**

`$ cd /workspace && cat -n src/main/java/org/apache/commons/lang3/CharSetUtils.java | sed -n 17,300p; sed -n 1,60p src/test/java/org/apache/commons/lang3/CharSetTest.java`

<details>
<summary>282 lines</summary>

```
    17	package org.apache.commons.lang3;
    18	
    19	import org.apache.commons.lang3.stream.Streams;
    20	
    21	/**
    22	 * Operations on {@link CharSet} instances.
    23	 *
    24	 * <p>This class handles {@code null} input gracefully.
    25	 * An exception will not be thrown for a {@code null} input.
    26	 * Each method documents its behavior in more detail.</p>
    27	 *
    28	 * <p>#ThreadSafe#</p>
    29	 * @see CharSet
    30	 * @since 1.0
    31	 */
    32	public class CharSetUtils {
    33	
    34	    /**
    35	     * Takes an argument in set-syntax, see evaluateSet,
    36	     * and identifies whether any of the characters are present in the specified string.
    37	     *
    38	     * <pre>
    39	     * CharSetUtils.containsAny(null, *)        = false
    40	     * CharSetUtils.containsAny("", *)          = false
    41	     * CharSetUtils.containsAny(*, null)        = false
    42	     * CharSetUtils.containsAny(*, "")          = false
    43	     * CharSetUtils.containsAny("hello", "k-p") = true
    44	     * CharSetUtils.containsAny("hello", "a-d") = false
    45	     * </pre>
    46	     *
    47	     * @see CharSet#getInstance(String...) for set-syntax.
    48	     * @param str  String to look for characters in, may be null
    49	     * @param set  String[] set of characters to identify, may be null
    50	     * @return whether or not the characters in the set are in the primary string
    51	     * @since 3.2
    52	     */
    53	    public static boolean containsAny(final String str, final String... set) {
    54	        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
    55	            return false;
    56	        }
    57	        final CharSet chars = CharSet.getInstance(set);
    58	        for (final char c : str.toCharArray()) {
    59	            if (chars.contains(c)) {
    60	                return true;
    61	            }
    62	        }
    63	        return false;
    64	    }
    65	
    66	    /**
    67	     * Takes an argument in set-syntax, see evaluateSet,
    68	     * and returns the number of characters present in the specified string.
    69	     *
    70	     * <pre>
    71	     * CharSetUtils.count(null, *)        = 0
    72	     * CharSetUtils.count("", *)          = 0
    73	     * CharSetUtils.count(*, null)        = 0
    74	     * CharSetUtils.count(*, "")          = 0
    75	     * CharSetUtils.count("hello", "k-p") = 3
    76	     * CharSetUtils.count("hello", "a-e") = 1
    77	     * </pre>
    78	     *
    79	     * @see CharSet#getInstance(String...) for set-syntax.
    80	     * @param str  String to count characters in, may be null
    81	     * @param set  String[] set of characters to count, may be null
    82	     * @return the character count, zero if null string input
    83	     */
    84	    public static int count(final String str, final String... set) {
    85	        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
    86	            return 0;
    87	        }
    88	        final CharSet chars = CharSet.getInstance(set);
    89	        int count = 0;
    90	        for (final char c : str.toCharArray()) {
    91	            if (chars.contains(c)) {
    92	                count++;
    93	            }
    94	        }
    95	        return count;
    96	    }
    97	
    98	    /**
    99	     * Determines whether or not all the Strings in an array are
   100	     * empty or not.
   101	     *
   102	     * @param strings String[] whose elements are being checked for emptiness
   103	     * @return whether or not the String is empty
   104	     */
   105	    private static boolean deepEmpty(final String[] strings) {
   106	        return Streams.of(strings).allMatch(StringUtils::isEmpty);
   107	    }
   108	
   109	    /**
   110	     * Takes an argument in set-syntax, see evaluateSet,
   111	     * and deletes any of characters present in the specified string.
   112	     *
   113	     * <pre>
   114	     * CharSetUtils.delete(null, *)        = null
   115	     * CharSetUtils.delete("", *)          = ""
   116	     * CharSetUtils.delete(*, null)        = *
   117	     * CharSetUtils.delete(*, "")          = *
   118	     * CharSetUtils.delete("hello", "hl")  = "eo"
   119	     * CharSetUtils.delete("hello", "le")  = "ho"
   120	     * </pre>
   121	     *
   122	     * @see CharSet#getInstance(String...) for set-syntax.
   123	     * @param str  String to delete characters from, may be null
   124	     * @param set  String[] set of characters to delete, may be null
   125	     * @return the modified String, {@code null} if null string input
   126	     */
   127	    public static String delete(final String str, final String... set) {
   128	        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
   129	            return str;
   130	        }
   131	        return modify(str, set, false);
   132	    }
   133	
   134	    /**
   135	     * Takes an argument in set-syntax, see evaluateSet,
   136	     * and keeps any of characters present in the specified string.
   137	     *
   138	     * <pre>
   139	     * CharSetUtils.keep(null, *)        = null
   140	     * CharSetUtils.keep("", *)          = ""
   141	     * CharSetUtils.keep(*, null)        = ""
   142	     * CharSetUtils.keep(*, "")          = ""
   143	     * CharSetUtils.keep("hello", "hl")  = "hll"
   144	     * CharSetUtils.keep("hello", "le")  = "ell"
   145	     * </pre>
   146	     *
   147	     * @see CharSet#getInstance(String...) for set-syntax.
   148	     * @param str  String to keep characters from, may be null
   149	     * @param set  String[] set of characters to keep, may be null
   150	     * @return the modified String, {@code null} if null string input
   151	     * @since 2.0
   152	     */
   153	    public static String keep(final String str, final String... set) {
   154	        if (str == null) {
   155	            return null;
   156	        }
   157	        if (str.isEmpty() || deepEmpty(set)) {
   158	            return StringUtils.EMPTY;
   159	        }
   160	        return modify(str, set, true);
   161	    }
   162	
   163	    /**
   164	     * Implements delete and keep.
   165	     *
   166	     * @param str String to modify characters within
   167	     * @param set String[] set of characters to modify
   168	     * @param expect whether to evaluate on match, or non-match
   169	     * @return the modified String, not null
   170	     */
   171	    private static String modify(final String str, final String[] set, final boolean expect) {
   172	        final CharSet chars = CharSet.getInstance(set);
   173	        final StringBuilder buffer = new StringBuilder(str.length());
   174	        final char[] chrs = str.toCharArray();
   175	        for (final char chr : chrs) {
   176	            if (chars.contains(chr) == expect) {
   177	                buffer.append(chr);
   178	            }
   179	        }
   180	        return buffer.toString();
   181	    }
   182	
   183	    /**
   184	     * Squeezes any repetitions of a character that is mentioned in the
   185	     * supplied set.
   186	     *
   187	     * <pre>
   188	     * CharSetUtils.squeeze(null, *)        = null
   189	     * CharSetUtils.squeeze("", *)          = ""
   190	     * CharSetUtils.squeeze(*, null)        = *
   191	     * CharSetUtils.squeeze(*, "")          = *
   192	     * CharSetUtils.squeeze("hello", "k-p") = "helo"
   193	     * CharSetUtils.squeeze("hello", "a-e") = "hello"
   194	     * </pre>
   195	     *
   196	     * @see CharSet#getInstance(String...) for set-syntax.
   197	     * @param str  the string to squeeze, may be null
   198	     * @param set  the character set to use for manipulation, may be null
   199	     * @return the modified String, {@code null} if null string input
   200	     */
   201	    public static String squeeze(final String str, final String... set) {
   202	        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
   203	            return str;
   204	        }
   205	        final CharSet chars = CharSet.getInstance(set);
   206	        final StringBuilder buffer = new StringBuilder(str.length());
   207	        final char[] chrs = str.toCharArray();
   208	        final int sz = chrs.length;
   209	        char lastChar = chrs[0];
   210	        char ch;
   211	        Character inChars = null;
   212	        Character notInChars = null;
   213	        buffer.append(lastChar);
   214	        for (int i = 1; i < sz; i++) {
   215	            ch = chrs[i];
   216	            if (ch == lastChar) {
   217	                if (inChars != null && ch == inChars) {
   218	                    continue;
   219	                }
   220	                if (notInChars == null || ch != notInChars) {
   221	                    if (chars.contains(ch)) {
   222	                        inChars = ch;
   223	                        continue;
   224	                    }
   225	                    notInChars = ch;
   226	                }
   227	            }
   228	            buffer.append(ch);
   229	            lastChar = ch;
   230	        }
   231	        return buffer.toString();
   232	    }
   233	
   234	    /**
   235	     * CharSetUtils instances should NOT be constructed in standard programming.
   236	     * Instead, the class should be used as {@code CharSetUtils.evaluateSet(null);}.
   237	     *
   238	     * <p>This constructor is public to permit tools that require a JavaBean instance
   239	     * to operate.</p>
   240	     *
   241	     * @deprecated TODO Make private in 4.0.
   242	     */
   243	    @Deprecated
   244	    public CharSetUtils() {
   245	    }
   246	}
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
<shellId: 4 completed with exit code 0>
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File too large to read at once (23.9 KB). Consider using the grep tool to search within the file, or view with view_range to read specific sections.
```


### `bash`

**Run the test and check git status**

`$ cd /workspace && (mvn -o test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Dcheckstyle.skip -Drat.skip -Djacoco.skip=true 2>&1 | tail -30); git status --short; git diff --stat`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 5 completed with exit code 0>
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java (lines 17-330)`

<details>
<summary>281 lines</summary>

```
 * under the License.
 */
package org.apache.commons.lang3;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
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
    void testClass() throws Exception {
        assertTrue(Modifier.isPublic(CharSetUtils.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSetUtils.class.getModifiers()));
        final Constructor<?>[] cons = CharSetUtils.class.getDeclaredConstructors();
        assertEquals(1, cons.length);
        assertTrue(Modifier.isPublic(cons[0].getModifiers()));
        assertEquals(0, cons[0].getParameterCount());
    }

    @Test
    @SuppressWarnings("deprecation")
    void testConstructor() {
        assertNotNull(new CharSetUtils());
    }

    @Test
    void testContainsAny_Javadoc() {
        assertFalse(CharSetUtils.containsAny(null, (String[]) null));
        assertFalse(CharSetUtils.containsAny(null, "a"));
        assertFalse(CharSetUtils.containsAny("", (String[]) null));
        assertFalse(CharSetUtils.containsAny("", "a"));
        assertFalse(CharSetUtils.containsAny("hello", (String[]) null));
        assertFalse(CharSetUtils.containsAny("hello", (String) null));
        assertFalse(CharSetUtils.containsAny("hello", ""));
        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
    }

    @Test
    void testContainsAny_EmptySet() {
        assertFalse(CharSetUtils.containsAny("hello"));
        assertFalse(CharSetUtils.containsAny("hello", new String[0]));
        assertFalse(CharSetUtils.containsAny("hello", new String[] {null}));
        assertFalse(CharSetUtils.containsAny("hello", new String[] {null, null}));
        assertFalse(CharSetUtils.containsAny("hello", new String[] {"", null, ""}));
        assertFalse(CharSetUtils.containsAny(null));
        assertFalse(CharSetUtils.containsAny(""));
    }

    @Test
    void testContainsAny_MixedEmptyElementsIgnored() {
        assertTrue(CharSetUtils.containsAny("hello", null, "h"));
        assertTrue(CharSetUtils.containsAny("hello", "", "e"));
        assertFalse(CharSetUtils.containsAny("hello", null, "x", ""));
    }

    @Test
    void testContainsAny_Ranges() {
        assertTrue(CharSetUtils.containsAny("hello", "e-a"));
        assertFalse(CharSetUtils.containsAny("hello", "z-x"));
        assertTrue(CharSetUtils.containsAny("abc123", "0-9"));
        assertFalse(CharSetUtils.containsAny("abc", "0-9"));
        assertTrue(CharSetUtils.containsAny("a-b", "-"));
        assertTrue(CharSetUtils.containsAny("abc", "-a"));
        assertFalse(CharSetUtils.containsAny("abc", "-x"));
        assertTrue(CharSetUtils.containsAny("abc-", "a-"));
        assertTrue(CharSetUtils.containsAny("x-y", "a-"));
        assertFalse(CharSetUtils.containsAny("xyz", "a-"));
    }

    @Test
    void testContainsAny_Negation() {
        assertTrue(CharSetUtils.containsAny("aab", "^a"));
        assertFalse(CharSetUtils.containsAny("aaa", "^a"));
        assertTrue(CharSetUtils.containsAny("abcd", "^a-c"));
        assertFalse(CharSetUtils.containsAny("abc", "^a-c"));
        assertTrue(CharSetUtils.containsAny("a^", "^"));
        assertFalse(CharSetUtils.containsAny("abc", "^"));
        assertTrue(CharSetUtils.containsAny("x^", "a-z^"));
        assertTrue(CharSetUtils.containsAny("^", "a-z^"));
        assertFalse(CharSetUtils.containsAny("0", "a-z^"));
    }

    @Test
    void testContainsAny_MultipleSets() {
        assertTrue(CharSetUtils.containsAny("hello", "x", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "x", "y"));
        assertTrue(CharSetUtils.containsAny("hello", "a-cx", "l"));
        assertTrue(CharSetUtils.containsAny("abc", "a-cx"));
        assertTrue(CharSetUtils.containsAny("x", "a-cx"));
        assertFalse(CharSetUtils.containsAny("d", "a-cx"));
        assertTrue(CharSetUtils.containsAny("^", "x", "^"));
    }

    @Test
    void testContainsAny_NonAscii() {
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "\u00e9"));
        assertFalse(CharSetUtils.containsAny("cafe", "\u00e9"));
        assertFalse(CharSetUtils.containsAny("cafe", "^a-z"));
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "^a-z"));
    }

    @Test
    void testContainsAny_Whitespace() {
        assertTrue(CharSetUtils.containsAny("a b", " "));
        assertFalse(CharSetUtils.containsAny("ab", " "));
        assertTrue(CharSetUtils.containsAny("a\tb", "\t"));
        assertTrue(CharSetUtils.containsAny("a b", "^a-z"));
    }

    @Test
    void testCount_Javadoc() {
        assertEquals(0, CharSetUtils.count(null, (String[]) null));
        assertEquals(0, CharSetUtils.count(null, "a"));
        assertEquals(0, CharSetUtils.count("", (String[]) null));
        assertEquals(0, CharSetUtils.count("", "a"));
        assertEquals(0, CharSetUtils.count("hello", (String[]) null));
        assertEquals(0, CharSetUtils.count("hello", (String) null));
        assertEquals(0, CharSetUtils.count("hello", ""));
        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
    }

    @Test
    void testCount_EmptySet() {
        assertEquals(0, CharSetUtils.count("hello"));
        assertEquals(0, CharSetUtils.count("hello", new String[0]));
        assertEquals(0, CharSetUtils.count("hello", new String[] {null}));
        assertEquals(0, CharSetUtils.count("hello", new String[] {null, ""}));
        assertEquals(0, CharSetUtils.count("hello", "", "", null));
        assertEquals(0, CharSetUtils.count(null));
        assertEquals(0, CharSetUtils.count(""));
    }

    @Test
    void testCount_MixedEmptyElementsIgnored() {
        assertEquals(2, CharSetUtils.count("hello", null, "l"));
        assertEquals(1, CharSetUtils.count("hello", "", "h"));
    }

    @Test
    void testCount_Duplicates() {
        assertEquals(2, CharSetUtils.count("hello", "l"));
        assertEquals(2, CharSetUtils.count("hello", "ll"));
        assertEquals(5, CharSetUtils.count("aaaaa", "a"));
        assertEquals(4, CharSetUtils.count("hello", "hel"));
        assertEquals(5, CharSetUtils.count("hello", "a-z"));
    }

    @Test
    void testCount_Ranges() {
        assertEquals(3, CharSetUtils.count("hello", "p-k"));
        assertEquals(6, CharSetUtils.count("a1b22c333", "0-9"));
        assertEquals(3, CharSetUtils.count("a1b22c333", "a-c"));
        assertEquals(2, CharSetUtils.count("a-b-c", "-"));
        assertEquals(3, CharSetUtils.count("a-b-c", "-a"));
        assertEquals(3, CharSetUtils.count("a-b-c", "a-"));
        assertEquals(1, CharSetUtils.count("a-b-c", "b-b"));
    }

    @Test
    void testCount_Negation() {
        assertEquals(2, CharSetUtils.count("hello", "^l-p"));
        assertEquals(1, CharSetUtils.count("hello", "^a-l"));
        assertEquals(3, CharSetUtils.count("hello", "^l"));
        assertEquals(5, CharSetUtils.count("hello", "^a"));
        assertEquals(0, CharSetUtils.count("hello", "^a-z"));
        assertEquals(2, CharSetUtils.count("^a^", "^"));
        assertEquals(2, CharSetUtils.count("^a^", "^", "x"));
        assertEquals(3, CharSetUtils.count("^a^", "a-z^"));
        assertEquals(1, CharSetUtils.count("^a^", "^^"));
    }

    @Test
    void testCount_MultipleSets() {
        assertEquals(3, CharSetUtils.count("hello", "h", "l"));
        assertEquals(4, CharSetUtils.count("hello", "he", "l"));
        assertEquals(6, CharSetUtils.count("abcxyz", "a-cx", "yz"));
        assertEquals(4, CharSetUtils.count("abcxyz", "a-cx"));
        assertEquals(3, CharSetUtils.count("abc", "a-cx"));
        assertEquals(1, CharSetUtils.count("x", "a-cx"));
    }

    @Test
    void testCount_NonAsciiAndWhitespace() {
        assertEquals(2, CharSetUtils.count("\u00e9t\u00e9", "\u00e9"));
        assertEquals(1, CharSetUtils.count("\u00e9t\u00e9", "t"));
        assertEquals(3, CharSetUtils.count(" a  b", " "));
        assertEquals(1, CharSetUtils.count("a\tb", "\t"));
        assertEquals(2, CharSetUtils.count("a\r\nb", "\r\n"));
    }

    @Test
    void testDelete_Javadoc() {
        assertNull(CharSetUtils.delete(null, (String[]) null));
        assertNull(CharSetUtils.delete(null, "a"));
        assertEquals("", CharSetUtils.delete("", (String[]) null));
        assertEquals("", CharSetUtils.delete("", "a"));
        assertEquals("hello", CharSetUtils.delete("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.delete("hello", (String) null));
        assertEquals("hello", CharSetUtils.delete("hello", ""));
        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));
    }

    @Test
    void testDelete_EmptySetReturnsSameInstance() {
        final String str = new String("hello");
        assertSame(str, CharSetUtils.delete(str, (String[]) null));
        assertSame(str, CharSetUtils.delete(str, (String) null));
        assertSame(str, CharSetUtils.delete(str, ""));
        assertSame(str, CharSetUtils.delete(str));
        assertSame(str, CharSetUtils.delete(str, new String[0]));
        assertSame(str, CharSetUtils.delete(str, new String[] {null}));
        assertSame(str, CharSetUtils.delete(str, new String[] {null, ""}));
        assertSame(str, CharSetUtils.delete(str, "", "", ""));
    }

    @Test
    void testDelete_NullAndEmptyString() {
        assertNull(CharSetUtils.delete(null));
        assertNull(CharSetUtils.delete(null, new String[0]));
        assertNull(CharSetUtils.delete(null, "a-z"));
        assertEquals("", CharSetUtils.delete(""));
        assertEquals("", CharSetUtils.delete("", "a-z"));
        assertEquals("", CharSetUtils.delete("", "^a"));
    }

    @Test
    void testDelete_MixedEmptyElementsIgnored() {
        assertEquals("eo", CharSetUtils.delete("hello", null, "hl"));
        assertEquals("eo", CharSetUtils.delete("hello", "", "hl", null));
    }

    @Test
    void testDelete_AllCharsDeleted() {
        assertEquals("", CharSetUtils.delete("hello", "a-z"));
        assertEquals("", CharSetUtils.delete("hello", "helo"));
        assertEquals("", CharSetUtils.delete("hello", "h", "e", "l", "o"));
        assertEquals("", CharSetUtils.delete("aaa", "a"));
        assertEquals("", CharSetUtils.delete("hello", "^x"));
    }

    @Test
    void testDelete_NothingDeleted() {
        assertEquals("hello", CharSetUtils.delete("hello", "x"));
        assertEquals("hello", CharSetUtils.delete("hello", "a-d"));
        assertEquals("hello", CharSetUtils.delete("hello", "0-9"));
    }

    @Test
    void testDelete_Ranges() {
        assertEquals("he", CharSetUtils.delete("hello", "l-p"));
        assertEquals("he", CharSetUtils.delete("hello", "p-l"));
        assertEquals("abc", CharSetUtils.delete("a1b2c3", "0-9"));
        assertEquals("abc", CharSetUtils.delete("a-b-c", "-"));
        assertEquals("bc", CharSetUtils.delete("a-b-c", "-a"));
        assertEquals("bc", CharSetUtils.delete("a-b-c", "-a", "-"));
        assertEquals("bc", CharSetUtils.delete("a-b-c", "-a-"));
        assertEquals("bc", CharSetUtils.delete("a-b-c", "a-"));
        assertEquals("-b-c", CharSetUtils.delete("a-b-c", "a"));
    }

    @Test
    void testDelete_Negation() {
        assertEquals("aa", CharSetUtils.delete("hello aa", "^a"));
        assertEquals("ll", CharSetUtils.delete("hello", "^l"));
        assertEquals("e", CharSetUtils.delete("hello", "^a-e"));
        assertEquals("", CharSetUtils.delete("hello", "^a-h", "^m-z"));
        assertEquals("hello", CharSetUtils.delete("hello", "^a-z"));
        assertEquals("abc", CharSetUtils.delete("abc123", "^a-c"));
        assertEquals("123", CharSetUtils.delete("abc123", "^0-9"));
    }

    @Test
    void testDelete_CaretLiteralAndDoubleCaret() {
        // a lone ^ is a literal caret
        assertEquals("ab", CharSetUtils.delete("a^b", "^"));
        // ^ as last char is a literal caret
        assertEquals("", CharSetUtils.delete("a^b", "a-z^"));
        assertEquals("1", CharSetUtils.delete("a^1b", "a-z^"));
        // ^ as its own varargs element is literal
        assertEquals("ab", CharSetUtils.delete("a^b", "x", "^"));
        // "^^a-c" negates only '^' and then adds the range a-c: everything except '^' is deleted
        assertEquals("^", CharSetUtils.delete("a^bz1", "^^a-c"));
    }

    @Test
    void testDelete_MultipleSets() {
        assertEquals("eo", CharSetUtils.delete("hello", "h", "l"));
        assertEquals("ho", CharSetUtils.delete("hello", "l", "e"));
        assertEquals("hello", CharSetUtils.delete("hello", "x", "y"));
        assertEquals("o", CharSetUtils.delete("hello", "h-e", "l"));
        assertEquals("def", CharSetUtils.delete("abcdef", "a-cx"));
        assertEquals("def", CharSetUtils.delete("abcxdef", "a-cx"));
        assertEquals("def", CharSetUtils.delete("abcdef", "a", "b", "c"));
    }

    @Test
    void testDelete_NonAsciiAndWhitespace() {
        assertEquals("caf", CharSetUtils.delete("caf\u00e9", "\u00e9"));
        assertEquals("cafe", CharSetUtils.delete("caf\u00e9e", "\u00e9"));
```

</details>


### `bash`

**Run maven test**

`$ cd /workspace && mvn -o test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Dcheckstyle.skip -Drat.skip -Djacoco.skip=true > /tmp/mvn.log 2>&1; echo exit $?; tail -30 /tmp/mvn.log`

```
exit 0
<shellId: 6 completed with exit code 0>
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java (lines 330-640)`

<details>
<summary>202 lines</summary>

```
        assertEquals("cafe", CharSetUtils.delete("caf\u00e9e", "\u00e9"));
        assertEquals("ab", CharSetUtils.delete("a b", " "));
        assertEquals("ab", CharSetUtils.delete(" a  b ", " "));
        assertEquals("ab", CharSetUtils.delete("a\tb\n", "\t\n"));
        assertEquals("ab", CharSetUtils.delete("a \t\r\nb", " \t\r\n"));
    }

    @Test
    void testKeep_Javadoc() {
        assertNull(CharSetUtils.keep(null, (String[]) null));
        assertNull(CharSetUtils.keep(null, "a"));
        assertEquals("", CharSetUtils.keep("", (String[]) null));
        assertEquals("", CharSetUtils.keep("", "a"));
        assertEquals("", CharSetUtils.keep("hello", (String[]) null));
        assertEquals("", CharSetUtils.keep("hello", (String) null));
        assertEquals("", CharSetUtils.keep("hello", ""));
        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));
    }

    @Test
    void testKeep_EmptySet() {
        assertEquals("", CharSetUtils.keep("hello"));
        assertEquals("", CharSetUtils.keep("hello", new String[0]));
        assertEquals("", CharSetUtils.keep("hello", new String[] {null}));
        assertEquals("", CharSetUtils.keep("hello", new String[] {null, ""}));
        assertEquals("", CharSetUtils.keep("hello", "", ""));
    }

    @Test
    void testKeep_NullAndEmptyString() {
        assertNull(CharSetUtils.keep(null));
        assertNull(CharSetUtils.keep(null, new String[0]));
        assertNull(CharSetUtils.keep(null, "a-z"));
        assertEquals("", CharSetUtils.keep(""));
        assertEquals("", CharSetUtils.keep("", "a-z"));
        assertEquals("", CharSetUtils.keep("", "^a"));
    }

    @Test
    void testKeep_MixedEmptyElementsIgnored() {
        assertEquals("hll", CharSetUtils.keep("hello", null, "hl"));
        assertEquals("hll", CharSetUtils.keep("hello", "", "hl", null));
    }

    @Test
    void testKeep_AllAndNone() {
        assertEquals("hello", CharSetUtils.keep("hello", "a-z"));
        assertEquals("hello", CharSetUtils.keep("hello", "helo"));
        assertEquals("", CharSetUtils.keep("hello", "x"));
        assertEquals("", CharSetUtils.keep("hello", "0-9"));
        assertEquals("", CharSetUtils.keep("hello", "^a-z"));
    }

    @Test
    void testKeep_Ranges() {
        assertEquals("llo", CharSetUtils.keep("hello", "l-p"));
        assertEquals("llo", CharSetUtils.keep("hello", "p-l"));
        assertEquals("123", CharSetUtils.keep("a1b2c3", "0-9"));
        assertEquals("--", CharSetUtils.keep("a-b-c", "-"));
        assertEquals("a--", CharSetUtils.keep("a-b-c", "-a"));
        assertEquals("a-", CharSetUtils.keep("a-", "-a"));
        assertEquals("-a-", CharSetUtils.keep("-a-", "a-"));
        assertEquals("a--", CharSetUtils.keep("a--b", "a-"));
    }

    @Test
    void testKeep_Negation() {
        assertEquals("hello", CharSetUtils.keep("hello", "^a"));
        assertEquals("heo", CharSetUtils.keep("hello", "^l"));
        assertEquals("hello", CharSetUtils.keep("hello", "^a-h", "^m-z"));
        assertEquals("123", CharSetUtils.keep("abc123", "^a-c"));
        assertEquals("abc", CharSetUtils.keep("abc123", "^0-9"));
        assertEquals("", CharSetUtils.keep("aaa", "^a"));
        assertEquals("o", CharSetUtils.keep("hello", "^a-n"));
    }

    @Test
    void testKeep_CaretLiteralAndDoubleCaret() {
        // a lone ^ is a literal caret
        assertEquals("^", CharSetUtils.keep("a^b", "^"));
        assertEquals("^^", CharSetUtils.keep("a^^b", "^"));
        // ^ as last char is a literal caret
        assertEquals("a^b", CharSetUtils.keep("a^b1", "a-z^"));
        // ^ as its own varargs element is literal
        assertEquals("a^", CharSetUtils.keep("a^b", "a", "^"));
        // "^^a-c" negates only '^' and then adds the range a-c: everything except '^' is kept
        assertEquals("abz1", CharSetUtils.keep("a^bz1", "^^a-c"));
    }

    @Test
    void testKeep_MultipleSets() {
        assertEquals("hll", CharSetUtils.keep("hello", "h", "l"));
        assertEquals("ell", CharSetUtils.keep("hello", "l", "e"));
        assertEquals("", CharSetUtils.keep("hello", "x", "y"));
        assertEquals("abcx", CharSetUtils.keep("abcxdef", "a-cx"));
        assertEquals("abc", CharSetUtils.keep("abcdef", "a", "b", "c"));
    }

    @Test
    void testKeep_NonAsciiAndWhitespace() {
        assertEquals("\u00e9", CharSetUtils.keep("caf\u00e9", "\u00e9"));
        assertEquals("\u00e9\u00e9", CharSetUtils.keep("\u00e9t\u00e9", "\u00e9"));
        assertEquals("  ", CharSetUtils.keep("a b c", " "));
        assertEquals(" ", CharSetUtils.keep("a b", " "));
        assertEquals("   ", CharSetUtils.keep(" a  b", " "));
        assertEquals("\t\n", CharSetUtils.keep("a\tb\nc", "\t\n"));
    }

    @Test
    void testSqueeze_Javadoc() {
        assertNull(CharSetUtils.squeeze(null, (String[]) null));
        assertNull(CharSetUtils.squeeze(null, "a"));
        assertEquals("", CharSetUtils.squeeze("", (String[]) null));
        assertEquals("", CharSetUtils.squeeze("", "a"));
        assertEquals("hello", CharSetUtils.squeeze("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.squeeze("hello", (String) null));
        assertEquals("hello", CharSetUtils.squeeze("hello", ""));
        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
    }

    @Test
    void testSqueeze_EmptySetReturnsSameInstance() {
        final String str = new String("aabbcc");
        assertSame(str, CharSetUtils.squeeze(str, (String[]) null));
        assertSame(str, CharSetUtils.squeeze(str, (String) null));
        assertSame(str, CharSetUtils.squeeze(str, ""));
        assertSame(str, CharSetUtils.squeeze(str));
        assertSame(str, CharSetUtils.squeeze(str, new String[0]));
        assertSame(str, CharSetUtils.squeeze(str, new String[] {null}));
        assertSame(str, CharSetUtils.squeeze(str, new String[] {null, ""}));
        assertSame(str, CharSetUtils.squeeze(str, "", "", null));
    }

    @Test
    void testSqueeze_NullAndEmptyString() {
        assertNull(CharSetUtils.squeeze(null));
        assertNull(CharSetUtils.squeeze(null, new String[0]));
        assertNull(CharSetUtils.squeeze(null, "a-z"));
        assertEquals("", CharSetUtils.squeeze(""));
        assertEquals("", CharSetUtils.squeeze("", "a-z"));
    }

    @Test
    void testSqueeze_MixedEmptyElementsIgnored() {
        assertEquals("helo", CharSetUtils.squeeze("hello", null, "l"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "", "l", null));
    }

    @Test
    void testSqueeze_OnlyCharsInSetAreSqueezed() {
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "c"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "a"));
        assertEquals("aabcc", CharSetUtils.squeeze("aabbcc", "b"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a-c"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a", "b", "c"));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "x"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "a", "x"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "h"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "l"));
        assertEquals("a", CharSetUtils.squeeze("aaaa", "a"));
        assertEquals("aaaa", CharSetUtils.squeeze("aaaa", "b"));
        assertEquals("a", CharSetUtils.squeeze("a", "a"));
    }

    @Test
    void testSqueeze_NonAdjacentRunsAreSqueezedSeparately() {
        assertEquals("aba", CharSetUtils.squeeze("aabaa", "a"));
        assertEquals("abab", CharSetUtils.squeeze("aabbaabb", "a-b"));
        assertEquals("abcabc", CharSetUtils.squeeze("aabbccaabbcc", "a-c"));
    }

    @Test
    void testSqueeze_Ranges() {
        assertEquals("helo", CharSetUtils.squeeze("hello", "p-k"));
        assertEquals("a1b2", CharSetUtils.squeeze("a11b22", "0-9"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-a"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "a-"));
        // "a-" is the literal chars 'a' and '-', so 'b' is not squeezed
        assertEquals("a-bb", CharSetUtils.squeeze("aa--bb", "a-"));
    }

    @Test
    void testSqueeze_Negation() {
        // "^a": every char except 'a' is in the set, so 'a' is left alone
        assertEquals("aabc", CharSetUtils.squeeze("aabbcc", "^a"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "^c"));
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "^a-b"));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "^a-c"));
        assertEquals("aaaa", CharSetUtils.squeeze("aaaa", "^a"));
        assertEquals("a", CharSetUtils.squeeze("aaaa", "^b"));
    }

    @Test
    void testSqueeze_CaretLiteralAndDoubleCaret() {
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "^"));
        assertEquals("a^^b", CharSetUtils.squeeze("a^^b", "a-z"));
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "a-z^"));
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "x", "^"));
        // "^^a-c" is everything except '^', plus a-c, so '^' is not squeezed but others are
        assertEquals("a^^b", CharSetUtils.squeeze("a^^b", "^^a-c"));
        assertEquals("ab1", CharSetUtils.squeeze("aabb11", "^^a-c"));
    }

    @Test
    void testSqueeze_MultipleSets() {
        assertEquals("helo", CharSetUtils.squeeze("hello", "x", "l"));
        assertEquals("abcxdd", CharSetUtils.squeeze("aabbccxxdd", "a-cx"));
        assertEquals("abcxdd", CharSetUtils.squeeze("aabbccxxdd", "a-c", "x"));
        assertEquals("abcxd", CharSetUtils.squeeze("aabbccxxdd", "a-c", "x", "d"));
    }

    @Test
    void testSqueeze_NonAsciiAndWhitespace() {
        assertEquals("caf\u00e9", CharSetUtils.squeeze("caf\u00e9\u00e9", "\u00e9"));
        assertEquals("a b", CharSetUtils.squeeze("a   b", " "));
        assertEquals("a  b", CharSetUtils.squeeze("a  b", "x"));
        assertEquals("a\nb", CharSetUtils.squeeze("a\n\n\nb", "\n"));
        assertEquals("a b c", CharSetUtils.squeeze("a   b    c", " "));
    }
}
```

</details>


### `bash`

**Check maven log**

`$ cd /workspace && ls -la /tmp/mvn.log; wc -l /tmp/mvn.log; grep -nE "Tests run|BUILD|ERROR|WARN.*CharSetUtils" /tmp/mvn.log | head -20`

```
-rw-r--r-- 1 agent agent 0 Dec  9 19:10 /tmp/mvn.log
0 /tmp/mvn.log
<shellId: 7 completed with exit code 0>
```


### `bash`

**Investigate mvn**

`$ cd /workspace && which mvn; type mvn; mvn -v 2>&1 | head; ls target; ls target/surefire-reports 2>/dev/null | grep -i CharSetUtils`

<details>
<summary>15 lines</summary>

```
/opt/bench/shims/mvn
mvn is /opt/bench/shims/mvn
3.9.16
antrun
apidocs
classes
generated-sources
generated-test-sources
maven-status
osgi
surefire-reports
test-classes
org.apache.commons.lang3.CharSetUtilsTest.txt
TEST-org.apache.commons.lang3.CharSetUtilsTest.xml
<shellId: 8 completed with exit code 0>
```

</details>


### `bash`

**Inspect shim and surefire report**

`$ cd /workspace && cat /opt/bench/shims/mvn | head -30; ls -la --time-style=full-iso target/surefire-reports/*CharSetUtilsTest*; cat target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt; date`

<details>
<summary>38 lines</summary>

```
#!/usr/bin/env bash
# Vendor-neutral command telemetry. Symlinked as mvn/git/java/javac ahead of the real
# binaries on PATH; logs one JSON line per invocation to $BENCH_OUT/commands.jsonl,
# then runs the real tool with identical argv, stdio and exit code.
# For mvn it also records per-test results of that run (from surefire XML reports written
# during the call) to $BENCH_OUT/test_results.jsonl: the red -> green trajectory of a trial.
name="$(basename "$0")"
real_path="$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '^/opt/bench/shims$' | paste -sd: -)"
real="$(PATH="$real_path" command -v "$name")"
start=$(date +%s%N)
PATH="$real_path" "$real" "$@"
rc=$?
end=$(date +%s%N)
if [ -n "${BENCH_OUT:-}" ] && [ -d "$BENCH_OUT" ]; then
  python3 - "$name" "$rc" "$start" "$end" "$PWD" "${BENCH_PHASE:-agent}" "$@" 2>/dev/null <<'PY'
import glob, json, os, sys
import xml.etree.ElementTree as ET
name, rc, start, end, cwd, phase, *argv = sys.argv[1:]
out = os.environ["BENCH_OUT"]
with open(os.path.join(out, "commands.jsonl"), "a") as f:
    f.write(json.dumps({"ts_ns": int(start), "duration_ms": (int(end) - int(start)) / 1e6, "tool": name,
                        "argv": argv, "exit_code": int(rc), "cwd": cwd, "phase": phase}) + "\n")
if name == "mvn":
    t0 = int(start) / 1e9
    classes, failed = [], []
    for x in glob.glob(os.path.join(cwd, "**/target/surefire-reports/TEST-*.xml"), recursive=True):
        try:
            if os.path.getmtime(x) < t0:
                continue                      # stale report from an earlier run
            r = ET.parse(x).getroot()
-rw-r--r-- 1 agent agent   333 2026-12-09 19:10:24.082209928 +0000 target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt
-rw-r--r-- 1 agent agent 13685 2026-12-09 19:10:24.145861662 +0000 target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 50, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.120 s -- in org.apache.commons.lang3.CharSetUtilsTest
Wed Dec  9 07:10:34 PM UTC 2026
<shellId: 9 completed with exit code 0>
```

</details>


### `bash`

**Verify header, whitespace, git state**

`$ cd /workspace && diff <(head -17 src/test/java/org/apache/commons/lang3/CharSetTest.java) <(head -17 src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java) && echo header-same; grep -c "assertNotEquals" src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java; grep -nP "\t| +$" src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java | head; git status --short; git diff --stat`

```
header-same
0
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 10 completed with exit code 0>
```


### Copilot

**No issues found.**

- **Test run:** `mvn -o test -Dtest=CharSetUtilsTest …` exited 0 but printed nothing to the console. I confirmed the result from the fresh surefire report written during that run: `Tests run: 50, Failures: 0, Errors: 0, Skipped: 0`.
- **Production code:** `git status` shows only the untracked `CharSetUtilsTest.java`, and `git diff` is empty, so no production code was modified.
- **Conventions:**
  - The first 17 lines (license header and package) are identical to `CharSetTest.java`.
  - The class is package-private, extends `AbstractLangTest`, and uses JUnit 5 `@Test`.
  - There are no unused imports; I checked that each of the 6 static assertion imports, `Constructor`, `Modifier` and `Test` is used.
  - The file has no tabs or trailing whitespace, and uses nothing beyond Java 8.
- **Coverage:**
  - The constructor is covered, with `@SuppressWarnings("deprecation")`, and `testClass` covers the class modifiers.
  - `containsAny`, `count`, `delete`, `keep` and `squeeze` each have a Javadoc-example test and tests for null or empty string and null, empty or mixed-empty set arrays.
  - Each method also has tests for plain ranges, reversed ranges (`p-k`, `e-a`), the leading and trailing `-` literals, and negation (`^a`, `^a-c`).
  - They also cover a lone `^`, `a-z^`, `^^a-c`, multiple set arguments, non-ASCII characters and whitespace.
  - `delete` and `squeeze` also assert that the same instance is returned when the set is empty, which the code does by returning `str`.
- **Correctness of expectations:** I checked the subtle cases against `CharSetUtils` and the `CharSet.add` parsing rules, and found none wrong or misleading.
  - `"^^a-c"` parses as "not `^`" plus the range a-c.
  - `"a-"` parses as the literals `a` and `-`.
  - `"^^"` parses as "not `^`", so `count("^a^", "^^")` is 1.
  - `keep` returns `""` when the set is empty, while `delete` and `squeeze` return the input unchanged.
  - `squeeze` leaves `bb` alone in `"aa--bb"` with `"a-"`.


---

<sub>4m 18s</sub>

### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 50 tests, and all of them pass. No production code changed.

The tests cover the deprecated public constructor, `containsAny`, `count`, `delete`, `keep` and `squeeze`. Each method gets its Javadoc examples, null and empty inputs, null/empty/mixed-empty set arrays, ranges (including reversed ones), negation (`^a`, `^a-c`, `^^a-c`), literal `^` and `-`, multiple sets, and non-ASCII and whitespace characters. `delete` and `squeeze` also assert that the same instance is returned when the set is empty. The file follows `CharSetTest` conventions (extends `AbstractLangTest`, JUnit 5, Java 8).

I ran `mvn -o test -Dtest=CharSetUtilsTest` with checkstyle, rat and jacoco skipped. It exited 0 and printed nothing; the surefire report shows 50 run, 0 failures, 0 errors, 0 skipped. An independent review found no issues and confirmed `git diff` is empty.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
