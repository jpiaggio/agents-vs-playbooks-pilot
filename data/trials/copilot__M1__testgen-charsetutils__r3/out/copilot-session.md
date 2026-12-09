# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `e6b3312f-fe5c-4edb-9877-9c872b388c8f`  
> - **Started:** 12/9/2026, 7:14:55 PM  
> - **Duration:** 4m 56s  
> - **Exported:** 12/9/2026, 7:19:52 PM  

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

<sub>2s</sub>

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

### Copilot

Delegating exploration first.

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

**src/test/java/org/apache/commons/lang3/CharSet\*Test.java**

`"src/test/java/org/apache/commons/lang3/CharSet*Test.java"`

```
./src/test/java/org/apache/commons/lang3/CharSetTest.java
```


### `glob`

**src/test/java/org/apache/commons/lang3/CharSetUtils\*Test.java**

`"src/test/java/org/apache/commons/lang3/CharSetUtils*Test.java"`

```
No files matched the pattern.
```


### `grep`

**static CharRange|public boolean contains|negated|if \\(|return**

`"static CharRange|public boolean contains|negated|if \(|return " (src/main/java/org/apache/commons/lang3/CharRange.java)`

<details>
<summary>73 matches</summary>

```
[grep content: 71 matches across 1 file(s) under src/main/java/org/apache/commons/lang3; delimited groups]

CharRange.java (71 match(es)):
  25:  * A contiguous range of characters, optionally negated.
  56:             if (range.negated) {
  57:                 if (range.start == 0) {
  58:                     if (range.end == Character.MAX_VALUE) {
  75:          * @return {@code true} if the iterator has yet to reach the character date
  79:             return hasNext;
  85:          * @return {@link Character} for the next character
  89:             if (!hasNext) {
  94:             return Character.valueOf(cur);
  101:             if (range.negated) {
  102:                 if (current == Character.MAX_VALUE) {
  104:                 } else if (current + 1 == range.start) {
  105:                     if (range.end == Character.MAX_VALUE) {
  113:             } else if (current < range.end) {
  146:      * @return the new CharRange object
  149:     public static CharRange is(final char ch) {
  150:         return new CharRange(ch, ch, false);
  161:      * @return the new CharRange object
  164:     public static CharRange isIn(final char start, final char end) {
  165:         return new CharRange(start, end, false);
  169:      * Constructs a negated {@link CharRange} over a single character.
  171:      * <p>A negated range includes everything except that defined by the
  175:      * @return the new CharRange object
  178:     public static CharRange isNot(final char ch) {
  179:         return new CharRange(ch, ch, true);
  183:      * Constructs a negated {@link CharRange} over a set of characters.
  185:      * <p>A negated range includes everything except that defined by the
  193:      * @return the new CharRange object
  196:     public static CharRange isNotIn(final char start, final char end) {
  197:         return new CharRange(start, end, true);
  207:     private final boolean negated;
  216:      * <p>A negated range includes everything except that defined by the
  224:      * @param negated  true to express everything except the range
  226:     private CharRange(char start, char end, final boolean negated) {
  227:         if (start > end) {
  235:         this.negated = negated;
  243:      * @return {@code true} if this range contains the input character
  245:     public boolean contains(final char ch) {
  246:         return (ch >= start && ch <= end) != negated;
  254:      * @return {@code true} if this range entirely contains the input range
  257:     public boolean contains(final CharRange range) {
  259:         if (negated) {
  260:             if (range.negated) {
  261:                 return start >= range.start && end <= range.end;
  263:             return range.end < start || range.start > end;
  265:         if (range.negated) {
  266:             return start == 0 && end == Character.MAX_VALUE;
  268:         return start <= range.start && end >= range.end;
  277:      * @return true if equal
  281:         if (obj == this) {
  282:             return true;
  284:         if (!(obj instanceof CharRange)) {
  285:             return false;
  288:         return start == other.start && end == other.end && negated == other.negated;
  294:      * @return the end char (inclusive)
  297:         return this.end;
  304:      * @return the start char (inclusive)
  307:         return this.start;
  313:      * @return a suitable hashCode
  317:         return 83 + start + 7 * end + (negated ? 1 : 0);
  321:      * Is this {@link CharRange} negated.
  323:      * <p>A negated range includes everything except that defined by the
  326:      * @return {@code true} if negated
  329:         return negated;
  336:      * @return an iterator to the chars represented by this range
  341:         return new CharacterIterator(this);
  347:      * @return string representation of this range
  351:         if (iToString == null) {
  353:             if (isNegated()) {
  357:             if (start != end) {
  363:         return iToString;
```

</details>


### `grep`

**CharSetUtils**

`"CharSetUtils" (src/test)`

```
No matches found.
```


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

**\*\*/\*CharSetUtils\***

`"**/*CharSetUtils*"`

```
./src/main/java/org/apache/commons/lang3/CharSetUtils.java
```


### `grep`

**CharSetUtils**

`"CharSetUtils"`

<details>
<summary>21 matches</summary>

```
./RELEASE-NOTES.txt
./src/changes/changes.xml
./src/main/java/org/apache/commons/lang3/CharSetUtils.java
./src/main/java/org/apache/commons/lang3/package-info.java
./src/site/xdoc/upgradeto2_0.xml
./src/site/resources/release-notes/RELEASE-NOTES-2.0.txt
./src/site/xdoc/article2_4.xml
./src/site/resources/release-notes/RELEASE-NOTES-3.8.1.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.3.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.9.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.2.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.8.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.0.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.2.1.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.5.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.4.txt
./src/site/resources/lang2-lang3-clirr-report.html
./src/site/resources/release-notes/RELEASE-NOTES-3.6.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.7.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.3.2.txt
./src/site/resources/release-notes/RELEASE-NOTES-3.3.1.txt
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java (lines 17-60)`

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


### `grep`

**static \<T> Stream\<T> of\\(final T\\.\\.\\.**

`"static <T> Stream<T> of\(final T\.\.\." (src/main/java/org/apache/commons/lang3/stream/Streams.java)`

```
src/main/java/org/apache/commons/lang3/stream/Streams.java:736:    public static <T> Stream<T> of(final T... values) {
src/main/java/org/apache/commons/lang3/stream/Streams.java-737-        return values == null ? Stream.empty() : Stream.of(values);
src/main/java/org/apache/commons/lang3/stream/Streams.java-738-    }
src/main/java/org/apache/commons/lang3/stream/Streams.java-739-
```


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharRange.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharRange.java (lines 224-248)`

<details>
<summary>22 lines</summary>

```
     * @param negated  true to express everything except the range
     */
    private CharRange(char start, char end, final boolean negated) {
        if (start > end) {
            final char temp = start;
            start = end;
            end = temp;
        }

        this.start = start;
        this.end = end;
        this.negated = negated;
    }

    // Contains
    /**
     * Is the character specified contained in this range.
     *
     * @param ch  the character to check
     * @return {@code true} if this range contains the input character
     */
    public boolean contains(final char ch) {
        return (ch >= start && ch <= end) != negated;
    }
```

</details>


### `grep`

**^ (public|private) |^ (if|return)|\<pre>|\</pre>**

`"^    (public|private) |^        (if|return)|<pre>|</pre>" (src/main/java/org/apache/commons/lang3/CharSetUtils.java)`

<details>
<summary>33 matches</summary>

```
[grep content: 31 matches across 1 file(s) under src/main/java/org/apache/commons/lang3; delimited groups]

CharSetUtils.java (31 match(es)):
  38:      * <pre>
  45:      * </pre>
  53:     public static boolean containsAny(final String str, final String... set) {
  54:         if (StringUtils.isEmpty(str) || deepEmpty(set)) {
  63:         return false;
  70:      * <pre>
  77:      * </pre>
  84:     public static int count(final String str, final String... set) {
  85:         if (StringUtils.isEmpty(str) || deepEmpty(set)) {
  95:         return count;
  105:     private static boolean deepEmpty(final String[] strings) {
  106:         return Streams.of(strings).allMatch(StringUtils::isEmpty);
  113:      * <pre>
  120:      * </pre>
  127:     public static String delete(final String str, final String... set) {
  128:         if (StringUtils.isEmpty(str) || deepEmpty(set)) {
  131:         return modify(str, set, false);
  138:      * <pre>
  145:      * </pre>
  153:     public static String keep(final String str, final String... set) {
  154:         if (str == null) {
  157:         if (str.isEmpty() || deepEmpty(set)) {
  160:         return modify(str, set, true);
  171:     private static String modify(final String str, final String[] set, final boolean expect) {
  180:         return buffer.toString();
  187:      * <pre>
  194:      * </pre>
  201:     public static String squeeze(final String str, final String... set) {
  202:         if (StringUtils.isEmpty(str) || deepEmpty(set)) {
  231:         return buffer.toString();
  244:     public CharSetUtils() {
```

</details>


### Copilot

# `CharSetUtils` and `CharSet` investigation (read-only)

**Test coverage:** there is no `CharSetUtilsTest` in this checkout. `**/*CharSetUtils*` matches only the main source file, and no file under `src/test` mentions `CharSetUtils`. `CharSetTest` exists and covers `CharSet` only.

## `CharSetUtils.java` (`src/main/java/org/apache/commons/lang3/CharSetUtils.java`)

The class is `public class CharSetUtils` (not final). Its class Javadoc says null input is handled gracefully and that no exception is thrown for null input. It is marked `#ThreadSafe#`.

### Public methods

All of these are static, except the constructor.

**`boolean containsAny(String str, String... set)`** (lines 53–63, `@since 3.2`)
- Guard at line 54: `StringUtils.isEmpty(str) || deepEmpty(set)` returns `false`.
- Otherwise it builds `CharSet.getInstance(set)`, loops over `str.toCharArray()` and returns `true` on the first `chars.contains(c)`.
- Javadoc `<pre>` (verbatim):
```
CharSetUtils.containsAny(null, *)        = false
CharSetUtils.containsAny("", *)          = false
CharSetUtils.containsAny(*, null)        = false
CharSetUtils.containsAny(*, "")          = false
CharSetUtils.containsAny("hello", "k-p") = true
CharSetUtils.containsAny("hello", "a-d") = false
```
- `@param str` "String to look for characters in, may be null". `@param set` "String[] set of characters to identify, may be null". `@return` "whether or not the characters in the set are in the primary string".

**`int count(String str, String... set)`** (lines 84–95)
- Guard at line 85: empty `str` or `deepEmpty(set)` returns `0`.
- Otherwise it counts each char for which `chars.contains(c)` is true.
- Javadoc `<pre>`:
```
CharSetUtils.count(null, *)        = 0
CharSetUtils.count("", *)          = 0
CharSetUtils.count(*, null)        = 0
CharSetUtils.count(*, "")          = 0
CharSetUtils.count("hello", "k-p") = 3
CharSetUtils.count("hello", "a-e") = 1
```
- `@return` "the character count, zero if null string input".

**`String delete(String str, String... set)`** (lines 127–131)
- Guard at line 128: empty `str` or `deepEmpty(set)` returns `str` unchanged. That means null stays null and "" stays "".
- Otherwise it calls `modify(str, set, false)`, which keeps the chars that are not in the set.
- Javadoc `<pre>`:
```
CharSetUtils.delete(null, *)        = null
CharSetUtils.delete("", *)          = ""
CharSetUtils.delete(*, null)        = *
CharSetUtils.delete(*, "")          = *
CharSetUtils.delete("hello", "hl")  = "eo"
CharSetUtils.delete("hello", "le")  = "ho"
```
- `@return` "the modified String, `null` if null string input".

**`String keep(String str, String... set)`** (lines 153–160, `@since 2.0`)
- Guard 1, line 154: `str == null` returns `null`.
- Guard 2, line 157: `str.isEmpty() || deepEmpty(set)` returns `StringUtils.EMPTY`.
- Otherwise it calls `modify(str, set, true)`.
- Javadoc `<pre>`:
```
CharSetUtils.keep(null, *)        = null
CharSetUtils.keep("", *)          = ""
CharSetUtils.keep(*, null)        = ""
CharSetUtils.keep(*, "")          = ""
CharSetUtils.keep("hello", "hl")  = "hll"
CharSetUtils.keep("hello", "le")  = "ell"
```

**`String squeeze(String str, String... set)`** (lines 201–231)
- Guard at line 202: empty `str` or `deepEmpty(set)` returns `str` unchanged.
- It appends `chrs[0]` first, then loops from index 1.
- `lastChar` is the last char appended. `inChars` and `notInChars` are single-slot caches of the last char found in or not in the set.
- Branch logic for each `ch`:
  - If `ch == lastChar`: skip it when it equals `inChars`.
  - Otherwise, if `notInChars == null || ch != notInChars`, test `chars.contains(ch)`. If true, set `inChars = ch` and skip it. If false, set `notInChars = ch` and fall through to append.
  - Everything else is appended, and `lastChar` is updated.
- Javadoc opens with "Squeezes any repetitions of a character that is mentioned in the supplied set."
- Javadoc `<pre>`:
```
CharSetUtils.squeeze(null, *)        = null
CharSetUtils.squeeze("", *)          = ""
CharSetUtils.squeeze(*, null)        = *
CharSetUtils.squeeze(*, "")          = *
CharSetUtils.squeeze("hello", "k-p") = "helo"
CharSetUtils.squeeze("hello", "a-e") = "hello"
```
- Tracing "hello" with "k-p": the second `l` equals the last char and is in the set, so it is dropped, giving "helo". Tracing it with "a-e": `l` is not in the set, so `notInChars` is set and `l` is appended, giving "hello".

**`@Deprecated public CharSetUtils()`** (line 244)
- Javadoc: "CharSetUtils instances should NOT be constructed in standard programming. Instead, the class should be used as `CharSetUtils.evaluateSet(null);`." It also says the constructor is public to permit tools that require a JavaBean instance. Its `@deprecated` tag reads "TODO Make private in 4.0."

### Private helpers
- **`deepEmpty(String[])`** (lines 105–106): `Streams.of(strings).allMatch(StringUtils::isEmpty)`.
  - `Streams.of(null)` returns `Stream.empty()` (Streams.java:737), so a null array gives `true`.
  - An empty varargs array also gives `true`.
  - An array whose elements are all null or "" gives `true`.
  - A mix such as `{null, "a"}` gives `false`.
- **`modify(str, set, expect)`** (lines 171–180): it appends each char where `chars.contains(chr) == expect`. `delete` passes `false` and `keep` passes `true`.

## Surprising behaviour and Javadoc mismatches

1. Javadoc references a method that doesn't exist. Every method says "see evaluateSet", and the constructor Javadoc suggests `CharSetUtils.evaluateSet(null)`. There is no `evaluateSet`. The real reference is `CharSet#getInstance(String...)`, which the `@see` tags point to.
2. `keep(*, null)` and `keep(*, "")` return `""`. `delete` and `squeeze` return `str` for the same inputs. This matches the Javadoc, but the asymmetry is easy to miss.
3. Null, empty, or all-empty varargs are treated the same, so no `CharSet` is built.
   - `CharSetUtils.count("x", (String) null)` passes a single null element and also hits `deepEmpty`.
   - A bare `null` argument becomes a null array, which also gives `true`.
4. The union semantics of negation can surprise:
   - A negated element matches nearly everything.
   - `delete("abc", "^a")` removes everything except `a`.
   - `delete("abc", "^a", "b")` still removes almost everything, because `^a` already covers `b`.
5. Chars are UTF-16 code units, not code points, so surrogate pairs are handled per char.
6. `squeeze` matches the Javadoc. The two-slot cache is safe because set membership is a pure function of the char.
7. `count` says "zero if null string input" but also returns 0 for an empty set.
8. `CharSet.getInstance(set)` returns null only for a null array, and `CharSetUtils` never passes one because `deepEmpty` catches it first.

## `CharSet.java` set syntax

**`getInstance(String... setStrs)`** (lines ~108–118):
- A null array returns `null`.
- A single-element array is looked up in `COMMON`, which holds `null`, `""`, `a-zA-Z`, `A-Za-z`, `a-z`, `A-Z` and `0-9`, and returns the shared instance if found.
- Otherwise it builds `new CharSet(setStrs)`.
- Documented contract: "All CharSet objects returned by this method will be immutable."

**`add(String)`** parses left to right at each `pos`, trying these branches in order:
1. `remainder >= 4 && charAt(pos)=='^' && charAt(pos+2)=='-'` adds `CharRange.isNotIn(c1, c3)` and advances by 4.
2. `remainder >= 3 && charAt(pos+1)=='-'` adds `CharRange.isIn(c0, c2)` and advances by 3.
3. `remainder >= 2 && charAt(pos)=='^'` adds `CharRange.isNot(c1)` and advances by 2.
4. Otherwise it adds `CharRange.is(c0)` and advances by 1.

A null string is ignored. This order matches the Javadoc's "matching order".

**`CharRange`** swaps `start` and `end` if they are in the wrong order (lines 226–236). `contains` is `(ch >= start && ch <= end) != negated` (line 246). `CharSet.contains` is an `anyMatch` over the ranges, so negated and plain ranges are unioned.

### Edge cases from the code
- A lone `"^"`, or a trailing `^` as in `"a-z^"`, has remainder 1, so it is a literal `^`. This is the documented way to include a literal caret.
- `getInstance("^", "a-c")` treats each element separately, so `^` is a literal.
- `"^^a-c"` is not a negated `^` plus a range.
  - At pos 0 the branches go: 1 fails because `charAt(2)=='a'`, 2 fails because `charAt(1)=='^'`, and 3 matches, giving `isNot('^')`.
  - Then `a-c` is parsed as a range.
  - The result is the union of "not `^`" and `a-c`.
  - The Javadoc claim `contains('a')` true and `contains('^')` false holds, but `contains('z')` is also true.
- `"^-a"` is not a negated `-` and `a`. Branch 1 needs 4 chars, and branch 2 matches `charAt(1)=='-'`, so it is the plain range `^`..`a` (0x5E–0x61).
- A leading `-`, as in `"-a"`, is a literal `-`.
- A trailing `-`, as in `"a-"`, is a literal `-`.
- `"a-c-e"` becomes the range `a-c`, then the literals `-` and `e`.
- `"--a"` is the range `-`..`a`.
- `"a--"` is the range `a`..`-`, which is swapped to `-`..`a`.
- `"^a-"` is the negated `a` plus a literal `-`.
- `"abc"` and `"a-c"` are not `equals`. Equality compares the ranges as defined, and the Javadoc says so.

## Test reference

Nothing tests `CharSetUtils` directly. For convention, use `src/test/java/org/apache/commons/lang3/CharSetTest.java`:
- It has the ASF license header with the "ASF licenses this file to you" wording and ends with `under the License.`.
- It declares `package org.apache.commons.lang3;`.
- It uses static imports from `org.junit.jupiter.api.Assertions` (`assertEquals`, `assertFalse`, `assertNotEquals`, `assertNull`, `assertSame`, `assertTrue`), then `java.lang.reflect.Modifier`, then `org.junit.jupiter.api.Test`.
- The class Javadoc is `/** Tests {@link CharSet}. */`. The class is package-private: `class CharSetTest extends AbstractLangTest`.
- Methods are package-private `@Test void testXxx()` with no `public`.
- It begins with `testClass()`, which checks the `Modifier` flags: public and not final.

`AbstractLangTest` is a public class whose `@AfterEach after()` asserts that the `ToStringStyle` registry is empty.


---

<sub>1m 9s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 1-70)`

<details>
<summary>60 lines</summary>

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

**src/test/java/org/apache/commons/lang3/CharSetUtils\***

`"src/test/java/org/apache/commons/lang3/CharSetUtils*"`

```
No files matched the pattern.
```


### `bash`

**Inspect CharSet.getInstance and add null handling**

`$ cd /workspace && grep -n "public static CharSet getInstance" -A22 src/main/java/org/apache/commons/lang3/CharSet.java | head -60; grep -n "void add" -A12 src/main/java/org/apache/commons/lang3/CharSet.java | head -30`

<details>
<summary>37 lines</summary>

```
152:    public static CharSet getInstance(final String... setStrs) {
153-        if (setStrs == null) {
154-            return null;
155-        }
156-        if (setStrs.length == 1) {
157-            final CharSet common = COMMON.get(setStrs[0]);
158-            if (common != null) {
159-                return common;
160-            }
161-        }
162-        return new CharSet(setStrs);
163-    }
164-
165-    /** The set of CharRange objects. */
166-    private final Set<CharRange> set = Collections.synchronizedSet(new HashSet<>());
167-
168-    /**
169-     * Constructs a new CharSet using the set syntax.
170-     * Each string is merged in with the set.
171-     *
172-     * @param set  Strings to merge into the initial set
173-     * @throws NullPointerException if set is {@code null}
174-     */
184:    protected void add(final String str) {
185-        if (str == null) {
186-            return;
187-        }
188-
189-        final int len = str.length();
190-        int pos = 0;
191-        while (pos < len) {
192-            final int remainder = len - pos;
193-            if (remainder >= 4 && str.charAt(pos) == '^' && str.charAt(pos + 2) == '-') {
194-                // negated range
195-                set.add(CharRange.isNotIn(str.charAt(pos + 1), str.charAt(pos + 3)));
196-                pos += 4;
<shellId: 0 completed with exit code 0>
```

</details>


### `create`

**create a new file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
Created file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java with 19884 characters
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

**Run CharSetUtilsTest and CharSetTest**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest,CharSetTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -60; ls target/surefire-reports | grep CharSet`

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
ls: cannot access 'target/surefire-reports': No such file or directory
<shellId: 1 completed with exit code 1>
```

</details>


### `bash`

**Inspect RAT report**

`$ cd /workspace && grep -n "^ *!\?\(UN\|\!\)" target/rat.txt | head -20; grep -n "Unapproved" -A15 target/rat.txt | head -30; git status --short`

<details>
<summary>13 lines</summary>

```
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
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 2 completed with exit code 0>
```

</details>


### `bash`

**Run tests skipping RAT**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest,CharSetTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -60; ls target/surefire-reports | grep CharSet`

<details>
<summary>45 lines</summary>

```
[ERROR] Tests run: 37, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.172 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testCount_MultipleSetsAndRepeats -- Time elapsed: 0.055 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <5> but was: <4>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount_MultipleSetsAndRepeats(CharSetUtilsTest.java:148)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testSqueeze_Runs -- Time elapsed: 0.004 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <abcc> but was: <abccc>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testSqueeze_Runs(CharSetUtilsTest.java:394)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testCount_MultipleSetsAndRepeats:148 expected: <5> but was: <4>
[ERROR]   CharSetUtilsTest.testSqueeze_Runs:394 expected: <abcc> but was: <abccc>
[ERROR] Tests run: 52, Failures: 2, Errors: 0, Skipped: 0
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
org.apache.commons.lang3.CharSetTest.txt
org.apache.commons.lang3.CharSetUtilsTest.txt
TEST-org.apache.commons.lang3.CharSetTest.xml
TEST-org.apache.commons.lang3.CharSetUtilsTest.xml
<shellId: 3 completed with exit code 0>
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

**Rerun tests and summarize reports**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest,CharSetTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -30; echo exit=$?; grep -h "tests=" target/surefire-reports/TEST-*CharSet*.xml | grep -o 'testsuite [^>]*' | grep -o 'name="[^"]*"\|tests="[0-9]*"\|errors="[0-9]*"\|failures="[0-9]*"\|skipped="[0-9]*"' | tr '\n' ' '; git status --short`

<details>
<summary>30 lines</summary>

```
[ERROR] Tests run: 37, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.397 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testCount_MultipleSetsAndRepeats -- Time elapsed: 0.123 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <4> but was: <3>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount_MultipleSetsAndRepeats(CharSetUtilsTest.java:151)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testCount_MultipleSetsAndRepeats:151 expected: <4> but was: <3>
[ERROR] Tests run: 52, Failures: 1, Errors: 0, Skipped: 0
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
exit=0
name="org.apache.commons.lang3.CharSetTest" tests="15" errors="0" skipped="0" failures="0" name="org.apache.commons.lang3.CharSetUtilsTest" tests="37" errors="0" skipped="0" failures="1" ?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 4 completed with exit code 0>
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java (lines 144-162)`

<details>
<summary>17 lines</summary>

```
    }

    @Test
    void testCount_MultipleSetsAndRepeats() {
        assertEquals(4, CharSetUtils.count("hello", "h", "l", "o", "x"));
        assertEquals(5, CharSetUtils.count("hello", "h", "e", "l", "o"));
        assertEquals(4, CharSetUtils.count("hello", "hl", "e"));
        assertEquals(4, CharSetUtils.count("hello", "h", "l"));
        // overlapping sets are a union, characters are not counted twice
        assertEquals(2, CharSetUtils.count("hello", "l", "l"));
        assertEquals(2, CharSetUtils.count("hello", "l-l", "l"));
        assertEquals(5, CharSetUtils.count("aaaaa", "a"));
        assertEquals(6, CharSetUtils.count("banana", "a-b", "n"));
        assertEquals(1, CharSetUtils.count("a", "a"));
        assertEquals(0, CharSetUtils.count("a", "b"));
        assertEquals(0, CharSetUtils.count("hello", "x-z"));
    }

    @Test
```

</details>


### Copilot

Line 151 is my own arithmetic error again: "hello" with h and l gives h+l+l = 3, not 4.

### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**Rerun tests and summarize**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest,CharSetTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -30; echo "mvn exit=${PIPESTATUS[0]}"; grep -ho '<testsuite [^>]*' target/surefire-reports/TEST-*CharSet*.xml | grep -o ' name="[^"]*"\| tests="[0-9]*"\| errors="[0-9]*"\| failures="[0-9]*"\| skipped="[0-9]*"' | tr '\n' ' '; git status --short`

```
mvn exit=0
 name="org.apache.commons.lang3.CharSetTest"  tests="15"  errors="0"  skipped="0"  failures="0"  name="org.apache.commons.lang3.CharSetUtilsTest"  tests="37"  errors="0"  skipped="0"  failures="0" ?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 5 completed with exit code 0>
```


### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 37 `@Test` methods, and all 37 pass along with the 15 in `CharSetTest`. No production code was changed.

**Command run**
`mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest,CharSetTest -Dsurefire.failIfNoSpecifiedTests=false`

The command you gave, without `-Drat.skip=true`, fails before any test runs. The `apache-rat-plugin` check reports unapproved licenses on 11 files that already exist: `AGENTS.md`, `.github/agents/*.agent.md` and `.github/skills/*/SKILL.md`. None of them are mine, and I didn't touch them. If you want the plain command to work, those files need license headers or a RAT exclusion.

**Results** (from `target/surefire-reports`, exit code 0, no output)

| Class | Tests | Failures | Errors | Skipped |
|---|---|---|---|---|
| `CharSetUtilsTest` | 37 | 0 | 0 | 0 |
| `CharSetTest` | 15 | 0 | 0 | 0 |

**What the tests cover**
- **Class setup:** header and conventions are copied from `CharSetTest`. `testClass` checks the class is public and non-final, and `testConstructor` calls the deprecated constructor under `@SuppressWarnings("deprecation")`.
- **Javadoc examples:** every example for `containsAny`, `count`, `delete`, `keep` and `squeeze` is an assertion.
- **Null and empty sets:** `null`, `""`, `new String[0]` and varargs of only null or empty elements. `delete` and `squeeze` also check the same instance is returned with `assertSame`.
- **Mixed null element:** a `null` or `""` alongside a real set, for example `{null, "a"}`.
- **Set syntax:**
  - ranges, including a single-char range (`"e-e"`) and a reversed range (`"e-a"`);
  - negation (`"^a"`, `"^a-c"`);
  - a leading `-` (`"-a"`), a trailing `-` (`"a-"`) and a lone `-`;
  - a lone literal `^`;
  - multiple set arguments combined as a union, for example `delete("hello","h","l")` = `"eo"`.
- **`delete`/`keep`:** removing or keeping everything and nothing.
- **`count`:** several set arguments and repeated characters.
- **`squeeze`:** the runs and edge cases you listed.
- **Unicode:** `é` (`\u00e9`) and the range `\u00e0-\u00ff` for all five methods. I didn't test supplementary characters.

Three of my first-draft expectations were wrong. In each case the production behaviour was reasonable, so I fixed the test:
- `count("hello","h","l","o","x")` is 4, not 5, because `e` isn't in any set.
- `count("hello","h","l")` is 3, not 4.
- `squeeze("aaabbbccc","a","b")` is `"abccc"`, not `"abcc"`, because `c` isn't in the set.

I did not run any mutation checks against the production code, so the claim that the assertions would catch `==`/`!=` or off-by-one changes is untested.


---

<sub>4m 18s</sub>

### task (Completed)

### `bash`

**Git status**

`$ cd /workspace && git status --short && git diff --stat && wc -l src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
436 src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 6 completed with exit code 0>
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
<summary>394 lines</summary>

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

    private static final String E_ACUTE = "\u00e9";

    @Test
    void testClass() {
        assertTrue(Modifier.isPublic(CharSetUtils.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSetUtils.class.getModifiers()));
    }

    @Test
    @SuppressWarnings("deprecation")
    void testConstructor() {
        assertNotNull(new CharSetUtils());
    }

    @Test
    void testContainsAny_Javadoc() {
        assertFalse(CharSetUtils.containsAny(null, (String[]) null));
        assertFalse(CharSetUtils.containsAny(null, ""));
        assertFalse(CharSetUtils.containsAny(null, "a-e"));
        assertFalse(CharSetUtils.containsAny("", (String[]) null));
        assertFalse(CharSetUtils.containsAny("", ""));
        assertFalse(CharSetUtils.containsAny("", "a-e"));
        assertFalse(CharSetUtils.containsAny("hello", (String[]) null));
        assertFalse(CharSetUtils.containsAny("hello", (String) null));
        assertFalse(CharSetUtils.containsAny("hello", ""));
        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
    }

    @Test
    void testContainsAny_EmptyAndNullSets() {
        assertFalse(CharSetUtils.containsAny("hello"));
        assertFalse(CharSetUtils.containsAny("hello", new String[0]));
        assertFalse(CharSetUtils.containsAny("hello", "", ""));
        assertFalse(CharSetUtils.containsAny("hello", null, null));
        assertFalse(CharSetUtils.containsAny("hello", null, ""));
        assertFalse(CharSetUtils.containsAny(null));
        assertFalse(CharSetUtils.containsAny(""));
    }

    @Test
    void testContainsAny_MixedNullAndRealSet() {
        assertTrue(CharSetUtils.containsAny("abc", null, "a"));
        assertTrue(CharSetUtils.containsAny("abc", "a", null));
        assertTrue(CharSetUtils.containsAny("abc", "", "c"));
        assertFalse(CharSetUtils.containsAny("abc", null, "z"));
    }

    @Test
    void testContainsAny_SetSyntax() {
        assertTrue(CharSetUtils.containsAny("hello", "h"));
        assertTrue(CharSetUtils.containsAny("hello", "o"));
        assertTrue(CharSetUtils.containsAny("hello", "e-e"));
        assertTrue(CharSetUtils.containsAny("hello", "a-e"));
        assertTrue(CharSetUtils.containsAny("hello", "e-a"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
        assertFalse(CharSetUtils.containsAny("hello", "x-z"));
        assertTrue(CharSetUtils.containsAny("hello", "^h"));
        assertFalse(CharSetUtils.containsAny("hhh", "^h"));
        assertFalse(CharSetUtils.containsAny("hello", "^a-z"));
        assertTrue(CharSetUtils.containsAny("hello", "^a-g"));
        assertTrue(CharSetUtils.containsAny("a-b", "-"));
        assertFalse(CharSetUtils.containsAny("ab", "-"));
        assertTrue(CharSetUtils.containsAny("a^b", "^"));
        assertFalse(CharSetUtils.containsAny("ab", "^"));
        assertTrue(CharSetUtils.containsAny("hello", "x", "z", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "x", "z", "y"));
    }

    @Test
    void testContainsAny_Unicode() {
        assertTrue(CharSetUtils.containsAny("caf" + E_ACUTE, E_ACUTE));
        assertFalse(CharSetUtils.containsAny("cafe", E_ACUTE));
        assertTrue(CharSetUtils.containsAny("caf" + E_ACUTE, "\u00e0-\u00ff"));
        assertFalse(CharSetUtils.containsAny("cafe", "\u00e0-\u00ff"));
    }

    @Test
    void testCount_Javadoc() {
        assertEquals(0, CharSetUtils.count(null, (String[]) null));
        assertEquals(0, CharSetUtils.count(null, ""));
        assertEquals(0, CharSetUtils.count(null, "a-e"));
        assertEquals(0, CharSetUtils.count("", (String[]) null));
        assertEquals(0, CharSetUtils.count("", ""));
        assertEquals(0, CharSetUtils.count("", "a-e"));
        assertEquals(0, CharSetUtils.count("hello", (String[]) null));
        assertEquals(0, CharSetUtils.count("hello", (String) null));
        assertEquals(0, CharSetUtils.count("hello", ""));
        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
    }

    @Test
    void testCount_EmptyAndNullSets() {
        assertEquals(0, CharSetUtils.count("hello"));
        assertEquals(0, CharSetUtils.count("hello", new String[0]));
        assertEquals(0, CharSetUtils.count("hello", "", ""));
        assertEquals(0, CharSetUtils.count("hello", null, null));
        assertEquals(0, CharSetUtils.count("hello", null, ""));
        assertEquals(0, CharSetUtils.count(null));
    }

    @Test
    void testCount_MixedNullAndRealSet() {
        assertEquals(2, CharSetUtils.count("banana", null, "n"));
        assertEquals(3, CharSetUtils.count("banana", "a", null));
        assertEquals(3, CharSetUtils.count("banana", "", "a"));
    }

    @Test
    void testCount_MultipleSetsAndRepeats() {
        assertEquals(4, CharSetUtils.count("hello", "h", "l", "o", "x"));
        assertEquals(5, CharSetUtils.count("hello", "h", "e", "l", "o"));
        assertEquals(4, CharSetUtils.count("hello", "hl", "e"));
        assertEquals(3, CharSetUtils.count("hello", "h", "l"));
        // overlapping sets are a union, characters are not counted twice
        assertEquals(2, CharSetUtils.count("hello", "l", "l"));
        assertEquals(2, CharSetUtils.count("hello", "l-l", "l"));
        assertEquals(5, CharSetUtils.count("aaaaa", "a"));
        assertEquals(6, CharSetUtils.count("banana", "a-b", "n"));
        assertEquals(1, CharSetUtils.count("a", "a"));
        assertEquals(0, CharSetUtils.count("a", "b"));
        assertEquals(0, CharSetUtils.count("hello", "x-z"));
    }

    @Test
    void testCount_SetSyntax() {
        assertEquals(1, CharSetUtils.count("hello", "e-e"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
        assertEquals(1, CharSetUtils.count("hello", "e-a"));
        assertEquals(4, CharSetUtils.count("hello", "^h"));
        assertEquals(3, CharSetUtils.count("hello", "^a-k"));
        assertEquals(2, CharSetUtils.count("a-b-", "-"));
        assertEquals(3, CharSetUtils.count("a-b-", "-a"));
        assertEquals(3, CharSetUtils.count("a-b-", "a-"));
        assertEquals(2, CharSetUtils.count("a^b^", "^"));
        assertEquals(0, CharSetUtils.count("abc", "^"));
    }

    @Test
    void testCount_Unicode() {
        assertEquals(2, CharSetUtils.count(E_ACUTE + "a" + E_ACUTE, E_ACUTE));
        assertEquals(0, CharSetUtils.count("eee", E_ACUTE));
        assertEquals(2, CharSetUtils.count(E_ACUTE + "a" + E_ACUTE, "\u00e0-\u00ff"));
    }

    @Test
    void testDelete_Javadoc() {
        assertNull(CharSetUtils.delete(null, (String[]) null));
        assertNull(CharSetUtils.delete(null, "a-e"));
        assertEquals("", CharSetUtils.delete("", (String[]) null));
        assertEquals("", CharSetUtils.delete("", "a-e"));
        assertEquals("hello", CharSetUtils.delete("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.delete("hello", ""));
        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));
    }

    @Test
    void testDelete_EmptyAndNullSets() {
        assertNull(CharSetUtils.delete(null));
        assertNull(CharSetUtils.delete(null, "", ""));
        assertEquals("", CharSetUtils.delete(""));
        assertEquals("", CharSetUtils.delete("", "", ""));
        assertEquals("hello", CharSetUtils.delete("hello"));
        assertEquals("hello", CharSetUtils.delete("hello", new String[0]));
        assertEquals("hello", CharSetUtils.delete("hello", "", ""));
        assertEquals("hello", CharSetUtils.delete("hello", null, null));
        assertEquals("hello", CharSetUtils.delete("hello", null, ""));
        // unchanged input is returned as is
        final String str = new String("hello");
        assertSame(str, CharSetUtils.delete(str, (String[]) null));
        assertSame(str, CharSetUtils.delete(str, ""));
    }

    @Test
    void testDelete_MixedNullAndRealSet() {
        assertEquals("heo", CharSetUtils.delete("hello", null, "l"));
        assertEquals("heo", CharSetUtils.delete("hello", "l", null));
        assertEquals("heo", CharSetUtils.delete("hello", "", "l"));
    }

    @Test
    void testDelete_MultipleSets() {
        assertEquals("eo", CharSetUtils.delete("hello", "h", "l"));
        assertEquals("eo", CharSetUtils.delete("hello", "hl", "l"));
        assertEquals("o", CharSetUtils.delete("hello", "h", "e", "l"));
        assertEquals("hello", CharSetUtils.delete("hello", "x", "y"));
    }

    @Test
    void testDelete_Nothing() {
        assertEquals("hello", CharSetUtils.delete("hello", "x"));
        assertEquals("hello", CharSetUtils.delete("hello", "x-z"));
        assertEquals("hello", CharSetUtils.delete("hello", "A-Z"));
    }

    @Test
    void testDelete_Everything() {
        assertEquals("", CharSetUtils.delete("hello", "helo"));
        assertEquals("", CharSetUtils.delete("hello", "a-z"));
        assertEquals("", CharSetUtils.delete("a", "a"));
        assertEquals("", CharSetUtils.delete("aaa", "a"));
    }

    @Test
    void testDelete_SetSyntax() {
        assertEquals("hllo", CharSetUtils.delete("hello", "e-e"));
        assertEquals("hllo", CharSetUtils.delete("hello", "a-e"));
        assertEquals("hllo", CharSetUtils.delete("hello", "e-a"));
        assertEquals("a", CharSetUtils.delete("abc", "^a"));
        assertEquals("abc", CharSetUtils.delete("abcdef", "^a-c"));
        assertEquals("def", CharSetUtils.delete("abcdef", "a-c"));
        assertEquals("", CharSetUtils.delete("abc", "^x"));
        // negation unioned with its complement matches everything
        assertEquals("", CharSetUtils.delete("abc", "^a", "a"));
        assertEquals("bc", CharSetUtils.delete("a-b-c", "-a"));
        assertEquals("bc", CharSetUtils.delete("a-b-c", "a-"));
        assertEquals("abc", CharSetUtils.delete("a-b-c", "-"));
        assertEquals("ab", CharSetUtils.delete("a^b", "^"));
        assertEquals("a-b", CharSetUtils.delete("a^-b", "^"));
    }

    @Test
    void testDelete_Unicode() {
        assertEquals("caf", CharSetUtils.delete("caf" + E_ACUTE, E_ACUTE));
        assertEquals("cafe", CharSetUtils.delete("caf" + E_ACUTE + "e", E_ACUTE));
        assertEquals("caf" + E_ACUTE, CharSetUtils.delete("caf" + E_ACUTE, "e"));
        assertEquals("caf", CharSetUtils.delete("caf" + E_ACUTE, "\u00e0-\u00ff"));
    }

    @Test
    void testKeep_Javadoc() {
        assertNull(CharSetUtils.keep(null, (String[]) null));
        assertNull(CharSetUtils.keep(null, "a-e"));
        assertEquals("", CharSetUtils.keep("", (String[]) null));
        assertEquals("", CharSetUtils.keep("", "a-e"));
        assertEquals("", CharSetUtils.keep("hello", (String[]) null));
        assertEquals("", CharSetUtils.keep("hello", ""));
        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));
    }

    @Test
    void testKeep_EmptyAndNullSets() {
        assertNull(CharSetUtils.keep(null));
        assertNull(CharSetUtils.keep(null, "", ""));
        assertEquals("", CharSetUtils.keep(""));
        assertEquals("", CharSetUtils.keep("", "", ""));
        assertEquals("", CharSetUtils.keep("hello"));
        assertEquals("", CharSetUtils.keep("hello", new String[0]));
        assertEquals("", CharSetUtils.keep("hello", "", ""));
        assertEquals("", CharSetUtils.keep("hello", null, null));
        assertEquals("", CharSetUtils.keep("hello", null, ""));
    }

    @Test
    void testKeep_MixedNullAndRealSet() {
        assertEquals("ll", CharSetUtils.keep("hello", null, "l"));
        assertEquals("ll", CharSetUtils.keep("hello", "l", null));
        assertEquals("ll", CharSetUtils.keep("hello", "", "l"));
    }

    @Test
    void testKeep_MultipleSets() {
        assertEquals("hll", CharSetUtils.keep("hello", "h", "l"));
        assertEquals("hell", CharSetUtils.keep("hello", "h", "e", "l"));
        assertEquals("", CharSetUtils.keep("hello", "x", "y"));
    }

    @Test
    void testKeep_Nothing() {
        assertEquals("", CharSetUtils.keep("hello", "x"));
        assertEquals("", CharSetUtils.keep("hello", "x-z"));
        assertEquals("", CharSetUtils.keep("hello", "A-Z"));
    }

    @Test
    void testKeep_Everything() {
        assertEquals("hello", CharSetUtils.keep("hello", "helo"));
        assertEquals("hello", CharSetUtils.keep("hello", "a-z"));
        assertEquals("a", CharSetUtils.keep("a", "a"));
        assertEquals("aaa", CharSetUtils.keep("aaa", "a"));
    }

    @Test
    void testKeep_SetSyntax() {
        assertEquals("e", CharSetUtils.keep("hello", "e-e"));
        assertEquals("e", CharSetUtils.keep("hello", "a-e"));
        assertEquals("e", CharSetUtils.keep("hello", "e-a"));
        assertEquals("hello", CharSetUtils.keep("hello", "^x"));
        assertEquals("hello", CharSetUtils.keep("hello", "^a-d"));
        assertEquals("def", CharSetUtils.keep("abcdef", "^a-c"));
        assertEquals("abc", CharSetUtils.keep("abcdef", "a-c"));
        assertEquals("ello", CharSetUtils.keep("hello", "^h"));
        assertEquals("--", CharSetUtils.keep("a-b-c", "-"));
        assertEquals("a--", CharSetUtils.keep("a-b-c", "-a"));
        assertEquals("a--", CharSetUtils.keep("a-b-c", "a-"));
        assertEquals("^", CharSetUtils.keep("a^b", "^"));
        assertEquals("^^", CharSetUtils.keep("^a^", "^"));
    }

    @Test
    void testKeep_Unicode() {
        assertEquals(E_ACUTE, CharSetUtils.keep("caf" + E_ACUTE, E_ACUTE));
        assertEquals(E_ACUTE + E_ACUTE, CharSetUtils.keep(E_ACUTE + "e" + E_ACUTE, E_ACUTE));
        assertEquals("", CharSetUtils.keep("cafe", E_ACUTE));
        assertEquals(E_ACUTE, CharSetUtils.keep("caf" + E_ACUTE, "\u00e0-\u00ff"));
    }

    @Test
    void testSqueeze_Javadoc() {
        assertNull(CharSetUtils.squeeze(null, (String[]) null));
        assertNull(CharSetUtils.squeeze(null, "a-e"));
        assertEquals("", CharSetUtils.squeeze("", (String[]) null));
        assertEquals("", CharSetUtils.squeeze("", "a-e"));
        assertEquals("hello", CharSetUtils.squeeze("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.squeeze("hello", ""));
        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
    }

    @Test
    void testSqueeze_EmptyAndNullSets() {
        assertNull(CharSetUtils.squeeze(null));
        assertNull(CharSetUtils.squeeze(null, "", ""));
        assertEquals("", CharSetUtils.squeeze(""));
        assertEquals("aabb", CharSetUtils.squeeze("aabb"));
        assertEquals("aabb", CharSetUtils.squeeze("aabb", new String[0]));
        assertEquals("aabb", CharSetUtils.squeeze("aabb", "", ""));
        assertEquals("aabb", CharSetUtils.squeeze("aabb", null, null));
        assertEquals("aabb", CharSetUtils.squeeze("aabb", null, ""));
        final String str = new String("aabb");
        assertSame(str, CharSetUtils.squeeze(str, (String[]) null));
        assertSame(str, CharSetUtils.squeeze(str, ""));
    }

    @Test
    void testSqueeze_MixedNullAndRealSet() {
        assertEquals("abb", CharSetUtils.squeeze("aabb", null, "a"));
        assertEquals("abb", CharSetUtils.squeeze("aabb", "a", null));
        assertEquals("abb", CharSetUtils.squeeze("aabb", "", "a"));
    }

    @Test
    void testSqueeze_Runs() {
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a-b"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a-c"));
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "c"));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "x"));
        assertEquals("abb", CharSetUtils.squeeze("aabb", "a"));
        assertEquals("aab", CharSetUtils.squeeze("aabb", "b"));
        assertEquals("ab", CharSetUtils.squeeze("aabb", "ab"));
        assertEquals("a", CharSetUtils.squeeze("aaaa", "a"));
        assertEquals("aaaa", CharSetUtils.squeeze("aaaa", "b"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "l"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "hl"));
        assertEquals("abc", CharSetUtils.squeeze("aaabbbccc", "a", "b", "c"));
        assertEquals("abccc", CharSetUtils.squeeze("aaabbbccc", "a", "b"));
    }

    @Test
    void testSqueeze_RunsSeparatedAreNotMerged() {
        assertEquals("abab", CharSetUtils.squeeze("abab", "ab"));
        assertEquals("ababab", CharSetUtils.squeeze("ababab", "a-b"));
        assertEquals("abab", CharSetUtils.squeeze("aabbaabb", "a-b"));
        assertEquals("aba", CharSetUtils.squeeze("aabaa", "a"));
        assertEquals("abba", CharSetUtils.squeeze("aabbaa", "a"));
        assertEquals("abcabc", CharSetUtils.squeeze("abcabc", "a-c"));
    }

    @Test
    void testSqueeze_SingleChar() {
        assertEquals("a", CharSetUtils.squeeze("a", "a"));
        assertEquals("a", CharSetUtils.squeeze("a", "b"));
        assertEquals("aa", CharSetUtils.squeeze("aa", "b"));
        assertEquals("a", CharSetUtils.squeeze("aa", "a"));
    }

    @Test
    void testSqueeze_SetSyntax() {
        assertEquals("aabc", CharSetUtils.squeeze("aabbcc", "^a"));
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "^a-b"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "l-l"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "p-k"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-a"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "a-"));
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "^"));
        assertEquals("a^^b", CharSetUtils.squeeze("a^^b", "a"));
    }

    @Test
    void testSqueeze_Unicode() {
        assertEquals(E_ACUTE, CharSetUtils.squeeze(E_ACUTE + E_ACUTE, E_ACUTE));
        assertEquals("a" + E_ACUTE + "b", CharSetUtils.squeeze("a" + E_ACUTE + E_ACUTE + E_ACUTE + "b", E_ACUTE));
        assertEquals("a" + E_ACUTE + E_ACUTE, CharSetUtils.squeeze("aa" + E_ACUTE + E_ACUTE, "a"));
        assertEquals("a" + E_ACUTE, CharSetUtils.squeeze("aa" + E_ACUTE + E_ACUTE, "\u00e0-\u00ff", "a"));
    }
}
```

</details>


### `bash`

**Compare header, run test**

`$ cd /workspace && head -20 src/test/java/org/apache/commons/lang3/CharSetTest.java; grep -n "^import" src/test/java/org/apache/commons/lang3/CharSetTest.java; (mvn -o -q test -Drat.skip=true -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -30); git status --short`

<details>
<summary>29 lines</summary>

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

21:import static org.junit.jupiter.api.Assertions.assertEquals;
22:import static org.junit.jupiter.api.Assertions.assertFalse;
23:import static org.junit.jupiter.api.Assertions.assertNotEquals;
24:import static org.junit.jupiter.api.Assertions.assertNull;
25:import static org.junit.jupiter.api.Assertions.assertSame;
26:import static org.junit.jupiter.api.Assertions.assertTrue;
28:import java.lang.reflect.Modifier;
30:import org.junit.jupiter.api.Test;
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 7 completed with exit code 0>
```

</details>


### `bash`

**Confirm test count**

`$ cd /workspace && grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2; git status --short`

```
<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report.xsd" version="3.0.2" name="org.apache.commons.lang3.CharSetUtilsTest" time="0.383" tests="37" errors="0" skipped="0" failures="0">
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 8 completed with exit code 0>
```


### Copilot

**No concrete problems found.** `CharSetUtilsTest.java` meets every criterion you listed, and I have no required changes to suggest.

**Build and scope**
- The suggested `mvn -o -q test … -Dtest=CharSetUtilsTest` run passes: 37 tests, 0 failures, 0 errors, 0 skipped.
- `git status --short` shows only `?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`. There are no production changes and no modified tracked files.

**Conventions**
- **Header:** the ASF header is identical to the one in `CharSetTest.java`.
- **Class:** `class CharSetUtilsTest extends AbstractLangTest` is package-private.
- **Tests:** test methods are package-private `@Test` methods.
- **Imports:** there are no wildcard imports, and every import is used.
- **Java 8:** nothing beyond Java 8 is used.
- **Final locals:** the locals are `final`.

**Coverage**

| Area | Covered by |
|---|---|
| Public constructor (`@Deprecated`) | `testConstructor` |
| `containsAny`, `count`, `delete`, `keep`, `squeeze` | Javadoc examples plus empty, null and mixed sets, multiple sets, set syntax (ranges, reversed ranges, `^`, literal `-`) and Unicode |
| `deepEmpty` | no-varargs, `new String[0]`, `null` array, `{null}`, `{"",""}`, `{null,null}` and `{null,""}`; a mixed null or empty set plus a real set (so it is not "all empty") |
| `keep` branches | `str == null`, `str` empty, and empty set |
| `delete` and `squeeze` early return | `assertSame` on a `new String(...)` proves the original instance comes back |

**Squeeze caching branches**
- **`inChars` cache hit** (`ch == inChars` → `continue`): `"aabaa"` with `"a"` and `"aabbaa"` with `"a"`.
- **`inChars` set but `ch != inChars`:** `"aabbcc"` with `"a-b"`.
- **`notInChars` cache hit** (skips the `contains` check): `"aaaa"` with `"b"`.
- **`notInChars` miss and reset:** `"aabbcc"` with `"x"`.
- **Both caches set:** `"aabbcc"` with `"a"` (the code reasons that `b` is cached as not in the set).
- **`^` negation with squeeze:** `"aabbcc"` with `"^a"` expects `"aabc"`.
- **Single-character and non-adjacent input:** the `Runs`, `RunsSeparatedAreNotMerged` and `SingleChar` tests.

**Mutation sensitivity**
- Assertions use exact `assertEquals`, never `contains`-style checks.
- `count` assertions with overlapping sets (`"l","l"`) would catch a mutation that double-counts.
- Distinct `delete` and `keep` results on the same input would catch a flipped `expect` in `modify`.
- Distinct `true` and `false` expectations would catch a flipped `containsAny` result.

**Optional notes (nitpicks, no action needed)**
- Test methods are not in strict alphabetical order. For example, `testDelete_Javadoc` comes before `testDelete_EmptyAndNullSets`, and `testDelete_Nothing` before `testDelete_Everything`. Alphabetical order is only a convention in some commons-lang tests, and the build does not enforce it.
- `testClass` asserts `!final`. That is fine, but it pins a property the class could reasonably gain in 4.0, when the constructor is meant to become private. It is harmless today.


---

<sub>4m 56s</sub>

### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 37 tests covering every public method of `CharSetUtils`. No production code was changed.

- **Coverage:** every Javadoc example is an assertion. Beyond those:
  - null, empty and all-empty set arguments;
  - ranges, negation and literal `-` and `^`;
  - union of several set arguments;
  - `squeeze` edge cases and non-ASCII characters;
  - the deprecated constructor.
- **Conventions:** it follows `CharSetTest`: ASF header, package-private class extending `AbstractLangTest`, `final` locals.
- **Verification:** `CharSetUtilsTest` (37 tests) and `CharSetTest` (15 tests) pass with 0 failures. I ran them with `-Drat.skip=true`. A review of the diff found no problems and confirmed the test file is the only change.
- **Not checked:** I didn't run mutation tests, so how well the assertions catch code changes is untested. Supplementary (non-BMP) characters aren't covered.
- **RAT failure:** without `-Drat.skip=true`, the build fails the RAT license check on files that were already there (`AGENTS.md`, `.github/agents/*.agent.md`, `.github/skills/*/SKILL.md`). I left them alone.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
