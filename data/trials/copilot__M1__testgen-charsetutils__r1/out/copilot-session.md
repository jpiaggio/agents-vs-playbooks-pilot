# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `d32e36e9-d533-4b95-8baf-6e8f905def0d`  
> - **Started:** 12/9/2026, 7:49:23 PM  
> - **Duration:** 4m 30s  
> - **Exported:** 12/9/2026, 7:53:54 PM  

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

<sub>5s</sub>

### `task` — Failed

**Executing task**

<details>
<summary>Arguments</summary>

```json
{
  "agent_type": "explorer",
  "description": "Investigate CharSetUtils",
  "prompt": "Read /workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java fully (and CharSet.java as needed). Return: every public method with signature, every branch, all Javadoc <pre> examples verbatim with expected results, and actual behaviours that differ from Javadoc (e.g. null/empty handling, varargs null/empty, set syntax). Also note the header/import style of an existing test such as src/test/java/org/apache/commons/lang3/CharSetTest.java. Read-only."
}
```

</details>

```
"name": Required
```


---

<sub>7s</sub>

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

**\*\*/CharSetUtils\*Test\*.java**

`"**/CharSetUtils*Test*.java"`

```
No files matched the pattern.
```


### `grep`

**CharSetUtils**

`"CharSetUtils" (src/test)`

```
No matches found.
```


### `grep`

**static .\* of\\(**

`"static .* of\(" (src/main/java/org/apache/commons/lang3/stream/Streams.java)`

<details>
<summary>76 matches</summary>

```
[grep content: 6 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3/stream; delimited groups]

Streams.java (6 match(es)):
  667-     /**
  668-      * Delegates to {@link Collection#stream()} or returns {@link Stream#empty()} if the collection is null.
  669-      *
  670-      * @param <E> the type of elements in the collection.
  671-      * @param collection the collection to stream or null.
  672-      * @return {@link Collection#stream()} or {@link Stream#empty()} if the collection is null.
  673-      * @since 3.13.0
  674-      */
  675:     public static <E> Stream<E> of(final Collection<E> collection) {
  676-         return collection == null ? Stream.empty() : collection.stream();
  677-     }
  678- 
  679-     /**
  680-      * Streams the elements of the given enumeration in order.
  681-      *
  682-      * @param <E> The enumeration element type.
  683-      * @param enumeration The enumeration to stream.
  684-      * @return a new stream.
  685-      * @since 3.13.0
  686-      */
  687:     public static <E> Stream<E> of(final Enumeration<E> enumeration) {
  688-         return StreamSupport.stream(new EnumerationSpliterator<>(Long.MAX_VALUE, Spliterator.ORDERED, enumeration), false);
  689-     }
  690- 
  691-     /**
  692-      * Creates a sequential stream on the given Iterable.
  693-      *
  694-      * @param <E> the type of elements in the Iterable.
  695-      * @param iterable the Iterable to stream or null.
  696-      * @return a new Stream or {@link Stream#empty()} if the Iterable is null.
  697-      * @since 3.13.0
  698-      */
  699:     public static <E> Stream<E> of(final Iterable<E> iterable) {
  700-         return iterable == null ? Stream.empty() : StreamSupport.stream(iterable.spliterator(), false);
  701-     }
  702- 
  703-     /**
  704-      * Creates a sequential stream on the given Iterator.
  705-      *
  706-      * @param <E> the type of elements in the Iterator.
  707-      * @param iterator the Iterator to stream or null.
  708-      * @return a new Stream or {@link Stream#empty()} if the Iterator is null.
  709-      * @since 3.13.0
  710-      */
  711:     public static <E> Stream<E> of(final Iterator<E> iterator) {
  712-         return iterator == null ? Stream.empty() : StreamSupport.stream(Spliterators.spliteratorUnknownSize(iterator, Spliterator.ORDERED), false);
  713-     }
  714- 
  715-     /**
  716-      * Returns the stream or {@link Stream#empty()} if the stream is null.
  717-      *
  718-      * @param <E> the type of elements in the collection.
  719-      * @param stream the stream to stream or null.
  720-      * @return the stream or {@link Stream#empty()} if the stream is null.
  721-      * @since 3.13.0
  722-      */
  723:     private static <E> Stream<E> of(final Stream<E> stream) {
  724-         return stream == null ? Stream.empty() : stream;
  725-     }
  726- 
  727-     /**
  728-      * Null-safe version of {@link Stream#of(Object[])}.
  729-      *
  730-      * @param <T> the type of stream elements.
  731-      * @param values the elements of the new stream, may be {@code null}.
  732-      * @return the new stream on {@code values} or {@link Stream#empty()}.
  733-      * @since 3.13.0
  734-      */
  735-     @SafeVarargs // Creating a stream from an array is safe
  736:     public static <T> Stream<T> of(final T... values) {
  737-         return values == null ? Stream.empty() : Stream.of(values);
  738-     }
  739- 
  740-     /**
```

</details>


### `glob`

**\*\*/\*CharSetUtils\***

`"**/*CharSetUtils*"`

```
./src/main/java/org/apache/commons/lang3/CharSetUtils.java
```


### `grep`

**CharSetUtils**

`"CharSetUtils" (src)`

<details>
<summary>20 matches</summary>

```
/workspace/src/changes/changes.xml
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java
/workspace/src/main/java/org/apache/commons/lang3/package-info.java
/workspace/src/site/resources/release-notes/RELEASE-NOTES-2.0.txt
/workspace/src/site/xdoc/upgradeto2_0.xml
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.1.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.0.txt
/workspace/src/site/xdoc/article2_4.xml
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


### Copilot

`CharSetUtils.java` has no test: there is no `CharSetUtilsTest` and nothing under `src/test` references `CharSetUtils`. Below is everything you asked for. I read the code and traced each documented example by hand; I did not run anything.

## CharSetUtils (`src/main/java/org/apache/commons/lang3/CharSetUtils.java`, 1–220)

- The class is `public class CharSetUtils` (not final).
- Its only import is `org.apache.commons.lang3.stream.Streams`.
- The class Javadoc says it "handles `null` input gracefully", with no exceptions for null input.

### Public methods

All five take `String... set`, and all use `deepEmpty(set)`, a private helper.

`deepEmpty(String[])` returns `Streams.of(strings).allMatch(StringUtils::isEmpty)`. `Streams.of(T...)` returns `Stream.empty()` for a null array. That makes `deepEmpty` true for:
- a null array,
- a zero-length array,
- an array whose elements are all null or `""`.

It is false as soon as one element is non-empty. For example, `{null, "a"}` and `{"", "a"}` are false, and `CharSet.add(null)` is a no-op.

**1. `public static boolean containsAny(final String str, final String... set)`** (line 53, `@since 3.2`)
- Branch 1: `StringUtils.isEmpty(str) || deepEmpty(set)` returns `false`.
- Branch 2: otherwise it builds `CharSet.getInstance(set)` and returns `true` on the first char where `chars.contains(c)`.
- Branch 3: if no char matches, it returns `false`.
- Javadoc `<pre>`:
```
CharSetUtils.containsAny(null, *)        = false
CharSetUtils.containsAny("", *)          = false
CharSetUtils.containsAny(*, null)        = false
CharSetUtils.containsAny(*, "")          = false
CharSetUtils.containsAny("hello", "k-p") = true
CharSetUtils.containsAny("hello", "a-d") = false
```
- `@return`: "whether or not the characters in the set are in the primary string".

**2. `public static int count(final String str, final String... set)`** (line 82)
- Branch 1: `isEmpty(str) || deepEmpty(set)` returns `0`.
- Branch 2: otherwise it counts the chars that are in the set.
- Javadoc `<pre>`:
```
CharSetUtils.count(null, *)        = 0
CharSetUtils.count("", *)          = 0
CharSetUtils.count(*, null)        = 0
CharSetUtils.count(*, "")          = 0
CharSetUtils.count("hello", "k-p") = 3
CharSetUtils.count("hello", "a-e") = 1
```
- `@return`: "the character count, zero if null string input".
- The "k-p" case counts `l`, `l` and `o`. The "a-e" case counts `e`.

**3. `public static String delete(final String str, final String... set)`** (line 124)
- Branch 1: `isEmpty(str) || deepEmpty(set)` returns `str` itself. That is `null` for null, `""` for empty, and the same instance otherwise.
- Branch 2: otherwise it returns `modify(str, set, false)`, which keeps the chars that are not in the set.
- Javadoc `<pre>`:
```
CharSetUtils.delete(null, *)        = null
CharSetUtils.delete("", *)          = ""
CharSetUtils.delete(*, null)        = *
CharSetUtils.delete(*, "")          = *
CharSetUtils.delete("hello", "hl")  = "eo"
CharSetUtils.delete("hello", "le")  = "ho"
```
- `@return`: "the modified String, `null` if null string input".

**4. `public static String keep(final String str, final String... set)`** (line 148, `@since 2.0`)
- Branch 1: `str == null` returns `null`.
- Branch 2: `str.isEmpty() || deepEmpty(set)` returns `StringUtils.EMPTY`.
- Branch 3: otherwise it returns `modify(str, set, true)`, which keeps the chars that are in the set.
- Javadoc `<pre>`:
```
CharSetUtils.keep(null, *)        = null
CharSetUtils.keep("", *)          = ""
CharSetUtils.keep(*, null)        = ""
CharSetUtils.keep(*, "")          = ""
CharSetUtils.keep("hello", "hl")  = "hll"
CharSetUtils.keep("hello", "le")  = "ell"
```
- `@return`: "the modified String, `null` if null string input".
- The contrast with `delete` is that an empty set returns `""` here but `str` there.

**5. `public static String squeeze(final String str, final String... set)`** (line 192)
- Branch 1: `isEmpty(str) || deepEmpty(set)` returns `str`.
- Branch 2: otherwise it scans with `lastChar`, `inChars` and `notInChars`, both of the latter initially null. The first char is always appended. For each later char `ch`:
  - If `ch == lastChar`:
    - if `inChars != null && ch == inChars`, skip it;
    - otherwise, if `notInChars == null || ch != notInChars`:
      - if `chars.contains(ch)`, set `inChars = ch` and skip it;
      - otherwise set `notInChars = ch` and fall through to append.
  - In every other case (`ch != lastChar`, or a repeat of a char already cached in `notInChars`), append `ch` and set `lastChar = ch`.
- Javadoc `<pre>`:
```
CharSetUtils.squeeze(null, *)        = null
CharSetUtils.squeeze("", *)          = ""
CharSetUtils.squeeze(*, null)        = *
CharSetUtils.squeeze(*, "")          = *
CharSetUtils.squeeze("hello", "k-p") = "helo"
CharSetUtils.squeeze("hello", "a-e") = "hello"
```
- `@return`: "the modified String, `null` if null string input".
- The Javadoc has no `@since`, and `@param set` is "the character set to use for manipulation, may be null".

**6. Deprecated constructor: `@Deprecated public CharSetUtils()`** (line 215)
- It is empty, with the note "TODO Make private in 4.0".
- Its Javadoc says to use `CharSetUtils.evaluateSet(null);`, which does not exist.

**Private helper `modify(String, String[], boolean expect)`** (line 163): it appends `chr` when `chars.contains(chr) == expect`. Its Javadoc says "@return the modified String, not null".

### Behaviours and Javadoc discrepancies

- All the documented examples match the code. I found no behavioural contradiction.
- Javadoc references to `evaluateSet` are stale, because that method doesn't exist. The real set syntax is in `CharSet.getInstance(String...)`, and each method's `@see` points there. In `containsAny` the `@see` tag comes before `@param`.
- Null, empty, or all-empty varargs all give the "empty set" result:
  - `count(s, (String[]) null)`, `count(s)` and `count(s, (String) null)` all return 0.
  - `delete` and `squeeze` return `str` unchanged.
  - `keep` returns `""`, even for a null or all-empty set.
  - `containsAny` returns false.
  - Calling `count("x", null)` passes a null array and gives a compiler warning about an inexact varargs call.
- A null or `""` element mixed with real ones is ignored, because `CharSet.add(null)` returns immediately and `""` adds nothing. For example, `count("abc", "", "a")` is 1.
- `delete` and `squeeze` return the same instance when the set is empty. `keep` returns `""` for an empty set and `null` only for null `str`.
- Processing is per `char` (UTF-16 unit), so there is no surrogate-pair awareness.

### Set syntax, from `CharSet.add` (`CharSet.java` 170–199) and `getInstance` (line 143)

- `getInstance(String...)` returns `null` for a null array. Because every `CharSetUtils` method checks `deepEmpty` first, that null is never reached.
- A single-element array that is a key in `COMMON` returns the shared constant (`EMPTY`, `ASCII_ALPHA`, and so on).
- Parsing is left to right with this precedence:
  1. A `^x-y` negated range needs a remaining length of at least 4.
  2. An `x-y` range needs a remaining length of at least 3 (`str.charAt(pos+1) == '-'`).
  3. A `^x` negated char needs a remaining length of at least 2.
  4. Otherwise, a single literal char.
- Edge cases from that:
  - A reversed range like `"e-a"` equals `"a-e"`.
  - A trailing `^` is literal.
  - A lone `-` is literal.
  - A trailing `-` is literal, as in `"a-"` (the chars `a` and `-`).
  - `"^^a-c"` is parsed as the negated range `^^-a`? No: the first rule needs `charAt(pos+2) == '-'`, and in `^^a-c` that position is `a`. So it parses as negated `^` plus the range `a-c`.
- Multiple array elements are merged as a union.
- Negation is per element and combined by OR in `contains`. For example, `"^a"` contains everything except `a`, and `"^a","b"` contains everything.

## Existing test header and import style (`CharSetTest.java`, 1–35)

The Apache licence block is a 17-line `/* ... */` comment. It is the wrapped variant ("Licensed to the Apache Software Foundation (ASF) under one / or more contributor license agreements...") and uses the `https://www.apache.org/licenses/LICENSE-2.0` URL. The code that follows is:

```java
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
    void testConstructor_String_combo() { ... }
```

The conventions are:
- JUnit 5 (Jupiter) with static imports of individual `Assertions` methods, listed alphabetically, with no wildcards.
- A blank line separates the static imports, `java.*` and `org.*`.
- The test class is package-private, extends `AbstractLangTest`, and uses 4-space indentation.
- Test methods are package-private `void`, annotated `@Test`, named `testXxx` or `testMethod_Param_variant`.
- The class Javadoc is `Tests {@link X}.`
- A `testClass` method checks `Modifier.isPublic` and `!isFinal`.

A new `CharSetUtilsTest` would sit in `src/test/java/org/apache/commons/lang3/`. It has no companion test to copy a constructor test from.


---

<sub>55s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 1-50)`

<details>
<summary>43 lines</summary>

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


### `glob`

**\*\*/CharSetUtilsTest.java**

`"**/CharSetUtilsTest.java"`

```
No files matched the pattern.
```


### `create`

**create a new file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
Created file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java with 18559 characters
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

**cd /workspace \&\& mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>\&1 | tail -60; ls target/surefire-reports | grep CharSetUtils; grep -h "Tests run" target/surefire-reports/\*CharSetUtilsTest.txt**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -60; ls target/surefire-reports | grep CharSetUtils; grep -h "Tests run" target/surefire-reports/*CharSetUtilsTest.txt`

<details>
<summary>10 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 11 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
ls: cannot access 'target/surefire-reports': No such file or directory
grep: target/surefire-reports/*CharSetUtilsTest.txt: No such file or directory
<shellId: 0 completed with exit code 2>
```

</details>


### `bash`

**cd /workspace \&\& grep -B2 -A3 "!?????" target/rat.txt | head -40; git status --short**

`$ cd /workspace && grep -B2 -A3 "!?????" target/rat.txt | head -40; git status --short`

<details>
<summary>19 lines</summary>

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
  AL    src/test/resources/java.policy
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 1 completed with exit code 0>
```

</details>


### Copilot

The RAT license check fails on existing files unrelated to my test (`.github/agents/*`, `AGENTS.md`, and so on). I'm re-running with the check skipped.

### `bash`

**cd /workspace \&\& mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>\&1 | tail -60; grep -h "Tests run" target/surefire-reports/\*CharSetUtilsTest.txt**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -60; grep -h "Tests run" target/surefire-reports/*CharSetUtilsTest.txt`

<details>
<summary>42 lines</summary>

```
[ERROR] Tests run: 43, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.334 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testContainsAny_Negation -- Time elapsed: 0.020 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <true> but was: <false>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertTrue.failNotTrue(AssertTrue.java:63)
	at org.junit.jupiter.api.AssertTrue.assertTrue(AssertTrue.java:36)
	at org.junit.jupiter.api.AssertTrue.assertTrue(AssertTrue.java:31)
	at org.junit.jupiter.api.Assertions.assertTrue(Assertions.java:183)
	at org.apache.commons.lang3.CharSetUtilsTest.testContainsAny_Negation(CharSetUtilsTest.java:115)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testKeep_MultipleSetsAreUnion -- Time elapsed: 0.015 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <hel> but was: <hell>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testKeep_MultipleSetsAreUnion(CharSetUtilsTest.java:314)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testContainsAny_Negation:115 expected: <true> but was: <false>
[ERROR]   CharSetUtilsTest.testKeep_MultipleSetsAreUnion:314 expected: <hel> but was: <hell>
[ERROR] Tests run: 43, Failures: 2, Errors: 0, Skipped: 0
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
Tests run: 43, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.334 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
<shellId: 2 completed with exit code 0>
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java (lines 108-120)`

<details>
<summary>12 lines</summary>

```
    @Test
    void testContainsAny_Negation() {
        assertTrue(CharSetUtils.containsAny("hello", "^l"));
        assertFalse(CharSetUtils.containsAny("llll", "^l"));
        assertTrue(CharSetUtils.containsAny("hello", "^a-c"));
        assertFalse(CharSetUtils.containsAny("abcabc", "^a-c"));
        assertTrue(CharSetUtils.containsAny("abc", "^a", "a"));
        assertTrue(CharSetUtils.containsAny("a", "^a", "b"));
        assertFalse(CharSetUtils.containsAny("a", "^a"));
    }

    @Test
    void testContainsAny_LiteralSpecials() {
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

**cd /workspace \&\& mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>\&1 | tail -30; grep -h "Tests run" target/surefire-reports/\*CharSetUtilsTest.txt; git status --short**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -30; grep -h "Tests run" target/surefire-reports/*CharSetUtilsTest.txt; git status --short`

```
Tests run: 43, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.332 s -- in org.apache.commons.lang3.CharSetUtilsTest
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 3 completed with exit code 0>
```


### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 43 `@Test` methods, and all 43 pass. I did not touch production code.

**Command:** `cd /workspace && mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false`

The command you gave fails before any test runs, because the `apache-rat-plugin` license check rejects 11 files that already exist. They are `.github/agents/*.md`, `.github/skills/*/SKILL.md` and `AGENTS.md`; none of them is my test file. I added `-Drat.skip=true` to get past it.

**Result:** Tests run: 43, Failures: 0, Errors: 0, Skipped: 0.

**Coverage:**
- **Class and constructor:** the class is public and not final. The deprecated constructor, under `@SuppressWarnings("deprecation")`, is called and checked to be public.
- **Per method:** each of `containsAny`, `count`, `delete`, `keep` and `squeeze` has tests for its Javadoc examples, null and empty input, ignored empty/null set elements, and several set arguments combined.
- **Per method, continued:** each also has tests for single characters, ranges including reversed ones, negation, and literal `^` and `-`.
- **Identity and `keep`:** `delete` and `squeeze` return the same string instance (`assertSame`) when the set is null or empty. `keep` returns `""` in that case.
- **Extra cases:** `count` is tested at 0, 1 and many. `delete` and `keep` are tested where the whole string goes or stays. `squeeze` is tested with multiple runs, for example `squeeze("aabbcc","a-b")="abcc"` and `squeeze("aabbaa","a")="abba"`.

**Two of my first expected values were wrong:**
- **`containsAny("a", "^a", "b")`:** this is `false`, not `true`. A negated set `^a` combined with `b` is a union of "everything except a" and "b", so `'a'` is not in it. The "contains everything" case you described holds for `"^a","a"`. The test asserts `false` for `"^a","b"` and `true` for `"^a","a"`.
- **`keep("hello","h","e","l")`:** this is `"hell"`, not `"hel"`, because both `l`s are kept.

Each expected value in the file was confirmed by running it.


---

<sub>3m 15s</sub>

### Copilot

Now independent review.

---

<sub>3m 17s</sub>

### task (Completed)

### `bash`

**Git status**

`$ cd /workspace && git status --short && git diff --stat && wc -l src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
437 src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 4 completed with exit code 0>
```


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

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

<details>
<summary>390 lines</summary>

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
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.lang.reflect.Modifier;

import org.junit.jupiter.api.Test;

/**
 * Tests {@link CharSetUtils}.
 */
class CharSetUtilsTest extends AbstractLangTest {

    @Test
    void testClass() {
        assertTrue(Modifier.isPublic(CharSetUtils.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSetUtils.class.getModifiers()));
    }

    @Test
    @SuppressWarnings("deprecation")
    void testConstructor() {
        assertNotNull(new CharSetUtils());
        assertTrue(Modifier.isPublic(CharSetUtils.class.getDeclaredConstructors()[0].getModifiers()));
    }

    @Test
    void testContainsAny_JavadocExamples() {
        assertFalse(CharSetUtils.containsAny(null, "a"));
        assertFalse(CharSetUtils.containsAny("", "a"));
        assertFalse(CharSetUtils.containsAny("a", (String[]) null));
        assertFalse(CharSetUtils.containsAny("a", ""));
        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
    }

    @Test
    void testContainsAny_NullAndEmpty() {
        assertFalse(CharSetUtils.containsAny((String) null, (String[]) null));
        assertFalse(CharSetUtils.containsAny((String) null, "a"));
        assertFalse(CharSetUtils.containsAny("", (String[]) null));
        assertFalse(CharSetUtils.containsAny("", "a"));
        assertFalse(CharSetUtils.containsAny("abc", (String[]) null));
        assertFalse(CharSetUtils.containsAny("abc"));
        assertFalse(CharSetUtils.containsAny("abc", new String[0]));
        assertFalse(CharSetUtils.containsAny("abc", ""));
        assertFalse(CharSetUtils.containsAny("abc", "", ""));
        assertFalse(CharSetUtils.containsAny("abc", (String) null));
        assertFalse(CharSetUtils.containsAny("abc", null, null));
        assertFalse(CharSetUtils.containsAny("abc", null, ""));
    }

    @Test
    void testContainsAny_IgnoresEmptyAndNullElements() {
        assertTrue(CharSetUtils.containsAny("abc", "", "a"));
        assertTrue(CharSetUtils.containsAny("abc", null, "a"));
        assertTrue(CharSetUtils.containsAny("abc", "a", null));
        assertFalse(CharSetUtils.containsAny("abc", "", "x"));
        assertFalse(CharSetUtils.containsAny("abc", null, "x"));
    }

    @Test
    void testContainsAny_MultipleSetsAreUnion() {
        assertTrue(CharSetUtils.containsAny("hello", "x", "o"));
        assertTrue(CharSetUtils.containsAny("hello", "x-z", "a-e"));
        assertFalse(CharSetUtils.containsAny("hello", "x", "y", "z"));
    }

    @Test
    void testContainsAny_SingleChars() {
        assertTrue(CharSetUtils.containsAny("a", "a"));
        assertFalse(CharSetUtils.containsAny("a", "b"));
        assertTrue(CharSetUtils.containsAny("a", "a-a"));
    }

    @Test
    void testContainsAny_Ranges() {
        assertTrue(CharSetUtils.containsAny("hello", "a-e"));
        assertTrue(CharSetUtils.containsAny("hello", "e-a"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
        assertFalse(CharSetUtils.containsAny("hello", "d-a"));
        assertTrue(CharSetUtils.containsAny("hello", "h-h"));
    }

    @Test
    void testContainsAny_Negation() {
        assertTrue(CharSetUtils.containsAny("hello", "^l"));
        assertFalse(CharSetUtils.containsAny("llll", "^l"));
        assertTrue(CharSetUtils.containsAny("hello", "^a-c"));
        assertFalse(CharSetUtils.containsAny("abcabc", "^a-c"));
        assertTrue(CharSetUtils.containsAny("abc", "^a", "a"));
        assertFalse(CharSetUtils.containsAny("a", "^a", "b"));
        assertTrue(CharSetUtils.containsAny("a", "^a", "a"));
        assertFalse(CharSetUtils.containsAny("a", "^a"));
    }

    @Test
    void testContainsAny_LiteralSpecials() {
        assertTrue(CharSetUtils.containsAny("a^b", "^"));
        assertFalse(CharSetUtils.containsAny("ab", "^"));
        assertTrue(CharSetUtils.containsAny("x-y", "a-"));
        assertTrue(CharSetUtils.containsAny("xay", "a-"));
        assertFalse(CharSetUtils.containsAny("xyz", "a-"));
        assertTrue(CharSetUtils.containsAny("x-y", "-"));
        assertFalse(CharSetUtils.containsAny("xyz", "-"));
    }

    @Test
    void testCount_JavadocExamples() {
        assertEquals(0, CharSetUtils.count(null, "a"));
        assertEquals(0, CharSetUtils.count("", "a"));
        assertEquals(0, CharSetUtils.count("a", (String[]) null));
        assertEquals(0, CharSetUtils.count("a", ""));
        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
    }

    @Test
    void testCount_NullAndEmpty() {
        assertEquals(0, CharSetUtils.count((String) null, (String[]) null));
        assertEquals(0, CharSetUtils.count((String) null, "a"));
        assertEquals(0, CharSetUtils.count("", (String[]) null));
        assertEquals(0, CharSetUtils.count("", "a"));
        assertEquals(0, CharSetUtils.count("abc", (String[]) null));
        assertEquals(0, CharSetUtils.count("abc"));
        assertEquals(0, CharSetUtils.count("abc", new String[0]));
        assertEquals(0, CharSetUtils.count("abc", ""));
        assertEquals(0, CharSetUtils.count("abc", "", ""));
        assertEquals(0, CharSetUtils.count("abc", (String) null));
        assertEquals(0, CharSetUtils.count("abc", null, null));
        assertEquals(0, CharSetUtils.count("abc", null, ""));
    }

    @Test
    void testCount_IgnoresEmptyAndNullElements() {
        assertEquals(1, CharSetUtils.count("abc", "", "a"));
        assertEquals(1, CharSetUtils.count("abc", null, "a"));
        assertEquals(1, CharSetUtils.count("abc", "a", null));
        assertEquals(0, CharSetUtils.count("abc", "", "x"));
    }

    @Test
    void testCount_MultipleSetsAreUnion() {
        assertEquals(3, CharSetUtils.count("hello", "h", "e", "o"));
        assertEquals(5, CharSetUtils.count("hello", "a-e", "h-o"));
        assertEquals(2, CharSetUtils.count("hello", "l", "l"));
    }

    @Test
    void testCount_ZeroOneMany() {
        assertEquals(0, CharSetUtils.count("hello", "x"));
        assertEquals(1, CharSetUtils.count("hello", "h"));
        assertEquals(2, CharSetUtils.count("hello", "l"));
        assertEquals(5, CharSetUtils.count("aaaaa", "a"));
        assertEquals(1, CharSetUtils.count("a", "a"));
        assertEquals(0, CharSetUtils.count("a", "b"));
    }

    @Test
    void testCount_Ranges() {
        assertEquals(1, CharSetUtils.count("hello", "e-a"));
        assertEquals(3, CharSetUtils.count("hello", "p-k"));
        assertEquals(5, CharSetUtils.count("hello", "a-z"));
    }

    @Test
    void testCount_Negation() {
        assertEquals(3, CharSetUtils.count("hello", "^l"));
        assertEquals(0, CharSetUtils.count("llll", "^l"));
        assertEquals(3, CharSetUtils.count("hello", "^a-k"));
        assertEquals(5, CharSetUtils.count("hello", "^a-c"));
        assertEquals(5, CharSetUtils.count("hello", "^a", "a"));
        assertEquals(5, CharSetUtils.count("hello", "^h", "h"));
    }

    @Test
    void testCount_LiteralSpecials() {
        assertEquals(2, CharSetUtils.count("a^b^", "^"));
        assertEquals(4, CharSetUtils.count("a-b-a", "a-"));
        assertEquals(2, CharSetUtils.count("a-b-a", "-"));
    }

    @Test
    void testDelete_JavadocExamples() {
        assertNull(CharSetUtils.delete(null, "a"));
        assertEquals("", CharSetUtils.delete("", "a"));
        assertEquals("abc", CharSetUtils.delete("abc", (String[]) null));
        assertEquals("abc", CharSetUtils.delete("abc", ""));
        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));
    }

    @Test
    void testDelete_NullAndEmpty() {
        assertNull(CharSetUtils.delete((String) null, (String[]) null));
        assertNull(CharSetUtils.delete((String) null, "a"));
        assertEquals("", CharSetUtils.delete("", (String[]) null));
        assertEquals("", CharSetUtils.delete("", "a"));
        final String str = new String("abc");
        assertSame(str, CharSetUtils.delete(str, (String[]) null));
        assertSame(str, CharSetUtils.delete(str));
        assertSame(str, CharSetUtils.delete(str, new String[0]));
        assertSame(str, CharSetUtils.delete(str, ""));
        assertSame(str, CharSetUtils.delete(str, "", ""));
        assertSame(str, CharSetUtils.delete(str, (String) null));
        assertSame(str, CharSetUtils.delete(str, null, null));
        assertSame(str, CharSetUtils.delete(str, null, ""));
    }

    @Test
    void testDelete_IgnoresEmptyAndNullElements() {
        assertEquals("bc", CharSetUtils.delete("abc", "", "a"));
        assertEquals("bc", CharSetUtils.delete("abc", null, "a"));
        assertEquals("bc", CharSetUtils.delete("abc", "a", null));
        assertEquals("abc", CharSetUtils.delete("abc", "", "x"));
    }

    @Test
    void testDelete_MultipleSetsAreUnion() {
        assertEquals("o", CharSetUtils.delete("hello", "h", "e", "l"));
        assertEquals("", CharSetUtils.delete("hello", "a-f", "g-z"));
    }

    @Test
    void testDelete_WholeStringAndSingleChars() {
        assertEquals("", CharSetUtils.delete("hello", "a-z"));
        assertEquals("", CharSetUtils.delete("aaa", "a"));
        assertEquals("", CharSetUtils.delete("a", "a"));
        assertEquals("b", CharSetUtils.delete("b", "a"));
        assertEquals("hello", CharSetUtils.delete("hello", "x-z"));
    }

    @Test
    void testDelete_Ranges() {
        assertEquals("hllo", CharSetUtils.delete("hello", "a-e"));
        assertEquals("hllo", CharSetUtils.delete("hello", "e-a"));
        assertEquals("he", CharSetUtils.delete("hello", "k-p"));
    }

    @Test
    void testDelete_Negation() {
        assertEquals("ll", CharSetUtils.delete("hello", "^l"));
        assertEquals("", CharSetUtils.delete("hello", "^x"));
        assertEquals("hello", CharSetUtils.delete("hello", "^a-z"));
        assertEquals("e", CharSetUtils.delete("hello", "^a-f"));
        assertEquals("", CharSetUtils.delete("hello", "^a", "a"));
    }

    @Test
    void testDelete_LiteralSpecials() {
        assertEquals("ab", CharSetUtils.delete("a^b^", "^"));
        assertEquals("b", CharSetUtils.delete("a-b-a", "a-"));
        assertEquals("aba", CharSetUtils.delete("a-b-a", "-"));
    }

    @Test
    void testKeep_JavadocExamples() {
        assertNull(CharSetUtils.keep(null, "a"));
        assertEquals("", CharSetUtils.keep("", "a"));
        assertEquals("", CharSetUtils.keep("abc", (String[]) null));
        assertEquals("", CharSetUtils.keep("abc", ""));
        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));
    }

    @Test
    void testKeep_NullAndEmpty() {
        assertNull(CharSetUtils.keep((String) null, (String[]) null));
        assertNull(CharSetUtils.keep((String) null, "a"));
        assertEquals("", CharSetUtils.keep("", (String[]) null));
        assertEquals("", CharSetUtils.keep("", "a"));
        assertEquals("", CharSetUtils.keep("abc", (String[]) null));
        assertEquals("", CharSetUtils.keep("abc"));
        assertEquals("", CharSetUtils.keep("abc", new String[0]));
        assertEquals("", CharSetUtils.keep("abc", ""));
        assertEquals("", CharSetUtils.keep("abc", "", ""));
        assertEquals("", CharSetUtils.keep("abc", (String) null));
        assertEquals("", CharSetUtils.keep("abc", null, null));
        assertEquals("", CharSetUtils.keep("abc", null, ""));
    }

    @Test
    void testKeep_IgnoresEmptyAndNullElements() {
        assertEquals("a", CharSetUtils.keep("abc", "", "a"));
        assertEquals("a", CharSetUtils.keep("abc", null, "a"));
        assertEquals("a", CharSetUtils.keep("abc", "a", null));
        assertEquals("", CharSetUtils.keep("abc", "", "x"));
    }

    @Test
    void testKeep_MultipleSetsAreUnion() {
        assertEquals("hell", CharSetUtils.keep("hello", "h", "e", "l"));
        assertEquals("hello", CharSetUtils.keep("hello", "a-f", "g-z"));
    }

    @Test
    void testKeep_WholeStringAndSingleChars() {
        assertEquals("hello", CharSetUtils.keep("hello", "a-z"));
        assertEquals("aaa", CharSetUtils.keep("aaa", "a"));
        assertEquals("a", CharSetUtils.keep("a", "a"));
        assertEquals("", CharSetUtils.keep("b", "a"));
        assertEquals("", CharSetUtils.keep("hello", "x-z"));
    }

    @Test
    void testKeep_Ranges() {
        assertEquals("e", CharSetUtils.keep("hello", "a-e"));
        assertEquals("e", CharSetUtils.keep("hello", "e-a"));
        assertEquals("llo", CharSetUtils.keep("hello", "k-p"));
    }

    @Test
    void testKeep_Negation() {
        assertEquals("heo", CharSetUtils.keep("hello", "^l"));
        assertEquals("hello", CharSetUtils.keep("hello", "^x"));
        assertEquals("", CharSetUtils.keep("hello", "^a-z"));
        assertEquals("hllo", CharSetUtils.keep("hello", "^a-f"));
        assertEquals("hello", CharSetUtils.keep("hello", "^a", "a"));
    }

    @Test
    void testKeep_LiteralSpecials() {
        assertEquals("^^", CharSetUtils.keep("a^b^", "^"));
        assertEquals("a--a", CharSetUtils.keep("a-b-a", "a-"));
        assertEquals("--", CharSetUtils.keep("a-b-a", "-"));
    }

    @Test
    void testSqueeze_JavadocExamples() {
        assertNull(CharSetUtils.squeeze(null, "a"));
        assertEquals("", CharSetUtils.squeeze("", "a"));
        assertEquals("aabb", CharSetUtils.squeeze("aabb", (String[]) null));
        assertEquals("aabb", CharSetUtils.squeeze("aabb", ""));
        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
    }

    @Test
    void testSqueeze_NullAndEmpty() {
        assertNull(CharSetUtils.squeeze((String) null, (String[]) null));
        assertNull(CharSetUtils.squeeze((String) null, "a"));
        assertEquals("", CharSetUtils.squeeze("", (String[]) null));
        assertEquals("", CharSetUtils.squeeze("", "a"));
        final String str = new String("aabbcc");
        assertSame(str, CharSetUtils.squeeze(str, (String[]) null));
        assertSame(str, CharSetUtils.squeeze(str));
        assertSame(str, CharSetUtils.squeeze(str, new String[0]));
        assertSame(str, CharSetUtils.squeeze(str, ""));
        assertSame(str, CharSetUtils.squeeze(str, "", ""));
        assertSame(str, CharSetUtils.squeeze(str, (String) null));
        assertSame(str, CharSetUtils.squeeze(str, null, null));
        assertSame(str, CharSetUtils.squeeze(str, null, ""));
    }

    @Test
    void testSqueeze_IgnoresEmptyAndNullElements() {
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "", "a"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", null, "a"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "a", null));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "", "x"));
    }

    @Test
    void testSqueeze_MultipleSetsAreUnion() {
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a", "b"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a", "b", "c"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a-b", "c"));
    }

    @Test
    void testSqueeze_Runs() {
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a-b"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a-c"));
        assertEquals("abc", CharSetUtils.squeeze("aaabbbccc", "a-c"));
        assertEquals("a", CharSetUtils.squeeze("aaa", "a"));
        assertEquals("aaa", CharSetUtils.squeeze("aaa", "b"));
        assertEquals("abba", CharSetUtils.squeeze("aabbaa", "a"));
        assertEquals("aba", CharSetUtils.squeeze("aabbaa", "a-b"));
        assertEquals("abbbba", CharSetUtils.squeeze("aaabbbbaaa", "a"));
        assertEquals("abab", CharSetUtils.squeeze("abab", "a-b"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "l"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "h"));
    }

    @Test
    void testSqueeze_SingleChars() {
        assertEquals("a", CharSetUtils.squeeze("a", "a"));
        assertEquals("a", CharSetUtils.squeeze("a", "b"));
        assertEquals("a", CharSetUtils.squeeze("aa", "a"));
        assertEquals("aa", CharSetUtils.squeeze("aa", "b"));
    }

    @Test
    void testSqueeze_Ranges() {
        assertEquals("helo", CharSetUtils.squeeze("hello", "p-k"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "e-a"));
    }

    @Test
    void testSqueeze_Negation() {
        assertEquals("hello", CharSetUtils.squeeze("hello", "^l"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "^a-k"));
        assertEquals("aabc", CharSetUtils.squeeze("aabbcc", "^a"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "^a", "a"));
        assertEquals("a", CharSetUtils.squeeze("aaa", "^b"));
    }

    @Test
    void testSqueeze_LiteralSpecials() {
        assertEquals("a^b^", CharSetUtils.squeeze("a^^b^^", "^"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-"));
        assertEquals("a-bb", CharSetUtils.squeeze("aa--bb", "a-"));
    }
}
```

</details>


### `bash`

**Compare header, run tests**

`$ cd /workspace && head -20 src/test/java/org/apache/commons/lang3/CharSetTest.java; (mvn -o -q test -Dtest=CharSetUtilsTest -Drat.skip -Dcheckstyle.skip -Dpmd.skip -Danimal.sniffer.skip -Djacoco.skip=false 2>&1 | tail -40)`

<details>
<summary>20 lines</summary>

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
<shellId: 5 completed with exit code 0>
```

</details>


### `bash`

**Check results and coverage tooling**

`$ cd /workspace && git status --short; ls target/surefire-reports | grep CharSetUtils; grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2; ls target/site/jacoco 2>/dev/null | head -3; ls ~/.m2/repository/org/jacoco 2>/dev/null; ls ~/.m2/repository/org/pitest 2>/dev/null`

<details>
<summary>10 lines</summary>

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
org.apache.commons.lang3.CharSetUtilsTest.txt
TEST-org.apache.commons.lang3.CharSetUtilsTest.xml
<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report.xsd" version="3.0.2" name="org.apache.commons.lang3.CharSetUtilsTest" time="0.25" tests="43" errors="0" skipped="0" failures="0">
jacoco-maven-plugin
org.jacoco.agent
org.jacoco.build
org.jacoco.core
org.jacoco.report
<shellId: 6 completed with exit code 2>
```

</details>


### `bash`

**Try jacoco coverage**

`$ cd /workspace && (mvn -o -q jacoco:prepare-agent surefire:test -Dtest=CharSetUtilsTest jacoco:report -Drat.skip 2>&1 | tail -15); ls target/site/jacoco 2>/dev/null | head; ls target/jacoco* 2>/dev/null`

<details>
<summary>12 lines</summary>

```
index.html
jacoco.csv
jacoco-resources
jacoco-sessions.html
jacoco.xml
org.apache.commons.lang3
org.apache.commons.lang3.arch
org.apache.commons.lang3.builder
org.apache.commons.lang3.compare
org.apache.commons.lang3.concurrent
target/jacoco.exec
<shellId: 7 completed with exit code 0>
```

</details>


### `bash`

**Coverage for CharSetUtils**

`$ cd /workspace && grep "CharSetUtils," target/site/jacoco/jacoco.csv; ls -la target/jacoco.exec; git status --short`

```
Apache Commons Lang,org.apache.commons.lang3,CharSetUtils,0,233,0,48,0,56,0,32,0,8
-rw-r--r-- 1 agent agent 114126 Dec  9 19:53 target/jacoco.exec
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 8 completed with exit code 0>
```


### `bash`

**Run rat and checkstyle**

`$ cd /workspace && (mvn -o -q apache-rat:check checkstyle:check 2>&1 | tail -15); git status --short`

<details>
<summary>9 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (default-cli) on project commons-lang3: Too many files with unapproved license: 11 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 9 completed with exit code 0>
```

</details>


### `bash`

**Inspect RAT report and checkstyle**

`$ cd /workspace && grep -n "^ *!\?[A-Z?]* .*\(src/\|CharSetUtils\)" target/rat.txt | head -20; grep -c CharSetUtilsTest target/rat.txt; (mvn -o -q checkstyle:check 2>&1 | tail -8)`

<details>
<summary>30 lines</summary>

```
69:  AL    src/test/resources/java.policy
70:  AL    src/test/java/org/apache/commons/lang3/ArraySorterTest.java
71:  AL    src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java
72:  AL    src/test/java/org/apache/commons/lang3/mutable/PrintAtomicVsMutable.java
73:  AL    src/test/java/org/apache/commons/lang3/mutable/MutableDoubleTest.java
74:  AL    src/test/java/org/apache/commons/lang3/mutable/MutableShortTest.java
75:  AL    src/test/java/org/apache/commons/lang3/mutable/MutableBooleanTest.java
76:  AL    src/test/java/org/apache/commons/lang3/mutable/MutableLongTest.java
77:  AL    src/test/java/org/apache/commons/lang3/mutable/MutableFloatTest.java
78:  AL    src/test/java/org/apache/commons/lang3/mutable/MutableByteTest.java
79:  AL    src/test/java/org/apache/commons/lang3/mutable/MutableIntTest.java
80:  AL    src/test/java/org/apache/commons/lang3/mutable/MutableObjectTest.java
81:  AL    src/test/java/org/apache/commons/lang3/LocaleUtilsTest.java
82:  AL    src/test/java/org/apache/commons/lang3/CharSetTest.java
83:  AL    src/test/java/org/apache/commons/lang3/ClassLoaderUtilsTest.java
84:  AL    src/test/java/org/apache/commons/lang3/CharUtilsPerfRun.java
85:  AL    src/test/java/org/apache/commons/lang3/ConversionTest.java
86:  AL    src/test/java/org/apache/commons/lang3/ClassUtilsOssFuzzTest.java
87:  AL    src/test/java/org/apache/commons/lang3/SystemUtilsTest.java
88:  AL    src/test/java/org/apache/commons/lang3/StringsTest.java
1
[ERROR] 
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/PluginResolutionException
<shellId: 10 completed with exit code 0>
```

</details>


### `bash`

**Check RAT status of new file**

`$ cd /workspace && grep -n "CharSetUtilsTest" target/rat.txt; grep -n "^ *!" target/rat.txt | head -15`

<details>
<summary>13 lines</summary>

```
197:  AL    src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
55: !????? .github/agents/tester.agent.md
56: !????? .github/agents/reviewer.agent.md
57: !????? .github/agents/implementer.agent.md
58: !????? .github/agents/explorer.agent.md
59: !????? .github/agents/orchestrator.agent.md
60: !????? .github/skills/code-review/SKILL.md
61: !????? .github/skills/test-writing/SKILL.md
62: !????? .github/skills/feature/SKILL.md
63: !????? .github/skills/bugfix/SKILL.md
64: !????? .github/skills/refactor/SKILL.md
66: !????? AGENTS.md
<shellId: 11 completed with exit code 0>
```

</details>


### Copilot

**Verdict: I found no defects.** There is nothing to fix at any severity.

**Evidence**
- `git status --short` shows only `?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`. No production code is modified or staged. I ran Maven, which writes only to `target/`.
- `mvn -o test -Dtest=CharSetUtilsTest` passes with 43 tests, 0 failures, 0 errors and 0 skipped.
- Apache RAT classifies the new file as `AL` (approved license). Its 11 unapproved files are all pre-existing and unrelated, such as `.github/agents/*`, `AGENTS.md` and `.github/skills/*`.
- Checkstyle could not run offline because its plugin could not be resolved, so I did not run it.
- JaCoCo reported 0 covered lines for `CharSetUtils`, so I could not use it to confirm coverage. This looks like an agent or argLine problem in my invocation, not a test problem. The coverage conclusions below come from tracing the code by hand.

**Conventions**
- The license header matches `CharSetTest.java`.
- The class is package-private and extends `AbstractLangTest`.
- Imports are explicit, with no wildcards, and all of them are used.
- There are no Java 9+ constructs.
- The one local, `final String str`, is declared final.

**Coverage and branches**
- **`containsAny` and `count`:**
  - Null `str`, empty `str`, null array, empty varargs, `""`, `(String) null`, and all-null or all-empty sets all return false or 0.
  - Mixed empty/null elements, union of several sets, ranges (forward, reversed, single-character like `a-a`), negation and literal `^` and `-` are covered.
- **`delete`:**
  - It uses `assertSame` on the pass-through paths (null set, empty set, `""`, `null, null`, `null, ""`). That kills a mutation that returns a copy.
  - The other cases mirror `containsAny` and `count`.
- **`keep`:**
  - It covers null `str` returning null, empty `str` returning `""`, and `deepEmpty` returning `""`.
  - The other cases mirror `delete`.
- **`squeeze`:** I traced these branches by hand.
  - `inChars != null && ch == inChars`: reached by `"aaa"` with `"a"`.
  - `notInChars == null` path: reached by `"hello"` with `"h"`.
  - `ch == notInChars` skip path: reached by `"aaabbbbaaa"` with `"a"`, where `bbbb` leaves `notInChars` set.
  - `notInChars != null && ch != notInChars` with `contains` true: reached by `"aabbcc"` with `"^a"`, which gives `"aabc"`. This kills the mutation that drops the `ch != notInChars` guard.
  - Resetting `lastChar` and `inChars` across runs: reached by `"aabbaa"` with `"a"` and with `"a-b"`.
- **Class and constructor:** `testClass` and `testConstructor` check the public modifier and the deprecated constructor.

**Optional gaps (nice-to-have, not defects)**
- Nothing tests supplementary or surrogate characters, which `CharSet` does not support anyway. Nothing tests case sensitivity either, for example `containsAny("A", "a")`.
- `testClass` asserts that `CharSetUtils` is not final. That pins current behaviour, which is intentional here but would need updating in 4.0.
- `new String("abc")` is used to get a distinct instance for `assertSame`. A static-analysis tool may flag it, but it compiles and passes.


---

<sub>4m 30s</sub>

### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 43 tests, and all 43 pass. No production code changed.

- **Coverage:** every public method of `CharSetUtils` is covered. That means `containsAny`, `count`, `delete`, `keep` and `squeeze`, plus the deprecated constructor and the class modifiers.
- **Inputs:** each method is tested with null and empty strings and null, empty and all-empty sets. Every Javadoc `<pre>` example is an assertion, as are ranges (including reversed ones), negation (`^a`, `^a-c`), literal `^` and `-`, and multiple set arguments. `squeeze` is tested on each of its code paths.
- **Verification:** `mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false` runs 43 tests with 0 failures.
- **Review:** an independent review found no defects.

I added `-Drat.skip=true` because without it the license check fails on 11 existing files unrelated to this change (`.github/agents/*.md`, `.github/skills/*/SKILL.md` and `AGENTS.md`). The new file has a valid license header.

I did not run Checkstyle; the plugin could not be resolved offline.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
