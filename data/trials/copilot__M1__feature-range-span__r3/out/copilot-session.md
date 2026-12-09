# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `1bb7cc11-637d-4bdb-822c-d0072808ab1c`  
> - **Started:** 12/9/2026, 9:29:43 PM  
> - **Duration:** 2m 38s  
> - **Exported:** 12/9/2026, 9:32:21 PM  

---

<sub>1s</sub>

### User

## Feature request: `Range#span`

Add a method to `org.apache.commons.lang3.Range`:

```java
public Range<T> span(Range<T> other)
```

It returns the smallest range that contains both `this` and `other` (the ranges do not need
to overlap). Requirements:

- The result uses **this** range's comparator.
- If `this` already contains `other`, return `this` (same instance).
- `null` throws `NullPointerException`.

Include Javadoc (`@since 3.19.0`) and unit tests in the project's existing style.


---
You are working autonomously in a sandboxed checkout of this repository. Nobody will answer questions: make reasonable decisions, complete the task end-to-end, and finish with a short summary of what you changed and how you verified it. Maven runs in quiet mode: it prints only warnings, errors and test failures, so a build with no output and exit code 0 succeeded.

---

<sub>2s</sub>

### `skill`

**feature**

<details>
<summary>Arguments</summary>

```json
{
  "skill": "feature"
}
```

</details>

```
Skill "feature" loaded successfully. Follow the instructions in the skill context.
```


---

<sub>6s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java`

```
File too large to read at once (20.2 KB). Consider using the grep tool to search within the file, or view with view_range to read specific sections.
```


### `grep`

**extends Range|Range\<.\*> \*\\(|new Range**

`"extends Range|Range<.*> *\(|new Range" (src/main)`

```
/workspace/src/main/java/org/apache/commons/lang3/NumberRange.java:31:public class NumberRange<N extends Number> extends Range<N> {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:104:        return new Range<>(fromInclusive, toInclusive, comparator);
/workspace/src/main/java/org/apache/commons/lang3/Range.java:183:        return new Range<>(fromInclusive, toInclusive, comparator);
```


### `grep`

**3\\.19\\.0**

`"3\.19\.0" (src)`

```
/workspace/src/changes/changes.xml:1
```


### `glob`

**src/changes/\***

`"src/changes/*"`

```
./src/changes/changes.xml
./src/changes/release-notes.vm
```


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 17-560)`

<details>
<summary>507 lines</summary>

```
package org.apache.commons.lang3;

import java.io.Serializable;
import java.util.Comparator;
import java.util.Objects;

/**
 * An immutable range of objects from a minimum to maximum point inclusive.
 *
 * <p>The objects need to either be implementations of {@link Comparable}
 * or you need to supply a {@link Comparator}.</p>
 *
 * <p>#ThreadSafe# if the objects and comparator are thread-safe.</p>
 *
 * @param <T> The type of range values.
 * @since 3.0
 */
public class Range<T> implements Serializable {

    @SuppressWarnings({"rawtypes", "unchecked"})
    private enum ComparableComparator implements Comparator {
        INSTANCE;

        /**
         * Comparable based compare implementation.
         *
         * @param obj1 left-hand side side of comparison
         * @param obj2 right-hand side side of comparison
         * @return negative, 0, positive comparison value
         */
        @Override
        public int compare(final Object obj1, final Object obj2) {
            return ((Comparable) obj1).compareTo(obj2);
        }
    }

    /**
     * Serialization version.
     *
     * @see java.io.Serializable
     */
    private static final long serialVersionUID = 1L;

    /**
     * Creates a range with the specified minimum and maximum values (both inclusive).
     *
     * <p>The range uses the natural ordering of the elements to determine where
     * values lie in the range.</p>
     *
     * <p>The arguments may be passed in the order (min,max) or (max,min).
     * The getMinimum and getMaximum methods will return the correct values.</p>
     *
     * @param <T> the type of the elements in this range
     * @param fromInclusive  the first value that defines the edge of the range, inclusive
     * @param toInclusive  the second value that defines the edge of the range, inclusive
     * @return the range object, not null
     * @throws NullPointerException when fromInclusive is null.
     * @throws NullPointerException when toInclusive is null.
     * @throws ClassCastException if the elements are not {@link Comparable}
     * @deprecated Use {@link #of(Comparable, Comparable)}.
     */
    @Deprecated
    public static <T extends Comparable<? super T>> Range<T> between(final T fromInclusive, final T toInclusive) {
        return of(fromInclusive, toInclusive, null);
    }

    /**
     * Creates a range with the specified minimum and maximum values (both inclusive).
     *
     * <p>The range uses the specified {@link Comparator} to determine where
     * values lie in the range.</p>
     *
     * <p>The arguments may be passed in the order (min,max) or (max,min).
     * The getMinimum and getMaximum methods will return the correct values.</p>
     *
     * @param <T> the type of the elements in this range
     * @param fromInclusive  the first value that defines the edge of the range, inclusive
     * @param toInclusive  the second value that defines the edge of the range, inclusive
     * @param comparator  the comparator to be used, null for natural ordering
     * @return the range object, not null
     * @throws NullPointerException when fromInclusive is null.
     * @throws NullPointerException when toInclusive is null.
     * @throws ClassCastException if using natural ordering and the elements are not {@link Comparable}
     * @deprecated Use {@link #of(Object, Object, Comparator)}.
     */
    @Deprecated
    public static <T> Range<T> between(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
        return new Range<>(fromInclusive, toInclusive, comparator);
    }

    /**
     * Creates a range using the specified element as both the minimum
     * and maximum in this range.
     *
     * <p>The range uses the natural ordering of the elements to determine where
     * values lie in the range.</p>
     *
     * @param <T> the type of the elements in this range
     * @param element  the value to use for this range, not null
     * @return the range object, not null
     * @throws NullPointerException if the element is null
     * @throws ClassCastException if the element is not {@link Comparable}
     */
    public static <T extends Comparable<? super T>> Range<T> is(final T element) {
        return of(element, element, null);
    }

    /**
     * Creates a range using the specified element as both the minimum
     * and maximum in this range.
     *
     * <p>The range uses the specified {@link Comparator} to determine where
     * values lie in the range.</p>
     *
     * @param <T> the type of the elements in this range
     * @param element  the value to use for this range, must not be {@code null}
     * @param comparator  the comparator to be used, null for natural ordering
     * @return the range object, not null
     * @throws NullPointerException if the element is null
     * @throws ClassCastException if using natural ordering and the elements are not {@link Comparable}
     */
    public static <T> Range<T> is(final T element, final Comparator<T> comparator) {
        return of(element, element, comparator);
    }

    /**
     * Creates a range with the specified minimum and maximum values (both inclusive).
     *
     * <p>The range uses the natural ordering of the elements to determine where
     * values lie in the range.</p>
     *
     * <p>The arguments may be passed in the order (min,max) or (max,min).
     * The getMinimum and getMaximum methods will return the correct values.</p>
     *
     * @param <T> the type of the elements in this range
     * @param fromInclusive  the first value that defines the edge of the range, inclusive
     * @param toInclusive  the second value that defines the edge of the range, inclusive
     * @return the range object, not null
     * @throws NullPointerException if either element is null
     * @throws ClassCastException if the elements are not {@link Comparable}
     * @since 3.13.0
     */
    public static <T extends Comparable<? super T>> Range<T> of(final T fromInclusive, final T toInclusive) {
        return of(fromInclusive, toInclusive, null);
    }

    /**
     * Creates a range with the specified minimum and maximum values (both inclusive).
     *
     * <p>The range uses the specified {@link Comparator} to determine where
     * values lie in the range.</p>
     *
     * <p>The arguments may be passed in the order (min,max) or (max,min).
     * The getMinimum and getMaximum methods will return the correct values.</p>
     *
     * @param <T> the type of the elements in this range
     * @param fromInclusive  the first value that defines the edge of the range, inclusive
     * @param toInclusive  the second value that defines the edge of the range, inclusive
     * @param comparator  the comparator to be used, null for natural ordering
     * @return the range object, not null
     * @throws NullPointerException when fromInclusive is null.
     * @throws NullPointerException when toInclusive is null.
     * @throws ClassCastException if using natural ordering and the elements are not {@link Comparable}
     * @since 3.13.0
     */
    public static <T> Range<T> of(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
        return new Range<>(fromInclusive, toInclusive, comparator);
    }

    /**
     * The ordering scheme used in this range.
     */
    private final Comparator<T> comparator;

    /**
     * Cached output hashCode (class is immutable).
     */
    private transient int hashCode;

    /**
     * The maximum value in this range (inclusive).
     */
    private final T maximum;

    /**
     * The minimum value in this range (inclusive).
     */
    private final T minimum;

    /**
     * Cached output toString (class is immutable).
     */
    private transient String toString;

    /**
     * Creates an instance.
     *
     * @param element1  the first element, not null
     * @param element2  the second element, not null
     * @param comp  the comparator to be used, null for natural ordering
     * @throws NullPointerException when element1 is null.
     * @throws NullPointerException when element2 is null.
     */
    @SuppressWarnings("unchecked")
    Range(final T element1, final T element2, final Comparator<T> comp) {
        Objects.requireNonNull(element1, "element1");
        Objects.requireNonNull(element2, "element2");
        if (comp == null) {
            this.comparator = ComparableComparator.INSTANCE;
        } else {
            this.comparator = comp;
        }
        if (this.comparator.compare(element1, element2) < 1) {
            this.minimum = element1;
            this.maximum = element2;
        } else {
            this.minimum = element2;
            this.maximum = element1;
        }
    }

    /**
     * Checks whether the specified element occurs within this range.
     *
     * @param element  the element to check for, null returns false
     * @return true if the specified element occurs within this range
     */
    public boolean contains(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, minimum) > -1 && comparator.compare(element, maximum) < 1;
    }

    /**
     * Checks whether this range contains all the elements of the specified range.
     *
     * <p>This method may fail if the ranges have two different comparators or element types.</p>
     *
     * @param otherRange  the range to check, null returns false
     * @return true if this range contains the specified range
     * @throws RuntimeException if ranges cannot be compared
     */
    public boolean containsRange(final Range<T> otherRange) {
        if (otherRange == null) {
            return false;
        }
        return contains(otherRange.minimum)
            && contains(otherRange.maximum);
    }

    /**
     * Checks where the specified element occurs relative to this range.
     *
     * <p>The API is reminiscent of the Comparable interface returning {@code -1} if
     * the element is before the range, {@code 0} if contained within the range and
     * {@code 1} if the element is after the range.</p>
     *
     * @param element  the element to check for, not null
     * @return -1, 0 or +1 depending on the element's location relative to the range
     * @throws NullPointerException if {@code element} is {@code null}
     */
    public int elementCompareTo(final T element) {
        // Comparable API says throw NPE on null
        Objects.requireNonNull(element, "element");
        if (isAfter(element)) {
            return -1;
        }
        if (isBefore(element)) {
            return 1;
        }
        return 0;
    }

    /**
     * Compares this range to another object to test if they are equal.
     *
     * <p>To be equal, the minimum and maximum values must be equal, which
     * ignores any differences in the comparator.</p>
     *
     * @param obj the reference object with which to compare
     * @return true if this object is equal
     */
    @Override
    public boolean equals(final Object obj) {
        if (obj == this) {
            return true;
        }
        if (obj == null || obj.getClass() != getClass()) {
            return false;
        }
        @SuppressWarnings("unchecked") // OK because we checked the class above
        final
        Range<T> range = (Range<T>) obj;
        return minimum.equals(range.minimum) &&
               maximum.equals(range.maximum);
    }

    /**
     * Fits the given element into this range by returning the given element or, if out of bounds, the range minimum if
     * below, or the range maximum if above.
     *
     * <pre>{@code
     * Range<Integer> range = Range.between(16, 64);
     * range.fit(-9) -->  16
     * range.fit(0)  -->  16
     * range.fit(15) -->  16
     * range.fit(16) -->  16
     * range.fit(17) -->  17
     * ...
     * range.fit(63) -->  63
     * range.fit(64) -->  64
     * range.fit(99) -->  64
     * }</pre>
     * @param element the element to check for, not null
     * @return the minimum, the element, or the maximum depending on the element's location relative to the range
     * @throws NullPointerException if {@code element} is {@code null}
     * @since 3.10
     */
    public T fit(final T element) {
        // Comparable API says throw NPE on null
        Objects.requireNonNull(element, "element");
        if (isAfter(element)) {
            return minimum;
        }
        if (isBefore(element)) {
            return maximum;
        }
        return element;
    }

    /**
     * Gets the comparator being used to determine if objects are within the range.
     *
     * <p>Natural ordering uses an internal comparator implementation, thus this
     * method never returns null. See {@link #isNaturalOrdering()}.</p>
     *
     * @return the comparator being used, not null
     */
    public Comparator<T> getComparator() {
        return comparator;
    }

    /**
     * Gets the maximum value in this range.
     *
     * @return the maximum value in this range, not null
     */
    public T getMaximum() {
        return maximum;
    }

    /**
     * Gets the minimum value in this range.
     *
     * @return the minimum value in this range, not null
     */
    public T getMinimum() {
        return minimum;
    }

    /**
     * Gets a suitable hash code for the range.
     *
     * @return a hash code value for this object
     */
    @Override
    public int hashCode() {
        int result = hashCode;
        if (hashCode == 0) {
            result = 17;
            result = 37 * result + getClass().hashCode();
            result = 37 * result + minimum.hashCode();
            result = 37 * result + maximum.hashCode();
            hashCode = result;
        }
        return result;
    }

    /**
     * Calculate the intersection of {@code this} and an overlapping Range.
     * @param other overlapping Range
     * @return range representing the intersection of {@code this} and {@code other} ({@code this} if equal)
     * @throws IllegalArgumentException if {@code other} does not overlap {@code this}
     * @since 3.0.1
     */
    public Range<T> intersectionWith(final Range<T> other) {
        if (!this.isOverlappedBy(other)) {
            throw new IllegalArgumentException(String.format(
                "Cannot calculate intersection with non-overlapping range %s", other));
        }
        if (this.equals(other)) {
            return this;
        }
        final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
        final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
        return of(min, max, getComparator());
    }

    /**
     * Checks whether this range is after the specified element.
     *
     * @param element  the element to check for, null returns false
     * @return true if this range is entirely after the specified element
     */
    public boolean isAfter(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, minimum) < 0;
    }

    /**
     * Checks whether this range is completely after the specified range.
     *
     * <p>This method may fail if the ranges have two different comparators or element types.</p>
     *
     * @param otherRange  the range to check, null returns false
     * @return true if this range is completely after the specified range
     * @throws RuntimeException if ranges cannot be compared
     */
    public boolean isAfterRange(final Range<T> otherRange) {
        if (otherRange == null) {
            return false;
        }
        return isAfter(otherRange.maximum);
    }

    /**
     * Checks whether this range is before the specified element.
     *
     * @param element  the element to check for, null returns false
     * @return true if this range is entirely before the specified element
     */
    public boolean isBefore(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, maximum) > 0;
    }

    /**
     * Checks whether this range is completely before the specified range.
     *
     * <p>This method may fail if the ranges have two different comparators or element types.</p>
     *
     * @param otherRange  the range to check, null returns false
     * @return true if this range is completely before the specified range
     * @throws RuntimeException if ranges cannot be compared
     */
    public boolean isBeforeRange(final Range<T> otherRange) {
        if (otherRange == null) {
            return false;
        }
        return isBefore(otherRange.minimum);
    }

    /**
     * Checks whether this range ends with the specified element.
     *
     * @param element  the element to check for, null returns false
     * @return true if the specified element occurs within this range
     */
    public boolean isEndedBy(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, maximum) == 0;
    }

    /**
     * Tests whether or not the Range is using the natural ordering of the elements.
     *
     * <p>Natural ordering uses an internal comparator implementation, thus this
     * method is the only way to check if a null comparator was specified.</p>
     *
     * @return true if using natural ordering
     */
    public boolean isNaturalOrdering() {
        return comparator == ComparableComparator.INSTANCE;
    }

    /**
     * Tests whether this range is overlapped by the specified range.
     *
     * <p>Two ranges overlap if there is at least one element in common.</p>
     *
     * <p>This method may fail if the ranges have two different comparators or element types.</p>
     *
     * @param otherRange  the range to test, null returns false
     * @return true if the specified range overlaps with this
     *  range; otherwise, {@code false}
     * @throws RuntimeException if ranges cannot be compared
     */
    public boolean isOverlappedBy(final Range<T> otherRange) {
        if (otherRange == null) {
            return false;
        }
        return otherRange.contains(minimum)
            || otherRange.contains(maximum)
            || contains(otherRange.minimum);
    }

    /**
     * Tests whether this range starts with the specified element.
     *
     * @param element  the element to check for, null returns false
     * @return true if the specified element occurs within this range
     */
    public boolean isStartedBy(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, minimum) == 0;
    }

    /**
     * Gets the range as a {@link String}.
     *
     * <p>The format of the String is '[<em>min</em>..<em>max</em>]'.</p>
     *
     * @return the {@link String} representation of this range
     */
    @Override
    public String toString() {
        if (toString == null) {
            toString = "[" + minimum + ".." + maximum + "]";
        }
        return toString;
    }

    /**
     * Formats the receiver using the given format.
     *
     * <p>This uses {@link java.util.Formattable} to perform the formatting. Three variables may
     * be used to embed the minimum, maximum and comparator.
     * Use {@code %1$s} for the minimum element, {@code %2$s} for the maximum element
     * and {@code %3$s} for the comparator.
     * The default format used by {@code toString()} is {@code [%1$s..%2$s]}.</p>
     *
     * @param format  the format string, optionally containing {@code %1$s}, {@code %2$s} and  {@code %3$s}, not null
     * @return the formatted string, not null
     */
    public String toString(final String format) {
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/NumberRange.java.**

`/workspace/src/main/java/org/apache/commons/lang3/NumberRange.java`

<details>
<summary>42 lines</summary>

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

import java.util.Comparator;

/**
 * Specializes {@link Range} for {@link Number}s.
 * <p>
 * We only offer specializations for Integer, Long, and Double (like Java Streams).
 * </p>
 *
 * @param <N> The Number class.
 * @since 3.13.0
 */
public class NumberRange<N extends Number> extends Range<N> {

    private static final long serialVersionUID = 1L;

    /**
     * Creates an instance.
     *
     * @param number1 the first element, not null
     * @param number2 the second element, not null
     * @param comp the comparator to be used, null for natural ordering
     * @throws NullPointerException when element1 is null.
     * @throws NullPointerException when element2 is null.
     */
    public NumberRange(final N number1, final N number2, final Comparator<N> comp) {
        super(number1, number2, comp);
    }

}
```

</details>


### `grep`

**3\\.19\\.0|3\\.20|\<release |Range**

`"3\.19\.0|3\.20|<release |Range" (src/changes/changes.xml)`

<details>
<summary>51 matches</summary>

```
[grep content: 49 matches across 1 file(s) under /workspace/src/changes; delimited groups]

changes.xml (49 match(es)):
  47:   <release version="3.18.0" date="2025-07-06" description="This is a feature and maintenance release. Java 8 or later is required.">
  119:     <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add IntegerRange.toIntStream().</action>
  120:     <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add LongRange.toLongStream().</action>
  162:   <release version="3.17.0" date="2024-08-24" description="This is a feature and maintenance release. Java 8 or later is required.">
  186:   <release version="3.16.0" date="2024-08-01" description="This is a feature and maintenance release. Java 8 or later is required.">
  212:   <release version="3.15.0" date="2024-07-13" description="New features and bug fixes (Java 8 or above).">
  321:   <release version="3.14.0" date="2023-11-18" description="New features and bug fixes (Java 8 or above).">
  363:   <release version="3.13.0" date="2023-07-23" description="New features and bug fixes (Java 8 or above).">
  379:     <action                   type="fix" dev="ggregory" due-to="Rushi98, Gary Gregory">Add test idea for RangeTest from PR #815 by Rushi98, but with a new comment.</action>
  380:     <action issue="LANG-1674" type="fix" dev="ggregory" due-to="singhbaljit, Gary Gregory">Make Range constructors more generic #810.</action>
  528:     <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add NumberRange, DoubleRange, IntegerRange, LongRange.</action>
  553:     <action                   type="update" dev="ggregory" due-to="Dependabot">Bump maven-pmd-plugin from 3.14.0 to 3.19.0 #802, #858, #909, #948.</action>
  566:   <release version="3.12.0" date="2021-02-26" description="New features and bug fixes (Java 8 or above).">
  613:     <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add Range.INTEGER.</action>
  644:   <release version="3.11" date="2020-07-12" description="New features and bug fixes (Java 8 or above).">
  694:   <release version="3.10" date="2020-03-22" description="New features and bug fixes. Requires Java 8 or above, supports Java 9, 10, 11.">
  705:     <action issue="LANG-1479" type="add" dev="ggregory">Add Range.fit(T) to fit a value into a range.</action>
  761:   <release version="3.9" date="2019-04-09" description="New features and bug fixes. Requires Java 8 or above, supports Java 9, 10, 11.">
  778:   <release version="3.8.1" date="2018-09-19" description="This release is a bugfix for Restoring Bundle-SymbolicName in the MANIFEST.mf file.">
  782:   <release version="3.8" date="2018-08-15" description="New features and bug fixes. Requires Java 7, supports Java 8, 9, 10.">
  811:   <release version="3.7" date="2017-11-04" description="New features and bug fixes. Requires Java 7, supports Java 8, 9, 10.">
  825:   <release version="3.6" date="2017-06-08" description="New features and bug fixes. Requires Java 7.">
  879:   <release version="3.5" date="2016-10-13" description="New features including Java 9 detection">
  995:   <release version="3.4" date="2014-04-06" description="Feature and bugfix release">
  1061:   <release version="3.3.2" date="2014-04-09" description="Bugfix for a bug in NumberUtils introduced in 3.3.1">
  1066:   <release version="3.3.1" date="2014-03-18" description="Bugfix release for 3.3">
  1075:   <release version="3.3" date="2014-03-04" description="Bug fixes and new features including: DifferenceBuilder, ClassPathUtils, RandomUtils and Jaro-Winkler String distance metric">
  1109:   <release version="3.2.1" date="2014-01-05" description="Bug fix for 3.2">
  1116:   <release version="3.2" date="2014-01-01" description="Bug fixes and new features, at least requires Java 6.0">
  1200:   <release version="3.1" date="2011-11-14" description="November release">
  1216:   <release version="3.0.1" date="2011-08-09" description="August release">
  1224:     <action type="add" issue="LANG-726">Add Range&lt;T&gt; Range&lt;T&gt;.intersectionWith(Range&lt;T&gt;).</action>
  1234:   <release version="3.0" date="2011-07-18" description="Backwards incompatible update of Commons Lang to Java 5">
  1311:     <action type="update" issue="LANG-551">Replace Range classes with generic version.</action>
  1349:     <action type="add" issue="LANG-386">LeftOf/RightOfNumber in Range convenience methods necessary.</action>
  1363:   <release version="2.6" date="2011-01-16" description="Bug Fixes/Enhancements for the 2.6 release (requires minimum of Java 1.3)">
  1393:   <release version="2.5" date="2010-02-25" description="">
  1396:     <action type="add" issue="LANG-454">CharRange - provide an iterator that lets you walk the chars in the range.</action>
  1397:     <action type="add" issue="LANG-514">CharRange - add more readable static builder methods.</action>
  1452:   <release version="2.4" date="2008-03-18" description="">
  1489:     <action type="add" issue="LANG-321">Add toArray() method to IntRange and LongRange classes.</action>
  1498:   <release version="2.3" date="2007-02-13" description="">
  1526:   <release version="2.2" date="2006-10-04" description="">
  1583:   <release version="2.1" date="2005-06-13" description="">
  1657:   <release version="2.0" date="2003-09-02" description="">
  1697:     <action type="fix" issue="LANG-16">NumberRange inaccurate for Long, etc.</action>
  1730:   <release version="1.0.1" date="2002-11-25" description="Quick bugfix to 1.0">
  1731:     <action type="fix">NumberRange.getMaximum returns minimum.</action>
  1738:   <release version="1.0" date="2002-10-04" description="First release of Commons Lang">
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 560-600)`

<details>
<summary>4 lines</summary>

```
    public String toString(final String format) {
        return String.format(format, minimum, maximum, comparator);
    }

}
```

</details>


### `view`

**view the file at /workspace/src/changes/changes.xml.**

`/workspace/src/changes/changes.xml (lines 20-75)`

<details>
<summary>49 lines</summary>

```
This file is also used by the maven-changes-plugin to generate the release notes.
Useful ways of finding items to add to this file are:

1.  Add items when you fix a bug or add a feature (this makes the
release process easy :-).

2.  Do a JIRA search for tickets closed since the previous release.

3.  Use the report generated by the maven-changelog-plugin to see all
SVN commits. TBA how to use this with SVN.

To generate the release notes from this file:

mvn changes:announcement-generate -Prelease-notes [-Dchanges.version=nnn]

then tweak the formatting if necessary
and commit

The <action> type attribute can be add,update,fix,remove.
-->
<document xmlns="http://maven.apache.org/changes/2.0.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="http://maven.apache.org/changes/2.0.0 https://maven.apache.org/xsd/changes-2.0.0.xsd">
  <properties>
    <title>Apache Commons Lang Release Notes</title>
  </properties>
  <body>
  <release version="3.18.0" date="2025-07-06" description="This is a feature and maintenance release. Java 8 or later is required.">
    <!-- FIX -->
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix flaky FileUtilsWaitForTest.testWaitForNegativeDuration().</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Pick up exec-maven-plugin version from parent POM.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Speed up and sanitize StopWatchTest.</action>
    <action                   type="fix" dev="ggregory" due-to="Fabrice Benhamouda">Fix handling of non-ASCII letters and numbers in RandomStringUtils #1273.</action>
    <action                   type="fix" dev="ggregory" due-to="OSS-Fuzz, Gary Gregory">Rewrite ClassUtils.getClass(...) without recursion to avoid StackOverflowError on very long inputs.
                              OSS-Fuzz Issue 42522972: apache-commons-text:StringSubstitutorInterpolatorFuzzer: Security exception in org.apache.commons.lang3.ClassUtils.getClass.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Remove trailing whitespace in StopWatch exception messages.</action>
    <action issue="LANG-1754" type="fix" dev="ggregory" due-to="vhbcm">Use getAllSuperclassesAndInterfaces() in getMatchingMethod() #1289.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Add details to the ArrayFill Javadoc.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Add details to the ArraySorter Javadoc.</action>
    <action                   type="fix" dev="ggregory" due-to="Capt. Cutlass">Fix broken URL to project location in Maven Central #1296.</action>
    <action issue="LANG-1753" type="fix" dev="ggregory" due-to="Capt. Cutlass">StringUtils.replaceEachRepeatedly regression in 3.11+ #1297.</action>
    <action                   type="fix" dev="ggregory" due-to="Capt. Cutlass">Use simplified JUnit assertion methods #1298.</action>
    <action issue="LANG-1682" type="fix" dev="ggregory" due-to="Capt. Cutlass">Javadoc and test: Use Strings.CI.startsWithAny method instead #1299.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix NullPointerException in FastDateParser.TimeZoneStrategy.setCalendar(FastDateParser, Calendar, String) on Java 23.</action>
    <action issue="LANG-1757" type="fix" dev="ggregory" due-to="Gary Gregory">Fix NullPointerException in MethodUtils.getMatchingAccessibleMethod((Class, String, Class...)).</action>
    <action issue="LANG-1698" type="fix" dev="ggregory" due-to="Jan Arne Sparka, Gary Gregory">Fix StackOverflowError in TypeUtils.typeVariableToString(TypeVariable), TypeUtils.toString(Type) on Java 17 and up.</action>
    <action issue="LANG-1511" type="fix" dev="ggregory" due-to="david cogen, Gary Gregory, Bruno P. Kinoshita">SystemUtils is missing important documentation.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Make Failable.run(FailableRunnable) null-safe.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Make Failable.accept(*) null-safe.</action>
    <action                   type="fix" dev="ggregory" due-to="maxxedev, Piotr P. Karwasz, Gary Gregory">Improve container detection by mimicking systemd #1323.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Make LangCollectors.collect(...) null-safe.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Make LangCollectors.collect(...) null-safe.</action>
    <action                   type="fix" dev="ggregory" due-to="IBue, Gary Gregory">Fix names of UTF-16 surrogate character test fixture constants, see also #1326.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Moditect plugin generates split package warnings.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">LocaleUtils.availableLocaleSet() uses predictable iteration order.</action>
    <action issue="LANG-1759" type="fix" dev="ggregory" due-to="Maxim Butov, Gary Gregory">SerializationUtils.clone(Object) throws ClassCastException when called with a Serializable lambda.</action>
```

</details>


### `grep`

**\<version>3\\.**

`"<version>3\." (pom.xml)`

```
/workspace/pom.xml:29:  <version>3.18.0</version>
/workspace/pom.xml:99:      <version>3.0.2</version>
```


### `grep`

**@since 3\\.(19|18|20)**

`"@since 3\.(19|18|20)" (src)`

<details>
<summary>68 matches</summary>

```
[grep content: 56 matches across 23 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

EnumUtils.java (2 match(es)):
  343:      * @since 3.18.0
  463:      * @since 3.18.0

ArrayFill.java (2 match(es)):
  39:      * @since 3.18.0
  168:      * @since 3.18.0

ObjectUtils.java:732:      * @since 3.18.0

RegExUtils.java (6 match(es)):
  49:      * @since 3.18.0
  101:      * @since 3.18.0
  222:      * @since 3.18.0
  337:      * @since 3.18.0
  550:      * @since 3.18.0
  689:      * @since 3.18.0

IntegerRange.java:91:      * @since 3.18.0

SystemProperties.java (5 match(es)):
  515:      * @since 3.18.0
  526:      * @since 3.18.0
  537:      * @since 3.18.0
  546:      * @since 3.18.0
  4090:      * @since 3.18.0

Validate.java:594:      * @since 3.18.0

time/CalendarUtils.java:201:      * @since 3.18.0

ArrayUtils.java (2 match(es)):
  1753:      * @since 3.18.0
  7909:      * @since 3.18.0

time/StopWatch.java (4 match(es)):
  294:      * @since 3.18.0
  468:      * @since 3.18.0
  583:      * @since 3.18.0
  600:      * @since 3.18.0

stream/IntStreams.java:36:      * @since 3.18.0

concurrent/BasicThreadFactory.java (2 match(es)):
  148:          * @since 3.18.0
  241:      * @since 3.18.0

Strings.java:30:  * @since 3.18.0

LongRange.java:91:      * @since 3.18.0

function/FailableToBooleanFunction.java:25:  * @since 3.18

concurrent/locks/LockingVisitors.java (10 match(es)):
  153:          * @since 3.18.0
  481:          * @since 3.18.0
  510:          * @since 3.18.0
  545:      * @since 3.18.0
  553:          * @since 3.18.0
  583:          * @since 3.18.0
  628:          * @since 3.18.0
  658:          * @since 3.18.0
  707:      * @since 3.18.0
  720:      * @since 3.18.0

function/FailableIntToFloatFunction.java:26:  * @since 3.18.0

util/IterableStringTokenizer.java:33:  * @since 3.18.0

JavaVersion.java (2 match(es)):
  184:      * @since 3.18.0
  191:      * @since 3.18.0

CharUtils.java (2 match(es)):
  248:      * @since 3.18.0
  259:      * @since 3.18.0

function/Predicates.java:25:  * @since 3.18.0

mutable/Mutable.java:42:      * @since 3.18.0

SystemUtils.java (7 match(es)):
  1108:      * @since 3.18.0
  1124:      * @since 3.18.0
  1591:      * @since 3.18.0
  2088:      * @since 3.18.0
  2112:      * @since 3.18.0
  2188:      * @since 3.18.0
  2218:      * @since 3.18.0
```

</details>


### `grep`

**extends (Range|NumberRange)\<|extends (Range|NumberRange)\\b**

`"extends (Range|NumberRange)<|extends (Range|NumberRange)\b" (src/main)`

```
/workspace/src/main/java/org/apache/commons/lang3/DoubleRange.java
/workspace/src/main/java/org/apache/commons/lang3/IntegerRange.java
/workspace/src/main/java/org/apache/commons/lang3/NumberRange.java
/workspace/src/main/java/org/apache/commons/lang3/LongRange.java
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 17-130)`

<details>
<summary>97 lines</summary>

```

package org.apache.commons.lang3;

import static org.apache.commons.lang3.LangAssertions.assertIllegalArgumentException;
import static org.apache.commons.lang3.LangAssertions.assertNullPointerException;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.Comparator;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

/**
 * Tests {@link Range}.
 */
@SuppressWarnings("boxing")
class RangeTest extends AbstractLangTest {

    abstract static class AbstractComparable implements Comparable<AbstractComparable> {
        @Override
        public int compareTo(final AbstractComparable o) {
            return 0;
        }
    }
    static final class DerivedComparableA extends AbstractComparable {
        // empty
    }
    static final class DerivedComparableB extends AbstractComparable {
        // empty
    }

    private Range<Byte> byteRange;
    private Range<Byte> byteRange2;
    private Range<Byte> byteRange3;
    private Range<Double> doubleRange;
    private Range<Float> floatRange;
    private Range<Integer> intRange;
    private Range<Long> longRange;

    @BeforeEach
    public void setUp() {
        byteRange = Range.of((byte) 0, (byte) 5);
        byteRange2 = Range.of((byte) 0, (byte) 5);
        byteRange3 = Range.of((byte) 0, (byte) 10);

        intRange = Range.of(10, 20);
        longRange = Range.of(10L, 20L);
        floatRange = Range.of((float) 10, (float) 20);
        doubleRange = Range.of((double) 10, (double) 20);
    }

    @Test
    void testBetweenWithCompare() {
        // all integers are equal
        final Comparator<Integer> c = (o1, o2) -> 0;
        final Comparator<String> lengthComp = Comparator.comparingInt(String::length);
        Range<Integer> rb = Range.between(-10, 20);
        assertFalse(rb.contains(null), "should not contain null");
        assertTrue(rb.contains(10), "should contain 10");
        assertTrue(rb.contains(-10), "should contain -10");
        assertFalse(rb.contains(21), "should not contain 21");
        assertFalse(rb.contains(-11), "should not contain -11");
        rb = Range.between(-10, 20, c);
        assertFalse(rb.contains(null), "should not contain null");
        assertTrue(rb.contains(10), "should contain 10");
        assertTrue(rb.contains(-10), "should contain -10");
        assertTrue(rb.contains(21), "should contain 21");
        assertTrue(rb.contains(-11), "should contain -11");
        Range<String> rbstr = Range.between("house", "i");
        assertFalse(rbstr.contains(null), "should not contain null");
        assertTrue(rbstr.contains("house"), "should contain house");
        assertTrue(rbstr.contains("i"), "should contain i");
        assertFalse(rbstr.contains("hose"), "should not contain hose");
        assertFalse(rbstr.contains("ice"), "should not contain ice");
        rbstr = Range.between("house", "i", lengthComp);
        assertFalse(rbstr.contains(null), "should not contain null");
        assertTrue(rbstr.contains("house"), "should contain house");
        assertTrue(rbstr.contains("i"), "should contain i");
        assertFalse(rbstr.contains("houses"), "should not contain houses");
        assertFalse(rbstr.contains(""), "should not contain ''");

        assertNullPointerException(() -> Range.between(null, null, lengthComp));
    }

    @SuppressWarnings({"rawtypes", "unchecked"})
    @Test
    void testComparableConstructors() {
        final Comparable c = other -> 1;
        final Range r1 = Range.is(c);
        final Range r2 = Range.between(c, c);
        assertTrue(r1.isNaturalOrdering());
        assertTrue(r2.isNaturalOrdering());
    }

    @Test
    void testConstructorSignatureWithAbstractComparableClasses() {
        final DerivedComparableA derivedComparableA = new DerivedComparableA();
        final DerivedComparableB derivedComparableB = new DerivedComparableB();

        final Range<AbstractComparable> mixed = Range.between(derivedComparableA, derivedComparableB, null);
        assertTrue(mixed.contains(derivedComparableA));

        final Range<AbstractComparable> same = Range.between(derivedComparableA, derivedComparableA, null);
        assertTrue(same.contains(derivedComparableA));

        final Range<DerivedComparableA> rangeA = Range.between(derivedComparableA, derivedComparableA, null);
        assertTrue(rangeA.contains(derivedComparableA));

        final Range<DerivedComparableB> rangeB = Range.is(derivedComparableB, null);
```

</details>


### `grep`

**void test|assertNullPointerException|assertIllegalArgumentException|assertThrows|Comparator**

`"void test|assertNullPointerException|assertIllegalArgumentException|assertThrows|Comparator" (src/test/java/org/apache/commons/lang3/RangeTest.java)`

<details>
<summary>44 matches</summary>

```
[grep content: 42 matches across 1 file(s) under /workspace/src/test/java/org/apache/commons/lang3; delimited groups]

RangeTest.java (42 match(es)):
  20: import static org.apache.commons.lang3.LangAssertions.assertIllegalArgumentException;
  21: import static org.apache.commons.lang3.LangAssertions.assertNullPointerException;
  29: import java.util.Comparator;
  74:     void testBetweenWithCompare() {
  76:         final Comparator<Integer> c = (o1, o2) -> 0;
  77:         final Comparator<String> lengthComp = Comparator.comparingInt(String::length);
  103:         assertNullPointerException(() -> Range.between(null, null, lengthComp));
  108:     void testComparableConstructors() {
  117:     void testConstructorSignatureWithAbstractComparableClasses() {
  135:     void testContains() {
  146:     void testContainsRange() {
  178:     void testElementCompareTo() {
  179:         assertNullPointerException(() -> intRange.elementCompareTo(null));
  189:     void testEqualsObject() {
  202:     void testFit() {
  211:     void testFitNull() {
  212:         assertNullPointerException(() -> {
  218:     void testGetMaximum() {
  226:     void testGetMinimum() {
  234:     void testHashCode() {
  243:     void testIntersectionWith() {
  254:     void testIntersectionWithNonOverlapping() {
  255:         assertIllegalArgumentException(() -> intRange.intersectionWith(Range.between(0, 9)));
  259:     void testIntersectionWithNull() {
  260:         assertIllegalArgumentException(() -> intRange.intersectionWith(null));
  264:     void testIsAfter() {
  275:     void testIsAfterRange() {
  291:     void testIsBefore() {
  302:     void testIsBeforeRange() {
  318:     void testIsEndedBy() {
  329:     void testIsOverlappedBy() {
  364:     void testIsStartedBy() {
  375:     void testIsWithCompare() {
  377:         final Comparator<Integer> c = (o1, o2) -> 0;
  389:     void testOfWithCompare() {
  391:         final Comparator<Integer> c = (o1, o2) -> 0;
  392:         final Comparator<String> lengthComp = Comparator.comparingInt(String::length);
  418:         assertNullPointerException(() -> Range.of(null, null, lengthComp));
  422:     void testRangeOfChars() {
  429:     void testSerializing() {
  434:     void testToString() {
  443:     void testToStringFormat() {
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/IntegerRange.java.**

`/workspace/src/main/java/org/apache/commons/lang3/IntegerRange.java (lines 25-110)`

<details>
<summary>67 lines</summary>

```
 * <p>
 * This class is not designed to interoperate with other NumberRanges
 * </p>
 *
 * @since 3.13.0
 */
public final class IntegerRange extends NumberRange<Integer> {

    private static final long serialVersionUID = 1L;

    /**
     * Creates a closed range with the specified minimum and maximum values (both inclusive).
     *
     * <p>
     * The range uses the natural ordering of the elements to determine where values lie in the range.
     * </p>
     *
     * <p>
     * The arguments may be passed in the order (min,max) or (max,min). The getMinimum and getMaximum methods will return the correct values.
     * </p>
     *
     * @param fromInclusive the first value that defines the edge of the range, inclusive.
     * @param toInclusive the second value that defines the edge of the range, inclusive.
     * @return the range object, not null.
     */
    public static IntegerRange of(final int fromInclusive, final int toInclusive) {
        return of(Integer.valueOf(fromInclusive), Integer.valueOf(toInclusive));
    }

    /**
     * Creates a closed range with the specified minimum and maximum values (both inclusive).
     *
     * <p>
     * The range uses the natural ordering of the elements to determine where values lie in the range.
     * </p>
     *
     * <p>
     * The arguments may be passed in the order (min,max) or (max,min). The getMinimum and getMaximum methods will return the correct values.
     * </p>
     *
     * @param fromInclusive the first value that defines the edge of the range, inclusive.
     * @param toInclusive the second value that defines the edge of the range, inclusive.
     * @return the range object, not null.
     * @throws IllegalArgumentException if either element is null.
     */
    public static IntegerRange of(final Integer fromInclusive, final Integer toInclusive) {
        return new IntegerRange(fromInclusive, toInclusive);
    }

    /**
     * Creates a new instance.
     *
     * @param number1 the first element, not null
     * @param number2 the second element, not null
     * @throws NullPointerException when element1 is null.
     * @throws NullPointerException when element2 is null.
     */
    private IntegerRange(final Integer number1, final Integer number2) {
        super(number1, number2, null);
    }

    /**
     * Returns a sequential ordered {@code IntStream} from {@link #getMinimum()} (inclusive) to {@link #getMaximum()} (inclusive) by an incremental step of
     * {@code 1}.
     *
     * @return a sequential {@code IntStream} for the range of {@code int} elements
     * @since 3.18.0
     */
    public IntStream toIntStream() {
        return IntStream.rangeClosed(getMinimum(), getMaximum());
    }
}
```

</details>


### `grep`

**static|private|super|@since**

`"static|private|super|@since" (src/main/java/org/apache/commons/lang3/DoubleRange.java)`

<details>
<summary>6 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/DoubleRange.java:27: * @since 3.13.0
/workspace/src/main/java/org/apache/commons/lang3/DoubleRange.java:31:    private static final long serialVersionUID = 1L;
/workspace/src/main/java/org/apache/commons/lang3/DoubleRange.java:48:    public static DoubleRange of(final double fromInclusive, final double toInclusive) {
/workspace/src/main/java/org/apache/commons/lang3/DoubleRange.java:68:    public static DoubleRange of(final Double fromInclusive, final Double toInclusive) {
/workspace/src/main/java/org/apache/commons/lang3/DoubleRange.java:80:    private DoubleRange(final Double number1, final Double number2) {
/workspace/src/main/java/org/apache/commons/lang3/DoubleRange.java:81:        super(number1, number2, null);
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 132-262)`

<details>
<summary>106 lines</summary>

```
    }

    @Test
    void testContains() {
        assertFalse(intRange.contains(null));

        assertFalse(intRange.contains(5));
        assertTrue(intRange.contains(10));
        assertTrue(intRange.contains(15));
        assertTrue(intRange.contains(20));
        assertFalse(intRange.contains(25));
    }

    @Test
    void testContainsRange() {

        // null handling
        assertFalse(intRange.containsRange(null));

        // easy inside range
        assertTrue(intRange.containsRange(Range.between(12, 18)));

        // outside range on each side
        assertFalse(intRange.containsRange(Range.between(32, 45)));
        assertFalse(intRange.containsRange(Range.between(2, 8)));

        // equals range
        assertTrue(intRange.containsRange(Range.between(10, 20)));

        // overlaps
        assertFalse(intRange.containsRange(Range.between(9, 14)));
        assertFalse(intRange.containsRange(Range.between(16, 21)));

        // touches lower boundary
        assertTrue(intRange.containsRange(Range.between(10, 19)));
        assertFalse(intRange.containsRange(Range.between(10, 21)));

        // touches upper boundary
        assertTrue(intRange.containsRange(Range.between(11, 20)));
        assertFalse(intRange.containsRange(Range.between(9, 20)));

        // negative
        assertFalse(intRange.containsRange(Range.between(-11, -18)));
    }

    @Test
    void testElementCompareTo() {
        assertNullPointerException(() -> intRange.elementCompareTo(null));

        assertEquals(-1, intRange.elementCompareTo(5));
        assertEquals(0, intRange.elementCompareTo(10));
        assertEquals(0, intRange.elementCompareTo(15));
        assertEquals(0, intRange.elementCompareTo(20));
        assertEquals(1, intRange.elementCompareTo(25));
    }

    @Test
    void testEqualsObject() {
        assertEquals(byteRange, byteRange);
        assertEquals(byteRange, byteRange2);
        assertEquals(byteRange2, byteRange2);
        assertEquals(byteRange, byteRange);
        assertEquals(byteRange2, byteRange2);
        assertEquals(byteRange3, byteRange3);
        assertNotEquals(byteRange2, byteRange3);
        assertNotEquals(null, byteRange2);
        assertNotEquals("Ni!", byteRange2);
    }

    @Test
    void testFit() {
        assertEquals(intRange.getMinimum(), intRange.fit(Integer.MIN_VALUE));
        assertEquals(intRange.getMinimum(), intRange.fit(intRange.getMinimum()));
        assertEquals(intRange.getMaximum(), intRange.fit(Integer.MAX_VALUE));
        assertEquals(intRange.getMaximum(), intRange.fit(intRange.getMaximum()));
        assertEquals(15, intRange.fit(15));
    }

    @Test
    void testFitNull() {
        assertNullPointerException(() -> {
            intRange.fit(null);
        });
    }

    @Test
    void testGetMaximum() {
        assertEquals(20, (int) intRange.getMaximum());
        assertEquals(20L, (long) longRange.getMaximum());
        assertEquals(20f, floatRange.getMaximum(), 0.00001f);
        assertEquals(20d, doubleRange.getMaximum(), 0.00001d);
    }

    @Test
    void testGetMinimum() {
        assertEquals(10, (int) intRange.getMinimum());
        assertEquals(10L, (long) longRange.getMinimum());
        assertEquals(10f, floatRange.getMinimum(), 0.00001f);
        assertEquals(10d, doubleRange.getMinimum(), 0.00001d);
    }

    @Test
    void testHashCode() {
        assertEquals(byteRange.hashCode(), byteRange2.hashCode());
        assertNotEquals(byteRange.hashCode(), byteRange3.hashCode());

        assertEquals(intRange.hashCode(), intRange.hashCode());
        assertTrue(intRange.hashCode() != 0);
    }

    @Test
    void testIntersectionWith() {
        assertSame(intRange, intRange.intersectionWith(intRange));
        assertSame(byteRange, byteRange.intersectionWith(byteRange));
        assertSame(longRange, longRange.intersectionWith(longRange));
        assertSame(floatRange, floatRange.intersectionWith(floatRange));
        assertSame(doubleRange, doubleRange.intersectionWith(doubleRange));

        assertEquals(Range.between(10, 15), intRange.intersectionWith(Range.between(5, 15)));
    }

    @Test
    void testIntersectionWithNonOverlapping() {
        assertIllegalArgumentException(() -> intRange.intersectionWith(Range.between(0, 9)));
    }

    @Test
    void testIntersectionWithNull() {
        assertIllegalArgumentException(() -> intRange.intersectionWith(null));
    }
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 326-420)`

<details>
<summary>79 lines</summary>

```
    }

    @Test
    void testIsOverlappedBy() {

        // null handling
        assertFalse(intRange.isOverlappedBy(null));

        // easy inside range
        assertTrue(intRange.isOverlappedBy(Range.between(12, 18)));

        // outside range on each side
        assertFalse(intRange.isOverlappedBy(Range.between(32, 45)));
        assertFalse(intRange.isOverlappedBy(Range.between(2, 8)));

        // equals range
        assertTrue(intRange.isOverlappedBy(Range.between(10, 20)));

        // overlaps
        assertTrue(intRange.isOverlappedBy(Range.between(9, 14)));
        assertTrue(intRange.isOverlappedBy(Range.between(16, 21)));

        // touches lower boundary
        assertTrue(intRange.isOverlappedBy(Range.between(10, 19)));
        assertTrue(intRange.isOverlappedBy(Range.between(10, 21)));

        // touches upper boundary
        assertTrue(intRange.isOverlappedBy(Range.between(11, 20)));
        assertTrue(intRange.isOverlappedBy(Range.between(9, 20)));

        // negative
        assertFalse(intRange.isOverlappedBy(Range.between(-11, -18)));

        // outside range whole range
        assertTrue(intRange.isOverlappedBy(Range.between(9, 21)));
}

    @Test
    void testIsStartedBy() {
        assertFalse(intRange.isStartedBy(null));

        assertFalse(intRange.isStartedBy(5));
        assertTrue(intRange.isStartedBy(10));
        assertFalse(intRange.isStartedBy(15));
        assertFalse(intRange.isStartedBy(20));
        assertFalse(intRange.isStartedBy(25));
    }

    @Test
    void testIsWithCompare() {
        // all integers are equal
        final Comparator<Integer> c = (o1, o2) -> 0;
        Range<Integer> ri = Range.is(10);
        assertFalse(ri.contains(null), "should not contain null");
        assertTrue(ri.contains(10), "should contain 10");
        assertFalse(ri.contains(11), "should not contain 11");
        ri = Range.is(10, c);
        assertFalse(ri.contains(null), "should not contain null");
        assertTrue(ri.contains(10), "should contain 10");
        assertTrue(ri.contains(11), "should contain 11");
    }

    @Test
    void testOfWithCompare() {
        // all integers are equal
        final Comparator<Integer> c = (o1, o2) -> 0;
        final Comparator<String> lengthComp = Comparator.comparingInt(String::length);
        Range<Integer> rb = Range.of(-10, 20);
        assertFalse(rb.contains(null), "should not contain null");
        assertTrue(rb.contains(10), "should contain 10");
        assertTrue(rb.contains(-10), "should contain -10");
        assertFalse(rb.contains(21), "should not contain 21");
        assertFalse(rb.contains(-11), "should not contain -11");
        rb = Range.of(-10, 20, c);
        assertFalse(rb.contains(null), "should not contain null");
        assertTrue(rb.contains(10), "should contain 10");
        assertTrue(rb.contains(-10), "should contain -10");
        assertTrue(rb.contains(21), "should contain 21");
        assertTrue(rb.contains(-11), "should contain -11");
        Range<String> rbstr = Range.of("house", "i");
        assertFalse(rbstr.contains(null), "should not contain null");
        assertTrue(rbstr.contains("house"), "should contain house");
        assertTrue(rbstr.contains("i"), "should contain i");
        assertFalse(rbstr.contains("hose"), "should not contain hose");
        assertFalse(rbstr.contains("ice"), "should not contain ice");
        rbstr = Range.of("house", "i", lengthComp);
        assertFalse(rbstr.contains(null), "should not contain null");
        assertTrue(rbstr.contains("house"), "should contain house");
        assertTrue(rbstr.contains("i"), "should contain i");
        assertFalse(rbstr.contains("houses"), "should not contain houses");
        assertFalse(rbstr.contains(""), "should not contain ''");

        assertNullPointerException(() -> Range.of(null, null, lengthComp));
    }
```

</details>


### `grep`

**assertNullPointerException|assertIllegalArgumentException**

`"assertNullPointerException|assertIllegalArgumentException" (src/test/java/org/apache/commons/lang3/LangAssertions.java)`

```
/workspace/src/test/java/org/apache/commons/lang3/LangAssertions.java:43:    public static IllegalArgumentException assertIllegalArgumentException(final Executable executable) {
/workspace/src/test/java/org/apache/commons/lang3/LangAssertions.java:61:    public static IllegalArgumentException assertIllegalArgumentException(final Executable executable, final String message) {
/workspace/src/test/java/org/apache/commons/lang3/LangAssertions.java:113:    public static NullPointerException assertNullPointerException(final Executable executable) {
/workspace/src/test/java/org/apache/commons/lang3/LangAssertions.java:131:    public static NullPointerException assertNullPointerException(final Executable executable, final String message) {
```


### `grep`

**IntegerRange|LongRange|DoubleRange|NumberRange**

`"IntegerRange|LongRange|DoubleRange|NumberRange" (src/test)`

```
/workspace/src/test/java/org/apache/commons/lang3/ArrayUtilsTest.java
/workspace/src/test/java/org/apache/commons/lang3/LongRangeTest.java
/workspace/src/test/java/org/apache/commons/lang3/DoubleRangeTest.java
/workspace/src/test/java/org/apache/commons/lang3/IntegerRangeTest.java
```


### Copilot

**Summary:** `intersectionWith` is already `null`-hostile in a specific way: a `null` argument falls through `isOverlappedBy(null)`, which returns `false`, so it throws `IllegalArgumentException`, not NPE. There are no 3.19.0 tags or changes.xml entry yet.

## Range.java (`src/main/java/org/apache/commons/lang3/Range.java`)

**Fields**
- `comparator`: `private final Comparator<T>`, never null. A null argument is replaced by the private enum `ComparableComparator.INSTANCE`.
- `minimum` and `maximum`: `private final T`, both inclusive.
- Also `transient int hashCode` and `transient String toString`, which are lazy caches.

**Constructor** (package-private, ~line 150):
```java
Range(final T element1, final T element2, final Comparator<T> comp) {
    Objects.requireNonNull(element1, "element1");
    Objects.requireNonNull(element2, "element2");
    comparator = comp == null ? ComparableComparator.INSTANCE : comp;
    if (comparator.compare(element1, element2) < 1) { minimum = element1; maximum = element2; }
    else { minimum = element2; maximum = element1; }
}
```

**Factories**
- `of(T, T)` is `@since 3.13.0` and calls `of(from, to, null)`.
- `of(T, T, Comparator<T>)` is `@since 3.13.0` and does `return new Range<>(from, to, comparator)`.
- Deprecated `between(...)` has the same two overloads. The 3-arg one calls `new Range<>` directly.
- `is(T)` and `is(T, Comparator)` delegate to `of(e, e, cmp)`.

**`intersectionWith` (exact code, `@since 3.0.1`)**
```java
/**
 * Calculate the intersection of {@code this} and an overlapping Range.
 * @param other overlapping Range
 * @return range representing the intersection of {@code this} and {@code other} ({@code this} if equal)
 * @throws IllegalArgumentException if {@code other} does not overlap {@code this}
 * @since 3.0.1
 */
public Range<T> intersectionWith(final Range<T> other) {
    if (!this.isOverlappedBy(other)) {
        throw new IllegalArgumentException(String.format(
            "Cannot calculate intersection with non-overlapping range %s", other));
    }
    if (this.equals(other)) {
        return this;
    }
    final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
    final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
    return of(min, max, getComparator());
}
```
- The result is built with `of(...)` and `this`'s comparator, so the result is always a plain `Range`, never a `NumberRange` subclass.
- `equals` requires `obj.getClass() == getClass()` and ignores the comparator.
- The Javadoc doesn't mention `null`. Behaviour is `null` → `isOverlappedBy(null)` is `false` → IAE, with message "…range null".

**`containsRange` (exact code)**
```java
/**
 * Checks whether this range contains all the elements of the specified range.
 *
 * <p>This method may fail if the ranges have two different comparators or element types.</p>
 *
 * @param otherRange  the range to check, null returns false
 * @return true if this range contains the specified range
 * @throws RuntimeException if ranges cannot be compared
 */
public boolean containsRange(final Range<T> otherRange) {
    if (otherRange == null) {
        return false;
    }
    return contains(otherRange.minimum)
        && contains(otherRange.maximum);
}
```

**Other methods**
- `contains(T)`:
  - Javadoc is "null returns false".
  - Code: `element != null && cmp(element,min) > -1 && cmp(element,max) \< 1`.
- `elementCompareTo(T)`:
  - Javadoc says "not null", with `@throws NullPointerException if {@code element} is {@code null}`.
  - Code: `Objects.requireNonNull(element, "element")` (with a `// Comparable API says throw NPE on null` comment). It returns -1 if `isAfter(element)`, i.e. the element is below min. It returns 1 if `isBefore(element)`, and 0 otherwise.
- `fit(T)`:
  - `@since 3.10`. It uses the same `requireNonNull(element, "element")` and throws NPE.
  - Below the range it returns `minimum`; above it returns `maximum`; otherwise it returns the element.
  - Javadoc has a `\<pre>{@code ...}\</pre>` example.
- `isOverlappedBy(Range<T>)`:
  - Javadoc is "null returns false", with `@throws RuntimeException if ranges cannot be compared`.
  - Code: `other != null && (other.contains(minimum) || other.contains(maximum) || contains(other.minimum))`.
- `isAfterRange`, `isBeforeRange`: same pattern, "null returns false".
- `isAfter`, `isBefore`, `isStartedBy`, `isEndedBy`: "null returns false".
- `isNaturalOrdering()`: `comparator == ComparableComparator.INSTANCE`.
- `getComparator()`: "never returns null".

**Javadoc style**
- Uses `<p>…</p>` paragraphs and `@param name  desc` with two spaces.
- Uses `, null returns false` for lenient methods, and `, not null` plus `@throws NullPointerException if {@code element} is {@code null}` for strict ones.
- Uses `@throws RuntimeException if ranges cannot be compared` for range-vs-range methods.
- Uses `{@code ...}` and `@since x.y.z` (e.g. `3.13.0`, `3.10`).

## Subclasses
- **`NumberRange<N extends Number> extends Range<N>`** (`@since 3.13.0`): `public NumberRange(N, N, Comparator<N>)` just calls `super(...)`.
- **`IntegerRange`, `LongRange`, `DoubleRange`** are `final` and extend `NumberRange`.
  - They have a private constructor calling `super(n1, n2, null)`.
  - They expose static `of(int,int)` or `of(Integer,Integer)` equivalents.
  - They are `@since 3.13.0`.
  - `IntegerRange.toIntStream()` and `LongRange.toLongStream()` are `@since 3.18.0`.
- None of them override `intersectionWith`, `fit`, `containsRange` or the other methods covered above.

## RangeTest (`src/test/java/org/apache/commons/lang3/RangeTest.java`)
- **Class setup:** `class RangeTest extends AbstractLangTest`, JUnit 5, package-private `void testXxx()` methods annotated `@Test`.
  - `@BeforeEach setUp()` creates `byteRange`, `byteRange2`, `byteRange3`, `intRange` (10..20), `longRange`, `floatRange` and `doubleRange`.
- **Imports:** static imports from `LangAssertions`: `assertNullPointerException(Executable)` and `assertIllegalArgumentException(Executable)`. It also uses `assertEquals`, `assertSame`, `assertTrue`, `assertFalse`, `assertNotEquals`.
- **Null and exception patterns:**
  - `assertNullPointerException(() -> intRange.elementCompareTo(null));` (line 179)
  - `testFitNull`: `assertNullPointerException(() -> { intRange.fit(null); });` (212)
  - `assertNullPointerException(() -> Range.of(null, null, lengthComp));` (418), and likewise for `between` (103)
  - `assertIllegalArgumentException(() -> intRange.intersectionWith(null));` (260, `testIntersectionWithNull`)
  - `assertIllegalArgumentException(() -> intRange.intersectionWith(Range.between(0, 9)));` (255, `testIntersectionWithNonOverlapping`)
  - Lenient null: `assertFalse(intRange.contains(null))`, `assertFalse(intRange.containsRange(null))` (with a `// null handling` comment), `assertFalse(intRange.isOverlappedBy(null))`.
- **Comparator tests:**
  - `testBetweenWithCompare`, `testOfWithCompare`, `testIsWithCompare` (lines 74, 389, 375).
  - Each defines `final Comparator\<Integer> c = (o1, o2) -> 0;` ("all integers are equal") and `Comparator\<String> lengthComp = Comparator.comparingInt(String::length);`.
  - Then `assertTrue/False(range.contains(x), "should (not) contain x")` with message strings.
  - `testComparableConstructors` checks `isNaturalOrdering()`.
  - `testConstructorSignatureWithAbstractComparableClasses` uses the `DerivedComparableA/B` nested classes with a `null` comparator.
- **Other relevant tests:**
  - `testContainsRange` (146): comment-sectioned cases for inside, outside, equals, overlaps, touches boundaries, and negative.
  - `testIntersectionWith` (243): `assertSame(x, x.intersectionWith(x))` for each type, plus `assertEquals(Range.between(10, 15), intRange.intersectionWith(Range.between(5, 15)))`.
  - `testIsOverlappedBy` (329), `testElementCompareTo` (178), `testFit` (202).
  - There is **no** existing test of `intersectionWith` with a custom comparator, so the result comparator isn't covered.
- Subclass tests are in `IntegerRangeTest`, `LongRangeTest` and `DoubleRangeTest`. There is no `NumberRangeTest`.

## Versioning and changes.xml
- `pom.xml` is at `<version>3.18.0</version>` (line 29).
- `src/changes/changes.xml` has `3.18.0` as the topmost `<release>` (line 47, `date="2025-07-06"`), with no 3.19.0 section yet.
- A search for `@since 3.19` and `@since 3.20` under `src` found none. `3.19.0` appears only in an unrelated "Bump maven-pmd-plugin … to 3.19.0" line in changes.xml.
- The latest `@since` tags are `3.18.0`, in many files.
- **Entry convention:**
  - Actions are grouped by comment headers such as `\<!-- FIX -->`.
  - Format: `\<action [issue="LANG-nnnn"] type="add|update|fix|remove" dev="ggregory" due-to="Name">Text.\</action>`.
  - The attribute alignment padding is `\<action                   type=` when there is no `issue`.
  - Range-related precedents: `type="add"` "Add IntegerRange.toIntStream().", and 3.13.0's "Make Range constructors more generic #810."
  - A new entry would need a new `\<release version="3.19.0" …>` block above the 3.18.0 one, unless the release maintainers add it separately. Any new API would be tagged `@since 3.19.0`.


---

<sub>54s</sub>

### task (Completed)

### `grep`

**intersectionWith|^import|@since|public static .\* of\\(|getComparator**

`"intersectionWith|^import|@since|public static .* of\(|getComparator" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>15 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/Range.java:19:import java.io.Serializable;
/workspace/src/main/java/org/apache/commons/lang3/Range.java:20:import java.util.Comparator;
/workspace/src/main/java/org/apache/commons/lang3/Range.java:21:import java.util.Objects;
/workspace/src/main/java/org/apache/commons/lang3/Range.java:32: * @since 3.0
/workspace/src/main/java/org/apache/commons/lang3/Range.java:157:     * @since 3.13.0
/workspace/src/main/java/org/apache/commons/lang3/Range.java:159:    public static <T extends Comparable<? super T>> Range<T> of(final T fromInclusive, final T toInclusive) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:180:     * @since 3.13.0
/workspace/src/main/java/org/apache/commons/lang3/Range.java:182:    public static <T> Range<T> of(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:334:     * @since 3.10
/workspace/src/main/java/org/apache/commons/lang3/Range.java:356:    public Comparator<T> getComparator() {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:401:     * @since 3.0.1
/workspace/src/main/java/org/apache/commons/lang3/Range.java:403:    public Range<T> intersectionWith(final Range<T> other) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:411:        final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
/workspace/src/main/java/org/apache/commons/lang3/Range.java:412:        final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
/workspace/src/main/java/org/apache/commons/lang3/Range.java:413:        return of(min, max, getComparator());
```

</details>


### `bash`

**Check project version**

`$ grep -m1 -A0 "<version>" /workspace/pom.xml; git -C /workspace --no-pager log --oneline -1`

```
    <version>85</version>
71dc8d2 Initial import
<shellId: 0 completed with exit code 0>
```


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 385-480)`

<details>
<summary>90 lines</summary>

```
        int result = hashCode;
        if (hashCode == 0) {
            result = 17;
            result = 37 * result + getClass().hashCode();
            result = 37 * result + minimum.hashCode();
            result = 37 * result + maximum.hashCode();
            hashCode = result;
        }
        return result;
    }

    /**
     * Calculate the intersection of {@code this} and an overlapping Range.
     * @param other overlapping Range
     * @return range representing the intersection of {@code this} and {@code other} ({@code this} if equal)
     * @throws IllegalArgumentException if {@code other} does not overlap {@code this}
     * @since 3.0.1
     */
    public Range<T> intersectionWith(final Range<T> other) {
        if (!this.isOverlappedBy(other)) {
            throw new IllegalArgumentException(String.format(
                "Cannot calculate intersection with non-overlapping range %s", other));
        }
        if (this.equals(other)) {
            return this;
        }
        final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
        final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
        return of(min, max, getComparator());
    }

    /**
     * Checks whether this range is after the specified element.
     *
     * @param element  the element to check for, null returns false
     * @return true if this range is entirely after the specified element
     */
    public boolean isAfter(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, minimum) < 0;
    }

    /**
     * Checks whether this range is completely after the specified range.
     *
     * <p>This method may fail if the ranges have two different comparators or element types.</p>
     *
     * @param otherRange  the range to check, null returns false
     * @return true if this range is completely after the specified range
     * @throws RuntimeException if ranges cannot be compared
     */
    public boolean isAfterRange(final Range<T> otherRange) {
        if (otherRange == null) {
            return false;
        }
        return isAfter(otherRange.maximum);
    }

    /**
     * Checks whether this range is before the specified element.
     *
     * @param element  the element to check for, null returns false
     * @return true if this range is entirely before the specified element
     */
    public boolean isBefore(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, maximum) > 0;
    }

    /**
     * Checks whether this range is completely before the specified range.
     *
     * <p>This method may fail if the ranges have two different comparators or element types.</p>
     *
     * @param otherRange  the range to check, null returns false
     * @return true if this range is completely before the specified range
     * @throws RuntimeException if ranges cannot be compared
     */
    public boolean isBeforeRange(final Range<T> otherRange) {
        if (otherRange == null) {
            return false;
        }
        return isBefore(otherRange.minimum);
    }

    /**
     * Checks whether this range ends with the specified element.
     *
     * @param element  the element to check for, null returns false
     * @return true if the specified element occurs within this range
     */
    public boolean isEndedBy(final T element) {
```

</details>


### `grep`

**\<version>3\\.**

`"<version>3\." (pom.xml)`

```
/workspace/pom.xml:  <version>3.18.0</version>
/workspace/pom.xml:      <version>3.0.2</version>
```


### `grep`

**^ public**

`"^    public " (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>28 matches</summary>

```
[grep content: 26 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

Range.java (26 match(es)):
  79:     public static <T extends Comparable<? super T>> Range<T> between(final T fromInclusive, final T toInclusive) {
  103:     public static <T> Range<T> between(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
  120:     public static <T extends Comparable<? super T>> Range<T> is(final T element) {
  138:     public static <T> Range<T> is(final T element, final Comparator<T> comparator) {
  159:     public static <T extends Comparable<? super T>> Range<T> of(final T fromInclusive, final T toInclusive) {
  182:     public static <T> Range<T> of(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
  244:     public boolean contains(final T element) {
  260:     public boolean containsRange(final Range<T> otherRange) {
  279:     public int elementCompareTo(final T element) {
  301:     public boolean equals(final Object obj) {
  336:     public T fit(final T element) {
  356:     public Comparator<T> getComparator() {
  365:     public T getMaximum() {
  374:     public T getMinimum() {
  384:     public int hashCode() {
  403:     public Range<T> intersectionWith(final Range<T> other) {
  422:     public boolean isAfter(final T element) {
  438:     public boolean isAfterRange(final Range<T> otherRange) {
  451:     public boolean isBefore(final T element) {
  467:     public boolean isBeforeRange(final Range<T> otherRange) {
  480:     public boolean isEndedBy(final T element) {
  495:     public boolean isNaturalOrdering() {
  511:     public boolean isOverlappedBy(final Range<T> otherRange) {
  526:     public boolean isStartedBy(final T element) {
  541:     public String toString() {
  560:     public String toString(final String format) {
```

</details>


### Copilot

Methods are alphabetical, so I'll place it after `isStartedBy` and before `toString`.

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 517-545)`

<details>
<summary>27 lines</summary>

```
            || contains(otherRange.minimum);
    }

    /**
     * Tests whether this range starts with the specified element.
     *
     * @param element  the element to check for, null returns false
     * @return true if the specified element occurs within this range
     */
    public boolean isStartedBy(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, minimum) == 0;
    }

    /**
     * Gets the range as a {@link String}.
     *
     * <p>The format of the String is '[<em>min</em>..<em>max</em>]'.</p>
     *
     * @return the {@link String} representation of this range
     */
    @Override
    public String toString() {
        if (toString == null) {
            toString = "[" + minimum + ".." + maximum + "]";
        }
        return toString;
```

</details>


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/Range.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/Range.java updated with changes.
```


### `bash`

**Compile offline**

`$ cd /workspace && mvn -o -q compile 2>&1 | tail -20; echo exit=$?`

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
exit=0
<shellId: 1 completed with exit code 0>
```

</details>


### `bash`

**Inspect RAT report and git status**

`$ cd /workspace && grep -E "^ ?!?\s*[!U]|Unapproved|unapproved" target/rat.txt | head -20; git status --short`

<details>
<summary>14 lines</summary>

```
Files with unapproved licenses:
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
 !????? AGENTS.md
 M src/main/java/org/apache/commons/lang3/Range.java
<shellId: 2 completed with exit code 0>
```

</details>


### Copilot

The RAT failure comes from pre-existing files, not my change. I'll re-run the compile with RAT skipped.

### `bash`

**Compile offline skipping RAT**

`$ cd /workspace && mvn -o -q compile -Drat.skip=true 2>&1 | tail -20; echo done`

```
done
<shellId: 3 completed with exit code 0>
```


### Copilot

I added `Range.span(final Range<T> other)` to `src/main/java/org/apache/commons/lang3/Range.java`. It compiles, but only with RAT skipped: plain `mvn -o -q compile` fails on the RAT license check. I did not run any tests.

**The change**
- The method is at lines 530–550, after `isStartedBy` and before `toString()`. I put it there rather than right after `intersectionWith` because the methods in this file are in alphabetical order.
- It does what the brief specifies. `Objects.requireNonNull(other, "other")` comes first, and it returns `this` if `containsRange(other)`. Otherwise it builds the range from the lower minimum and higher maximum using `getComparator()` and `of(min, max, getComparator())`.
- The Javadoc has the summary, the `<p>` note on overlap and comparator, `@param other  the other range, not null`, `@return`, `@throws NullPointerException` and `@since 3.19.0`.

**Compile**
- The failure is in `apache-rat-plugin`: 11 files have unapproved licenses. They are `AGENTS.md`, `.github/agents/*.md` and `.github/skills/*/SKILL.md`, and none are files I touched.
- `mvn -o -q compile -Drat.skip=true` succeeds with no output.

**Ambiguities**
- `pom.xml` says version `3.18.0`, and I used `@since 3.19.0` as you specified.
- I called `getComparator()` three times instead of caching it in a local. A local named `comparator` would shadow the field of the same name.


---

<sub>54s</sub>

### task (Completed)

### `grep`

**testIntersectionWith|^import|span**

`"testIntersectionWith|^import|span" (src/test/java/org/apache/commons/lang3/RangeTest.java)`

<details>
<summary>14 matches</summary>

```
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:20:import static org.apache.commons.lang3.LangAssertions.assertIllegalArgumentException;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:21:import static org.apache.commons.lang3.LangAssertions.assertNullPointerException;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:22:import static org.junit.jupiter.api.Assertions.assertEquals;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:23:import static org.junit.jupiter.api.Assertions.assertFalse;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:24:import static org.junit.jupiter.api.Assertions.assertNotEquals;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:25:import static org.junit.jupiter.api.Assertions.assertNotNull;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:26:import static org.junit.jupiter.api.Assertions.assertSame;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:27:import static org.junit.jupiter.api.Assertions.assertTrue;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:29:import java.util.Comparator;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:31:import org.junit.jupiter.api.BeforeEach;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:32:import org.junit.jupiter.api.Test;
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:243:    void testIntersectionWith() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:254:    void testIntersectionWithNonOverlapping() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:259:    void testIntersectionWithNull() {
```

</details>


### `grep`

**span\\(|containsRange|public .\*getComparator|isNaturalOrdering**

`"span\(|containsRange|public .*getComparator|isNaturalOrdering" (src/main/java/org/apache/commons/lang3/Range.java)`

```
/workspace/src/main/java/org/apache/commons/lang3/Range.java:260:    public boolean containsRange(final Range<T> otherRange) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:352:     * method never returns null. See {@link #isNaturalOrdering()}.</p>
/workspace/src/main/java/org/apache/commons/lang3/Range.java:356:    public Comparator<T> getComparator() {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:495:    public boolean isNaturalOrdering() {
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 34-80)`

<details>
<summary>42 lines</summary>

```
/**
 * Tests {@link Range}.
 */
@SuppressWarnings("boxing")
class RangeTest extends AbstractLangTest {

    abstract static class AbstractComparable implements Comparable<AbstractComparable> {
        @Override
        public int compareTo(final AbstractComparable o) {
            return 0;
        }
    }
    static final class DerivedComparableA extends AbstractComparable {
        // empty
    }
    static final class DerivedComparableB extends AbstractComparable {
        // empty
    }

    private Range<Byte> byteRange;
    private Range<Byte> byteRange2;
    private Range<Byte> byteRange3;
    private Range<Double> doubleRange;
    private Range<Float> floatRange;
    private Range<Integer> intRange;
    private Range<Long> longRange;

    @BeforeEach
    public void setUp() {
        byteRange = Range.of((byte) 0, (byte) 5);
        byteRange2 = Range.of((byte) 0, (byte) 5);
        byteRange3 = Range.of((byte) 0, (byte) 10);

        intRange = Range.of(10, 20);
        longRange = Range.of(10L, 20L);
        floatRange = Range.of((float) 10, (float) 20);
        doubleRange = Range.of((double) 10, (double) 20);
    }

    @Test
    void testBetweenWithCompare() {
        // all integers are equal
        final Comparator<Integer> c = (o1, o2) -> 0;
        final Comparator<String> lengthComp = Comparator.comparingInt(String::length);
        Range<Integer> rb = Range.between(-10, 20);
        assertFalse(rb.contains(null), "should not contain null");
        assertTrue(rb.contains(10), "should contain 10");
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 238-275)`

<details>
<summary>31 lines</summary>

```
        assertEquals(intRange.hashCode(), intRange.hashCode());
        assertTrue(intRange.hashCode() != 0);
    }

    @Test
    void testIntersectionWith() {
        assertSame(intRange, intRange.intersectionWith(intRange));
        assertSame(byteRange, byteRange.intersectionWith(byteRange));
        assertSame(longRange, longRange.intersectionWith(longRange));
        assertSame(floatRange, floatRange.intersectionWith(floatRange));
        assertSame(doubleRange, doubleRange.intersectionWith(doubleRange));

        assertEquals(Range.between(10, 15), intRange.intersectionWith(Range.between(5, 15)));
    }

    @Test
    void testIntersectionWithNonOverlapping() {
        assertIllegalArgumentException(() -> intRange.intersectionWith(Range.between(0, 9)));
    }

    @Test
    void testIntersectionWithNull() {
        assertIllegalArgumentException(() -> intRange.intersectionWith(null));
    }

    @Test
    void testIsAfter() {
        assertFalse(intRange.isAfter(null));

        assertTrue(intRange.isAfter(5));
        assertFalse(intRange.isAfter(10));
        assertFalse(intRange.isAfter(15));
        assertFalse(intRange.isAfter(20));
        assertFalse(intRange.isAfter(25));
    }

    @Test
    void testIsAfterRange() {
```

</details>


### `grep`

**public static|getMinimum|getMaximum| Range\\(**

`"public static|getMinimum|getMaximum|    Range\(" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>13 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/Range.java:67:     * The getMinimum and getMaximum methods will return the correct values.</p>
/workspace/src/main/java/org/apache/commons/lang3/Range.java:79:    public static <T extends Comparable<? super T>> Range<T> between(final T fromInclusive, final T toInclusive) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:90:     * The getMinimum and getMaximum methods will return the correct values.</p>
/workspace/src/main/java/org/apache/commons/lang3/Range.java:103:    public static <T> Range<T> between(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:120:    public static <T extends Comparable<? super T>> Range<T> is(final T element) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:138:    public static <T> Range<T> is(final T element, final Comparator<T> comparator) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:149:     * The getMinimum and getMaximum methods will return the correct values.</p>
/workspace/src/main/java/org/apache/commons/lang3/Range.java:159:    public static <T extends Comparable<? super T>> Range<T> of(final T fromInclusive, final T toInclusive) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:170:     * The getMinimum and getMaximum methods will return the correct values.</p>
/workspace/src/main/java/org/apache/commons/lang3/Range.java:182:    public static <T> Range<T> of(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:221:    Range(final T element1, final T element2, final Comparator<T> comp) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:365:    public T getMaximum() {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:374:    public T getMinimum() {
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 215-245)`

<details>
<summary>30 lines</summary>

```
     * @param element2  the second element, not null
     * @param comp  the comparator to be used, null for natural ordering
     * @throws NullPointerException when element1 is null.
     * @throws NullPointerException when element2 is null.
     */
    @SuppressWarnings("unchecked")
    Range(final T element1, final T element2, final Comparator<T> comp) {
        Objects.requireNonNull(element1, "element1");
        Objects.requireNonNull(element2, "element2");
        if (comp == null) {
            this.comparator = ComparableComparator.INSTANCE;
        } else {
            this.comparator = comp;
        }
        if (this.comparator.compare(element1, element2) < 1) {
            this.minimum = element1;
            this.maximum = element2;
        } else {
            this.minimum = element2;
            this.maximum = element1;
        }
    }

    /**
     * Checks whether the specified element occurs within this range.
     *
     * @param element  the element to check for, null returns false
     * @return true if the specified element occurs within this range
     */
    public boolean contains(final T element) {
        if (element == null) {
```

</details>


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java updated with changes.
```


### `bash`

**Check span exists and compile**

`$ cd /workspace && grep -n "span(" src/main/java/org/apache/commons/lang3/Range.java; mvn -o -q compile 2>&1 | tail -20`

<details>
<summary>9 lines</summary>

```
544:    public Range<T> span(final Range<T> other) {
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 11 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
<shellId: 4 completed with exit code 0>
```

</details>


### `bash`

**Run the tests**

`$ cd /workspace && grep -n "!?????" target/rat.txt | head; mvn -o -q test -Dtest=RangeTest,IntegerRangeTest,LongRangeTest,DoubleRangeTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -40`

<details>
<summary>18 lines</summary>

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
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 11 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
<shellId: 5 completed with exit code 0>
```

</details>


### `bash`

**Run tests skipping RAT check**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest=RangeTest,IntegerRangeTest,LongRangeTest,DoubleRangeTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -40; grep -h "Tests run" target/surefire-reports/*.txt`

```
Tests run: 27, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.035 s -- in org.apache.commons.lang3.DoubleRangeTest
Tests run: 28, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.030 s -- in org.apache.commons.lang3.IntegerRangeTest
Tests run: 29, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.260 s -- in org.apache.commons.lang3.LongRangeTest
Tests run: 40, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.035 s -- in org.apache.commons.lang3.RangeTest
<shellId: 6 completed with exit code 0>
```


### Copilot

I added 12 `span` tests to `RangeTest.java`, and all 124 tests across the four classes pass. I didn't touch production code.

**Command:** `mvn -o -q test -Drat.skip=true -Dtest=RangeTest,IntegerRangeTest,LongRangeTest,DoubleRangeTest -Dsurefire.failIfNoSpecifiedTests=false`

I had to add `-Drat.skip=true`. Both `mvn -o -q compile` and the plain test command fail on the Apache RAT license check, which reports 11 files with unapproved licenses. The files it names are under `.github/agents/` and `.github/skills/`, so the failure isn't from my change. I didn't edit the pom or those files. `Range.span` already existed at `Range.java:544`, so I didn't need to wait for it.

**Results:**

| Class | Tests run | Failures | Errors |
|---|---|---|---|
| `RangeTest` | 40 | 0 | 0 |
| `IntegerRangeTest` | 28 | 0 | 0 |
| `LongRangeTest` | 29 | 0 | 0 |
| `DoubleRangeTest` | 27 | 0 | 0 |

**New tests**, placed right after the `testIntersectionWith*` tests and before `testIsAfter`:
- **`testSpanNull`:** a null argument throws `NullPointerException`.
- **`testSpanThisContainsOther`:** `assertSame` for an inner range, a shared minimum, a shared maximum and a single element.
- **`testSpanEqualRange`:** an equal range on a different instance returns the receiver, in both directions.
- **`testSpanIdenticalInstance`:** `assertSame` for the int, byte, long, float and double ranges.
- **`testSpanOtherContainsThis`:** the result equals the other range's bounds, including shared-boundary and single-element cases.
- **`testSpanOverlapping`:** both directions.
- **`testSpanDisjoint`:** 10..20 with 30..40 and with 0..5, both directions. It also checks that the gap is included and that the operands aren't modified.
- **`testSpanTouchingBoundaries`:** shared endpoints and adjacent values (20 and 21).
- **`testSpanOtherTypes`:** long, double, byte and String ranges.
- **`testSpanKeepsNaturalOrdering`:** `isNaturalOrdering()` stays true on the result.
- **`testSpanUsesThisComparator`:** with a reverse-order Integer comparator, `assertSame(reverse, result.getComparator())` holds and `isNaturalOrdering()` is false. The minimum and maximum come from that comparator, in disjoint, overlapping and contained cases.
- **`testSpanUsesThisComparatorStringLength`:** the same checks with a String-length comparator. The test data is chosen so natural ordering would give a different result ("aaaa".."dd" versus "c".."bbbbb"). It also covers a range that contains another by length only.

I left out the case where the two ranges have different comparators. The expected result isn't clear from the spec.


---

<sub>2m 17s</sub>

### task (Completed)

### `bash`

**Show diff**

`$ cd /workspace && git --no-pager diff`

<details>
<summary>236 lines</summary>

```diff
diff --git a/src/main/java/org/apache/commons/lang3/Range.java b/src/main/java/org/apache/commons/lang3/Range.java
index ab5c2c5..3881aeb 100644
--- a/src/main/java/org/apache/commons/lang3/Range.java
+++ b/src/main/java/org/apache/commons/lang3/Range.java
@@ -530,6 +530,27 @@ public boolean isStartedBy(final T element) {
         return comparator.compare(element, minimum) == 0;
     }
 
+    /**
+     * Calculates the smallest range that contains both {@code this} range and the specified range.
+     *
+     * <p>The ranges do not need to overlap. The comparator of {@code this} range is used for the result.
+     * This method may fail if the ranges have two different comparators or element types.</p>
+     *
+     * @param other  the other range, not null
+     * @return the smallest range containing both this range and the other range, {@code this} if it already contains {@code other}
+     * @throws NullPointerException if {@code other} is null
+     * @since 3.19.0
+     */
+    public Range<T> span(final Range<T> other) {
+        Objects.requireNonNull(other, "other");
+        if (containsRange(other)) {
+            return this;
+        }
+        final T min = getComparator().compare(minimum, other.minimum) < 0 ? minimum : other.minimum;
+        final T max = getComparator().compare(maximum, other.maximum) > 0 ? maximum : other.maximum;
+        return of(min, max, getComparator());
+    }
+
     /**
      * Gets the range as a {@link String}.
      *
diff --git a/src/test/java/org/apache/commons/lang3/RangeTest.java b/src/test/java/org/apache/commons/lang3/RangeTest.java
index 167dfdf..0960284 100644
--- a/src/test/java/org/apache/commons/lang3/RangeTest.java
+++ b/src/test/java/org/apache/commons/lang3/RangeTest.java
@@ -260,6 +260,200 @@ void testIntersectionWithNull() {
         assertIllegalArgumentException(() -> intRange.intersectionWith(null));
     }
 
+    @Test
+    void testSpanNull() {
+        assertNullPointerException(() -> intRange.span(null));
+    }
+
+    @Test
+    void testSpanThisContainsOther() {
+        // strictly inside
+        assertSame(intRange, intRange.span(Range.between(12, 18)));
+        // shared minimum
+        assertSame(intRange, intRange.span(Range.between(10, 15)));
+        // shared maximum
+        assertSame(intRange, intRange.span(Range.between(15, 20)));
+        // single element
+        assertSame(intRange, intRange.span(Range.is(15)));
+    }
+
+    @Test
+    void testSpanEqualRange() {
+        // equal but different instance: this contains other, so this instance is returned
+        final Range<Integer> equalRange = Range.between(10, 20);
+        assertSame(intRange, intRange.span(equalRange));
+        assertSame(equalRange, equalRange.span(intRange));
+    }
+
+    @Test
+    void testSpanIdenticalInstance() {
+        assertSame(intRange, intRange.span(intRange));
+        assertSame(byteRange, byteRange.span(byteRange));
+        assertSame(longRange, longRange.span(longRange));
+        assertSame(floatRange, floatRange.span(floatRange));
+        assertSame(doubleRange, doubleRange.span(doubleRange));
+    }
+
+    @Test
+    void testSpanOtherContainsThis() {
+        final Range<Integer> other = Range.between(0, 30);
+        final Range<Integer> result = intRange.span(other);
+        assertEquals(other, result);
+        assertEquals(0, result.getMinimum());
+        assertEquals(30, result.getMaximum());
+        // shared minimum
+        assertEquals(Range.between(10, 30), intRange.span(Range.between(10, 30)));
+        // shared maximum
+        assertEquals(Range.between(0, 20), intRange.span(Range.between(0, 20)));
+        // this is a single element
+        assertEquals(Range.between(0, 30), Range.is(15).span(other));
+    }
+
+    @Test
+    void testSpanOverlapping() {
+        // other overlaps the upper end
+        Range<Integer> result = intRange.span(Range.between(15, 30));
+        assertEquals(10, result.getMinimum());
+        assertEquals(30, result.getMaximum());
+        // other overlaps the lower end
+        result = intRange.span(Range.between(0, 15));
+        assertEquals(0, result.getMinimum());
+        assertEquals(20, result.getMaximum());
+        // symmetric calls
+        result = Range.between(15, 30).span(intRange);
+        assertEquals(10, result.getMinimum());
+        assertEquals(30, result.getMaximum());
+        result = Range.between(0, 15).span(intRange);
+        assertEquals(0, result.getMinimum());
+        assertEquals(20, result.getMaximum());
+    }
+
+    @Test
+    void testSpanDisjoint() {
+        final Range<Integer> r1020 = Range.between(10, 20);
+        final Range<Integer> r3040 = Range.between(30, 40);
+        final Range<Integer> r05 = Range.between(0, 5);
+        // other above this
+        Range<Integer> result = r1020.span(r3040);
+        assertEquals(Range.between(10, 40), result);
+        assertEquals(10, result.getMinimum());
+        assertEquals(40, result.getMaximum());
+        // other below this
+        result = r1020.span(r05);
+        assertEquals(Range.between(0, 20), result);
+        assertEquals(0, result.getMinimum());
+        assertEquals(20, result.getMaximum());
+        // reversed roles
+        assertEquals(Range.between(10, 40), r3040.span(r1020));
+        assertEquals(Range.between(0, 20), r05.span(r1020));
+        assertEquals(Range.between(0, 40), r05.span(r3040));
+        assertEquals(Range.between(0, 40), r3040.span(r05));
+        // the result includes the gap
+        assertTrue(r1020.span(r3040).contains(25));
+        // operands are not modified
+        assertEquals(Range.between(10, 20), r1020);
+        assertEquals(Range.between(30, 40), r3040);
+        assertEquals(Range.between(0, 5), r05);
+    }
+
+    @Test
+    void testSpanTouchingBoundaries() {
+        // other starts where this ends
+        assertEquals(Range.between(10, 30), intRange.span(Range.between(20, 30)));
+        // other ends where this starts
+        assertEquals(Range.between(0, 20), intRange.span(Range.between(0, 10)));
+        // symmetric
+        assertEquals(Range.between(10, 30), Range.between(20, 30).span(intRange));
+        assertEquals(Range.between(0, 20), Range.between(0, 10).span(intRange));
+        // adjacent values, no overlap
+        assertEquals(Range.between(10, 21), intRange.span(Range.between(21, 21)));
+        assertEquals(Range.between(9, 20), intRange.span(Range.between(9, 9)));
+    }
+
+    @Test
+    void testSpanOtherTypes() {
+        assertEquals(Range.between(0L, 30L), longRange.span(Range.between(0L, 30L)));
+        assertEquals(Range.between(10L, 50L), longRange.span(Range.between(40L, 50L)));
+        assertEquals(Range.between(-1.5, 20.0), doubleRange.span(Range.between(-1.5, 0.5)));
+        assertEquals(Range.between((byte) 0, (byte) 10), byteRange.span(byteRange3));
+        assertEquals(Range.between("a", "z"), Range.between("b", "c").span(Range.between("a", "z")));
+    }
+
+    @Test
+    void testSpanKeepsNaturalOrdering() {
+        final Range<Integer> result = intRange.span(Range.between(30, 40));
+        assertTrue(result.isNaturalOrdering());
+        final Range<Integer> contained = intRange.span(Range.between(12, 18));
+        assertTrue(contained.isNaturalOrdering());
+    }
+
+    @Test
+    void testSpanUsesThisComparator() {
+        final Comparator<Integer> reverse = Comparator.reverseOrder();
+        // with the reverse comparator "minimum" is the larger number
+        final Range<Integer> thisRange = Range.of(20, 10, reverse);
+        assertEquals(20, thisRange.getMinimum());
+        assertEquals(10, thisRange.getMaximum());
+        final Range<Integer> otherRange = Range.of(5, 1, reverse);
+        // disjoint
+        Range<Integer> result = thisRange.span(otherRange);
+        assertSame(reverse, result.getComparator());
+        assertFalse(result.isNaturalOrdering());
+        assertEquals(20, result.getMinimum());
+        assertEquals(1, result.getMaximum());
+        // the other direction
+        result = otherRange.span(thisRange);
+        assertSame(reverse, result.getComparator());
+        assertFalse(result.isNaturalOrdering());
+        assertEquals(20, result.getMinimum());
+        assertEquals(1, result.getMaximum());
+        // another disjoint pair on the other side
+        result = thisRange.span(Range.of(40, 30, reverse));
+        assertSame(reverse, result.getComparator());
+        assertEquals(40, result.getMinimum());
+        assertEquals(10, result.getMaximum());
+        // overlapping
+        result = thisRange.span(Range.of(15, 5, reverse));
+        assertSame(reverse, result.getComparator());
+        assertEquals(20, result.getMinimum());
+        assertEquals(5, result.getMaximum());
+        // contained: same instance, same comparator
+        final Range<Integer> inner = Range.of(15, 12, reverse);
+        assertSame(thisRange, thisRange.span(inner));
+        assertSame(reverse, thisRange.span(inner).getComparator());
+        // contains this
+        result = inner.span(thisRange);
+        assertSame(reverse, result.getComparator());
+        assertEquals(20, result.getMinimum());
+        assertEquals(10, result.getMaximum());
+    }
+
+    @Test
+    void testSpanUsesThisComparatorStringLength() {
+        final Comparator<String> lengthComp = Comparator.comparingInt(String::length);
+        final Range<String> thisRange = Range.of("c", "dd", lengthComp);
+        final Range<String> otherRange = Range.of("aaaa", "bbbbb", lengthComp);
+        // natural ordering would give "aaaa".."dd"; length ordering gives "c".."bbbbb"
+        Range<String> result = thisRange.span(otherRange);
+        assertSame(lengthComp, result.getComparator());
+        assertFalse(result.isNaturalOrdering());
+        assertEquals("c", result.getMinimum());
+        assertEquals("bbbbb", result.getMaximum());
+        result = otherRange.span(thisRange);
+        assertSame(lengthComp, result.getComparator());
+        assertEquals("c", result.getMinimum());
+        assertEquals("bbbbb", result.getMaximum());
+        // contained by length even though not by natural ordering
+        final Range<String> wide = Range.of("zz", "yyyyyy", lengthComp);
+        final Range<String> narrow = Range.of("aaa", "bbbb", lengthComp);
+        assertSame(wide, wide.span(narrow));
+        // overlapping by length
+        result = Range.of("a", "bbb", lengthComp).span(Range.of("zz", "yyyy", lengthComp));
+        assertSame(lengthComp, result.getComparator());
+        assertEquals("a", result.getMinimum());
+        assertEquals("yyyy", result.getMaximum());
+    }
+
     @Test
     void testIsAfter() {
         assertFalse(intRange.isAfter(null));
<shellId: 7 completed with exit code 0>
```

</details>


### `bash`

**Run RangeTest and inspect imports**

`$ cd /workspace && mvn -o -q -Drat.skip=true -Dtest=RangeTest test 2>&1 | tail -30; grep -n "import\|static Range<T> of\|getComparator\|Objects" src/main/java/org/apache/commons/lang3/Range.java | head -40; git status --short`

<details>
<summary>18 lines</summary>

```
19:import java.io.Serializable;
20:import java.util.Comparator;
21:import java.util.Objects;
222:        Objects.requireNonNull(element1, "element1");
223:        Objects.requireNonNull(element2, "element2");
281:        Objects.requireNonNull(element, "element");
338:        Objects.requireNonNull(element, "element");
356:    public Comparator<T> getComparator() {
411:        final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
412:        final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
413:        return of(min, max, getComparator());
545:        Objects.requireNonNull(other, "other");
549:        final T min = getComparator().compare(minimum, other.minimum) < 0 ? minimum : other.minimum;
550:        final T max = getComparator().compare(maximum, other.maximum) > 0 ? maximum : other.maximum;
551:        return of(min, max, getComparator());
 M src/main/java/org/apache/commons/lang3/Range.java
 M src/test/java/org/apache/commons/lang3/RangeTest.java
<shellId: 8 completed with exit code 0>
```

</details>


### `bash`

**Check changes.xml and containsRange**

`$ cd /workspace && grep -n "Range" src/changes/changes.xml | head -5; grep -n "<release" src/changes/changes.xml | head -2; sed -n 505,530p src/main/java/org/apache/commons/lang3/Range.java; grep -n "containsRange" -A12 src/main/java/org/apache/commons/lang3/Range.java | head -30`

<details>
<summary>60 lines</summary>

```
119:    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add IntegerRange.toIntStream().</action>
120:    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add LongRange.toLongStream().</action>
379:    <action                   type="fix" dev="ggregory" due-to="Rushi98, Gary Gregory">Add test idea for RangeTest from PR #815 by Rushi98, but with a new comment.</action>
380:    <action issue="LANG-1674" type="fix" dev="ggregory" due-to="singhbaljit, Gary Gregory">Make Range constructors more generic #810.</action>
528:    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add NumberRange, DoubleRange, IntegerRange, LongRange.</action>
47:  <release version="3.18.0" date="2025-07-06" description="This is a feature and maintenance release. Java 8 or later is required.">
162:  <release version="3.17.0" date="2024-08-24" description="This is a feature and maintenance release. Java 8 or later is required.">
     *
     * @param otherRange  the range to test, null returns false
     * @return true if the specified range overlaps with this
     *  range; otherwise, {@code false}
     * @throws RuntimeException if ranges cannot be compared
     */
    public boolean isOverlappedBy(final Range<T> otherRange) {
        if (otherRange == null) {
            return false;
        }
        return otherRange.contains(minimum)
            || otherRange.contains(maximum)
            || contains(otherRange.minimum);
    }

    /**
     * Tests whether this range starts with the specified element.
     *
     * @param element  the element to check for, null returns false
     * @return true if the specified element occurs within this range
     */
    public boolean isStartedBy(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, minimum) == 0;
260:    public boolean containsRange(final Range<T> otherRange) {
261-        if (otherRange == null) {
262-            return false;
263-        }
264-        return contains(otherRange.minimum)
265-            && contains(otherRange.maximum);
266-    }
267-
268-    /**
269-     * Checks where the specified element occurs relative to this range.
270-     *
271-     * <p>The API is reminiscent of the Comparable interface returning {@code -1} if
272-     * the element is before the range, {@code 0} if contained within the range and
--
546:        if (containsRange(other)) {
547-            return this;
548-        }
549-        final T min = getComparator().compare(minimum, other.minimum) < 0 ? minimum : other.minimum;
550-        final T max = getComparator().compare(maximum, other.maximum) > 0 ? maximum : other.maximum;
551-        return of(min, max, getComparator());
552-    }
553-
554-    /**
555-     * Gets the range as a {@link String}.
556-     *
557-     * <p>The format of the String is '[<em>min</em>..<em>max</em>]'.</p>
558-     *
<shellId: 9 completed with exit code 0>
```

</details>


### `bash`

**View top of changes.xml**

`$ cd /workspace && sed -n 44,60p src/changes/changes.xml`

<details>
<summary>18 lines</summary>

```
    <title>Apache Commons Lang Release Notes</title>
  </properties>
  <body>
  <release version="3.18.0" date="2025-07-06" description="This is a feature and maintenance release. Java 8 or later is required.">
    <!-- FIX -->
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix flaky FileUtilsWaitForTest.testWaitForNegativeDuration().</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Pick up exec-maven-plugin version from parent POM.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Speed up and sanitize StopWatchTest.</action>
    <action                   type="fix" dev="ggregory" due-to="Fabrice Benhamouda">Fix handling of non-ASCII letters and numbers in RandomStringUtils #1273.</action>
    <action                   type="fix" dev="ggregory" due-to="OSS-Fuzz, Gary Gregory">Rewrite ClassUtils.getClass(...) without recursion to avoid StackOverflowError on very long inputs.
                              OSS-Fuzz Issue 42522972: apache-commons-text:StringSubstitutorInterpolatorFuzzer: Security exception in org.apache.commons.lang3.ClassUtils.getClass.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Remove trailing whitespace in StopWatch exception messages.</action>
    <action issue="LANG-1754" type="fix" dev="ggregory" due-to="vhbcm">Use getAllSuperclassesAndInterfaces() in getMatchingMethod() #1289.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Add details to the ArrayFill Javadoc.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Add details to the ArraySorter Javadoc.</action>
    <action                   type="fix" dev="ggregory" due-to="Capt. Cutlass">Fix broken URL to project location in Maven Central #1296.</action>
    <action issue="LANG-1753" type="fix" dev="ggregory" due-to="Capt. Cutlass">StringUtils.replaceEachRepeatedly regression in 3.11+ #1297.</action>
<shellId: 10 completed with exit code 0>
```

</details>


### Copilot

I found no concrete problems. `Range#span` and its tests meet the spec.

I ran `mvn -o -q -Drat.skip=true -Dtest=RangeTest test`. It compiled and passed with no output, which `-q` gives on success. I did not look at per-test counts.

- **Null handling:** `Objects.requireNonNull(other, "other")` runs first, so a null argument throws `NullPointerException`. This matches the Javadoc `@throws`. It also avoids `containsRange(null)`, which would return false instead of throwing.
- **Containment:** `containsRange(other)` returns `this`, the same instance. `containsRange` uses `this` range's comparator, so a range that contains `other` only under a custom ordering is still returned as-is.
- **Comparator:** The min and max comparisons use `getComparator()`, and the result is built with `of(min, max, getComparator())`. The result therefore uses this range's comparator. A reverse-order test and a string-length test cover this.
- **Disjoint ranges:** For non-overlapping ranges, the min comes from whichever range has the smaller minimum and the max from whichever has the larger maximum. `of` receives them in the right order for the comparator.
- **Conventions and tests:**
  - The change uses final parameters and locals, 4-space indentation and Java 8 constructs.
  - The Javadoc has `@since 3.19.0`, `@param`, `@return` and `@throws`.
  - Tests cover null, contained, equal, identical, overlapping, disjoint and touching ranges, other element types, and natural ordering.

One minor, non-blocking observation: `src/changes/changes.xml` has no entry for this addition. The top release block there is 3.18.0, and no 3.19.0 section exists. Many Commons Lang additions do get an entry, but that is optional and the maintainer can add it.


---

<sub>2m 37s</sub>

### Copilot

I added `Range#span(Range<T> other)` in `Range.java`, with Javadoc (`@since 3.19.0`) and 12 new tests in `RangeTest`.

- **Smallest enclosing range:** `span` takes the lower of the two minimums and the higher of the two maximums, using this range's comparator. The ranges don't need to overlap.
- **Containment:** if this range already contains `other`, it returns the same instance.
- **Null:** a `null` argument throws `NullPointerException`. The null check runs first, because `containsRange(null)` would otherwise return `false`.

I added no `changes.xml` entry, since the file has no 3.19.0 section yet.

`RangeTest`, `IntegerRangeTest`, `LongRangeTest` and `DoubleRangeTest` all pass (124 tests). A reviewer found no problems.

Plain `mvn -o -q compile` fails on the RAT license check. It reports unapproved licenses in `AGENTS.md`, `.github/agents/*.md` and `.github/skills/*/SKILL.md`, none of which I touched. I ran everything with `-Drat.skip=true`.

I did not test a span between two ranges that have different comparators, because the spec doesn't say what the result should be.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
