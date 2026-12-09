# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `35efc977-0efc-485a-b7d5-0090252fc8c4`  
> - **Started:** 12/9/2026, 9:26:33 PM  
> - **Duration:** 2m 25s  
> - **Exported:** 12/9/2026, 9:28:58 PM  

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

<sub>3s</sub>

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

<sub>5s</sub>

### task (Completed)

### `grep`

**^\\s\*(public|private|protected|static|final).\*\[({;\]\\s\*\$**

`"^\s*(public|private|protected|static|final).*[({;]\s*$" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>39 matches</summary>

```
[grep content: 37 matches across 1 file(s) under src/main/java/org/apache/commons/lang3; delimited groups]

Range.java (37 match(es)):
  34: public class Range<T> implements Serializable {
  37:     private enum ComparableComparator implements Comparator {
  48:         public int compare(final Object obj1, final Object obj2) {
  58:     private static final long serialVersionUID = 1L;
  79:     public static <T extends Comparable<? super T>> Range<T> between(final T fromInclusive, final T toInclusive) {
  103:     public static <T> Range<T> between(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
  120:     public static <T extends Comparable<? super T>> Range<T> is(final T element) {
  138:     public static <T> Range<T> is(final T element, final Comparator<T> comparator) {
  159:     public static <T extends Comparable<? super T>> Range<T> of(final T fromInclusive, final T toInclusive) {
  182:     public static <T> Range<T> of(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
  189:     private final Comparator<T> comparator;
  194:     private transient int hashCode;
  199:     private final T maximum;
  204:     private final T minimum;
  209:     private transient String toString;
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
  411:         final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
  412:         final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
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


### `glob`

**src/\*\*/\*Range\*.java**

`"src/**/*Range*.java"`

<details>
<summary>11 matches</summary>

```
./src/main/java/org/apache/commons/lang3/NumberRange.java
./src/test/java/org/apache/commons/lang3/LongRangeTest.java
./src/main/java/org/apache/commons/lang3/LongRange.java
./src/test/java/org/apache/commons/lang3/CharRangeTest.java
./src/test/java/org/apache/commons/lang3/DoubleRangeTest.java
./src/test/java/org/apache/commons/lang3/RangeTest.java
./src/main/java/org/apache/commons/lang3/CharRange.java
./src/test/java/org/apache/commons/lang3/IntegerRangeTest.java
./src/main/java/org/apache/commons/lang3/Range.java
./src/main/java/org/apache/commons/lang3/DoubleRange.java
./src/main/java/org/apache/commons/lang3/IntegerRange.java
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 17-300)`

<details>
<summary>263 lines</summary>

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
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 300-580)`

<details>
<summary>248 lines</summary>

```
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
        return String.format(format, minimum, maximum, comparator);
    }

}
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


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/IntegerRange.java.**

`/workspace/src/main/java/org/apache/commons/lang3/IntegerRange.java (lines 17-200)`

<details>
<summary>72 lines</summary>

```

package org.apache.commons.lang3;

import java.util.stream.IntStream;

/**
 * Specializes {@link NumberRange} for {@link Integer}s.
 *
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

**static .\* of\\(|private .\*Range\\(|public .\*Range\\(|@Override|intersectionWith|Range\<.\*> \\w+\\(**

`"static .* of\(|private .*Range\(|public .*Range\(|@Override|intersectionWith|Range<.*> \w+\(" (src/main/java/org/apache/commons/lang3/LongRange.java, src/main/java/org/apache/commons/lang3/DoubleRange.java, src/main/java/org/apache/commons/lang3/IntegerRange.java, src/main/java/org/apache/commons/lang3/CharRange.java)`

<details>
<summary>17 matches</summary>

```
src/main/java/org/apache/commons/lang3/IntegerRange.java:50:    public static IntegerRange of(final int fromInclusive, final int toInclusive) {
src/main/java/org/apache/commons/lang3/IntegerRange.java:70:    public static IntegerRange of(final Integer fromInclusive, final Integer toInclusive) {
src/main/java/org/apache/commons/lang3/IntegerRange.java:82:    private IntegerRange(final Integer number1, final Integer number2) {
src/main/java/org/apache/commons/lang3/DoubleRange.java:48:    public static DoubleRange of(final double fromInclusive, final double toInclusive) {
src/main/java/org/apache/commons/lang3/DoubleRange.java:68:    public static DoubleRange of(final Double fromInclusive, final Double toInclusive) {
src/main/java/org/apache/commons/lang3/DoubleRange.java:80:    private DoubleRange(final Double number1, final Double number2) {
src/main/java/org/apache/commons/lang3/CharRange.java:77:        @Override
src/main/java/org/apache/commons/lang3/CharRange.java:87:        @Override
src/main/java/org/apache/commons/lang3/CharRange.java:126:        @Override
src/main/java/org/apache/commons/lang3/CharRange.java:226:    private CharRange(char start, char end, final boolean negated) {
src/main/java/org/apache/commons/lang3/CharRange.java:279:    @Override
src/main/java/org/apache/commons/lang3/CharRange.java:315:    @Override
src/main/java/org/apache/commons/lang3/CharRange.java:339:    @Override
src/main/java/org/apache/commons/lang3/CharRange.java:349:    @Override
src/main/java/org/apache/commons/lang3/LongRange.java:50:    public static LongRange of(final long fromInclusive, final long toInclusive) {
src/main/java/org/apache/commons/lang3/LongRange.java:70:    public static LongRange of(final Long fromInclusive, final Long toInclusive) {
src/main/java/org/apache/commons/lang3/LongRange.java:82:    private LongRange(final Long number1, final Long number2) {
```

</details>


### `grep`

**extends Range|new Range\<|Range\\.of\\(|Range\\.between\\(**

`"extends Range|new Range<|Range\.of\(|Range\.between\(" (src/main)`

```
src/main/java/org/apache/commons/lang3/Range.java:104:        return new Range<>(fromInclusive, toInclusive, comparator);
src/main/java/org/apache/commons/lang3/Range.java:183:        return new Range<>(fromInclusive, toInclusive, comparator);
src/main/java/org/apache/commons/lang3/Range.java:320:     * Range<Integer> range = Range.between(16, 64);
src/main/java/org/apache/commons/lang3/NumberRange.java:31:public class NumberRange<N extends Number> extends Range<N> {
src/main/java/org/apache/commons/lang3/time/DurationUtils.java:44:    static final LongRange LONG_TO_INT_RANGE = LongRange.of(NumberUtils.LONG_INT_MIN_VALUE, NumberUtils.LONG_INT_MAX_VALUE);
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 17-140)`

<details>
<summary>105 lines</summary>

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
        assertTrue(rangeB.contains(derivedComparableB));
    }

    @Test
    void testContains() {
        assertFalse(intRange.contains(null));

        assertFalse(intRange.contains(5));
        assertTrue(intRange.contains(10));
        assertTrue(intRange.contains(15));
```

</details>


### `grep`

**^\\s\*(public |private )?(static )?(void|\\w+) \\w+\\(.\*\\{|@Test|@SuppressWarnings|@Deprecated**

`"^\s*(public |private )?(static )?(void|\w+) \w+\(.*\{|@Test|@SuppressWarnings|@Deprecated" (src/test/java/org/apache/commons/lang3/RangeTest.java)`

<details>
<summary>62 matches</summary>

```
[grep content: 60 matches across 1 file(s) under src/test/java/org/apache/commons/lang3; delimited groups]

RangeTest.java (60 match(es)):
  37: @SuppressWarnings("boxing")
  42:         public int compareTo(final AbstractComparable o) {
  62:     public void setUp() {
  73:     @Test
  74:     void testBetweenWithCompare() {
  106:     @SuppressWarnings({"rawtypes", "unchecked"})
  107:     @Test
  108:     void testComparableConstructors() {
  116:     @Test
  117:     void testConstructorSignatureWithAbstractComparableClasses() {
  134:     @Test
  135:     void testContains() {
  145:     @Test
  146:     void testContainsRange() {
  177:     @Test
  178:     void testElementCompareTo() {
  188:     @Test
  189:     void testEqualsObject() {
  201:     @Test
  202:     void testFit() {
  210:     @Test
  211:     void testFitNull() {
  217:     @Test
  218:     void testGetMaximum() {
  225:     @Test
  226:     void testGetMinimum() {
  233:     @Test
  234:     void testHashCode() {
  242:     @Test
  243:     void testIntersectionWith() {
  253:     @Test
  254:     void testIntersectionWithNonOverlapping() {
  258:     @Test
  259:     void testIntersectionWithNull() {
  263:     @Test
  264:     void testIsAfter() {
  274:     @Test
  275:     void testIsAfterRange() {
  290:     @Test
  291:     void testIsBefore() {
  301:     @Test
  302:     void testIsBeforeRange() {
  317:     @Test
  318:     void testIsEndedBy() {
  328:     @Test
  329:     void testIsOverlappedBy() {
  363:     @Test
  364:     void testIsStartedBy() {
  374:     @Test
  375:     void testIsWithCompare() {
  388:     @Test
  389:     void testOfWithCompare() {
  421:     @Test
  422:     void testRangeOfChars() {
  428:     @Test
  429:     void testSerializing() {
  433:     @Test
  434:     void testToString() {
  442:     @Test
  443:     void testToStringFormat() {
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 144-262)`

<details>
<summary>96 lines</summary>

```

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

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 372-450)`

<details>
<summary>68 lines</summary>

```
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

    @Test
    void testRangeOfChars() {
        final Range<Character> chars = Range.between('a', 'z');
        assertTrue(chars.contains('b'));
        assertFalse(chars.contains('B'));
    }

    @Test
    void testSerializing() {
        SerializationUtils.clone(intRange);
    }

    @Test
    void testToString() {
        assertNotNull(byteRange.toString());

        final String str = intRange.toString();
        assertEquals("[10..20]", str);
        assertEquals("[-20..-10]", Range.between(-20, -10).toString());
    }

    @Test
    void testToStringFormat() {
        final String str = intRange.toString("From %1$s to %2$s");
        assertEquals("From 10 to 20", str);
    }
}
```

</details>


### `grep`

**intersectionWith|class |extends**

`"intersectionWith|class |extends" (src/test/java/org/apache/commons/lang3/IntegerRangeTest.java)`

```
src/test/java/org/apache/commons/lang3/IntegerRangeTest.java:39:class IntegerRangeTest extends AbstractLangTest {
src/test/java/org/apache/commons/lang3/IntegerRangeTest.java:183:        assertSame(range1, range1.intersectionWith(range1));
src/test/java/org/apache/commons/lang3/IntegerRangeTest.java:185:        assertEquals(Range.of(10, 15), range1.intersectionWith(Range.of(5, 15)));
src/test/java/org/apache/commons/lang3/IntegerRangeTest.java:190:        assertIllegalArgumentException(() -> range1.intersectionWith(Range.of(0, 9)));
src/test/java/org/apache/commons/lang3/IntegerRangeTest.java:195:        assertIllegalArgumentException(() -> range1.intersectionWith(null));
```


### `grep`

**class |@since**

`"class |@since" (src/main/java/org/apache/commons/lang3/LongRange.java, src/main/java/org/apache/commons/lang3/DoubleRange.java)`

<details>
<summary>7 matches</summary>

```
src/main/java/org/apache/commons/lang3/DoubleRange.java:24: * This class is not designed to interoperate with other NumberRanges
src/main/java/org/apache/commons/lang3/DoubleRange.java:27: * @since 3.13.0
src/main/java/org/apache/commons/lang3/DoubleRange.java:29:public final class DoubleRange extends NumberRange<Double> {
src/main/java/org/apache/commons/lang3/LongRange.java:26: * This class is not designed to interoperate with other NumberRanges
src/main/java/org/apache/commons/lang3/LongRange.java:29: * @since 3.13.0
src/main/java/org/apache/commons/lang3/LongRange.java:31:public final class LongRange extends NumberRange<Long> {
src/main/java/org/apache/commons/lang3/LongRange.java:91:     * @since 3.18.0
```

</details>


### `grep`

**class CharRange**

`"class CharRange" (src/main/java/org/apache/commons/lang3/CharRange.java)`

```
src/main/java/org/apache/commons/lang3/CharRange.java:34:final class CharRange implements Iterable<Character>, Serializable {
```


### `grep`

**\<version>3\\.\\d+\\.\\d+(-SNAPSHOT)?\</version>**

`"<version>3\.\d+\.\d+(-SNAPSHOT)?</version>" (pom.xml)`

```
pom.xml:29:  <version>3.18.0</version>
pom.xml:99:      <version>3.0.2</version>
```


### Copilot

`Range` is a plain non-final class, and nothing in the subclasses would block a new `span` method. I only read files; nothing was edited.

## 1. `Range.java` fields (lines 186–209)

```java
private final Comparator<T> comparator;     // "The ordering scheme used in this range."  (189)
private transient int hashCode;             // cached
private final T maximum;                    // "The maximum value in this range (inclusive)." (199)
private final T minimum;                    // "The minimum value in this range (inclusive)." (204)
private transient String toString;          // cached
```
- The class is `public class Range<T> implements Serializable` (line 34), with `serialVersionUID = 1L`.
- The private enum `ComparableComparator` (lines 37–51) is the natural-ordering comparator, a singleton `INSTANCE`.

## 2. Implementations

**Constructor** (package-private, lines 209–232):
```java
Range(final T element1, final T element2, final Comparator<T> comp) {
    Objects.requireNonNull(element1, "element1");
    Objects.requireNonNull(element2, "element2");
    if (comp == null) { this.comparator = ComparableComparator.INSTANCE; } else { this.comparator = comp; }
    if (this.comparator.compare(element1, element2) < 1) { minimum = element1; maximum = element2; }
    else { minimum = element2; maximum = element1; }
}
```
- The arguments may come in either order, because the constructor sorts them.
- A null comparator becomes the natural-ordering singleton.

**Static factories**
- `of(T, T)` at line 159 delegates to `of(from, to, null)`.
- `of(T, T, Comparator<T>)` at line 182 is `return new Range<>(fromInclusive, toInclusive, comparator);`.
- `between(...)` (lines 79 and 103) is `@Deprecated`.
- `is(T)` and `is(T, Comparator)` delegate to `of(element, element, ...)`.

**`isNaturalOrdering`** (line 495):
```java
return comparator == ComparableComparator.INSTANCE;
```

**`containsRange`** (line 260):
```java
if (otherRange == null) { return false; }
return contains(otherRange.minimum) && contains(otherRange.maximum);
```

**`intersectionWith`** (line 403):
```java
if (!this.isOverlappedBy(other)) {
    throw new IllegalArgumentException(String.format(
        "Cannot calculate intersection with non-overlapping range %s", other));
}
if (this.equals(other)) { return this; }
final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
return of(min, max, getComparator());
```
- It builds the result with the static `of(...)`, not `new`, and passes `getComparator()`.
- If `this` has natural ordering, the result's comparator is the same `INSTANCE`, so `isNaturalOrdering()` stays true.
- A null `other` makes `isOverlappedBy` return false, so it throws `IllegalArgumentException`, not an NPE.

**Related methods**
- `isOverlappedBy` (line 511) is `other.contains(minimum) || other.contains(maximum) || contains(other.minimum)`.
- `equals` (line 301) compares the class, min and max, and ignores the comparator.
- `hashCode` (line 384) includes `getClass()`.

## 3. Javadoc style and `@since` of siblings

**Style**
- The summary line is a sentence like "Checks whether…" or "Tests whether…".
- Longer notes go in `<p>…</p>` blocks.
- Parameter text has two spaces after the name, for example `@param otherRange  the range to check, null returns false`.
- A recurring note is "This method may fail if the ranges have two different comparators or element types.", followed by `@throws RuntimeException if ranges cannot be compared`.
- `@param`, `@return` and `@throws` use `{@code ...}`.
- Parameters and fields are declared `final`.

**`@since` tags**
- `intersectionWith`: `@since 3.0.1`. Its Javadoc is terse:
```java
/**
 * Calculate the intersection of {@code this} and an overlapping Range.
 * @param other overlapping Range
 * @return range representing the intersection of {@code this} and {@code other} ({@code this} if equal)
 * @throws IllegalArgumentException if {@code other} does not overlap {@code this}
 * @since 3.0.1
 */
```
- `fit`: `@since 3.10`.
- `of(...)`: `@since 3.13.0`.
- `IntegerRange.toIntStream` and `LongRange` line 91: `@since 3.18.0`.
- Most other methods have no `@since`; the class is `@since 3.0`.
- `pom.xml` line 29 is `3.18.0`. That is the current version, so I couldn't tell whether a new method should be `@since 3.18.0` or `3.19.0`. Check `RELEASE-NOTES` or `src/changes` before choosing.
- Methods are in alphabetical order, so `span` would go between `old`/`isStartedBy` and `toString`, i.e. after `isStartedBy` (line 526).

## 4. `RangeTest.java` structure

- Declaration: `@SuppressWarnings("boxing") class RangeTest extends AbstractLangTest`. It is package-private with JUnit 5.
- Nested helpers: `AbstractComparable`, `DerivedComparableA` and `DerivedComparableB` (lines 39–52).
- Fixture fields (lines 54–60): `byteRange`, `byteRange2`, `byteRange3`, `doubleRange`, `floatRange`, `intRange`, `longRange`.
- `@BeforeEach public void setUp()` (line 61) sets them:
  - `byteRange = Range.of((byte) 0, (byte) 5)`, `byteRange2` is the same, `byteRange3 = Range.of((byte) 0, (byte) 10)`.
  - `intRange = Range.of(10, 20)`.
  - `longRange = Range.of(10L, 20L)`, `floatRange = Range.of((float) 10, (float) 20)`, `doubleRange = Range.of((double) 10, (double) 20)`.
- Naming: `void testXxx()` with `@Test`, in alphabetical order. For example `testIntersectionWith`, `testIntersectionWithNonOverlapping` and `testIntersectionWithNull` are at lines 243–261.
- A new `testSpan*` would go after `testSerializing` (line 429) and before `testToString`, since `testSerializing` is the last test alphabetically before it.
- Assertions are static imports. The imports are `LangAssertions.assertIllegalArgumentException` and `assertNullPointerException`, plus `assertEquals`, `assertFalse`, `assertNotEquals`, `assertNotNull`, `assertSame` and `assertTrue`.
- Assertions mostly have no message. Message strings appear only in the `*WithCompare` tests.
- Tests use `Range.between(...)` heavily, and `Range.of(...)` in `testOfWithCompare`.
- Custom comparators are local variables, for example `final Comparator<Integer> c = (o1, o2) -> 0;` and `Comparator.comparingInt(String::length)`.
- `testIntersectionWith` (243) uses `assertSame` for identity, then `assertEquals(Range.between(10, 15), intRange.intersectionWith(Range.between(5, 15)))`.
- `testContainsRange` (146) uses `//` comment sections: null, inside, outside, equals, overlaps, boundaries, negative.
- `testComparableConstructors` (107) uses `isNaturalOrdering()`. It is annotated `@SuppressWarnings({"rawtypes","unchecked"})`.
- No existing test covers `isNaturalOrdering` against a custom comparator in `RangeTest`.

## 5. Subclasses and factory methods

- **`NumberRange<N extends Number> extends Range<N>`** (`@since 3.13.0`) has only a public constructor `NumberRange(N, N, Comparator<N>)` that calls `super(...)`. It overrides nothing.
- **`IntegerRange`, `LongRange`, `DoubleRange`** are `final class X extends NumberRange<...>`, each with a private constructor `X(n1, n2)` that calls `super(n1, n2, null)`.
  - They define static `of(int, int)` and `of(Integer, Integer)` (and the long and double equivalents), which return the subclass type.
  - Static methods are hidden, not overridden, and these have different parameter types from `Range.of(T, T)`.
  - `IntegerRange` and `LongRange` add `toIntStream()` and a long stream method, `@since 3.18.0`.
  - None of them override any instance method such as `intersectionWith`.
- **Consequence for `span`:**
  - An inherited instance method on `Range\<T>` that builds its result with `Range.of(min, max, getComparator())`, like `intersectionWith`, returns a plain `Range\<N>`, not an `IntegerRange`.
  - Subclasses would not return their own type unless they override it. That is consistent with `intersectionWith`.
  - `IntegerRange` is final and its constructor is private, so `Range` code can't build one.
  - Using `equals` on a span result is class-sensitive, since `equals` compares `getClass()`. `IntegerRange.of(1,2).equals(Range.of(1,2))` is false.
- **`CharRange`** is package-private, `final class CharRange implements Iterable<Character>, Serializable`. It does not extend `Range`.
- **Other main-code uses:** the only use of `Range` factories outside `Range.java` is `LongRange.of` at `time/DurationUtils.java:44`. No other main code extends `Range` or calls `new Range<>`.

## 6. Existing tests

- `RangeTest` covers `containsRange` (`testContainsRange`, 146–175) and `intersectionWith` (243–261).
- `isNaturalOrdering` is exercised in `testComparableConstructors` (107–114).
- `IntegerRangeTest` (line 39) mirrors `intersectionWith` at lines 183–195, and `LongRangeTest` and `DoubleRangeTest` probably do the same.
- There is no existing `span` test.


---

<sub>54s</sub>

### task (Completed)

### `grep`

**isStartedBy|^import|public String toString|@since**

`"isStartedBy|^import|public String toString|@since" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>11 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/Range.java:19:import java.io.Serializable;
/workspace/src/main/java/org/apache/commons/lang3/Range.java:20:import java.util.Comparator;
/workspace/src/main/java/org/apache/commons/lang3/Range.java:21:import java.util.Objects;
/workspace/src/main/java/org/apache/commons/lang3/Range.java:32: * @since 3.0
/workspace/src/main/java/org/apache/commons/lang3/Range.java:157:     * @since 3.13.0
/workspace/src/main/java/org/apache/commons/lang3/Range.java:180:     * @since 3.13.0
/workspace/src/main/java/org/apache/commons/lang3/Range.java:334:     * @since 3.10
/workspace/src/main/java/org/apache/commons/lang3/Range.java:401:     * @since 3.0.1
/workspace/src/main/java/org/apache/commons/lang3/Range.java:526:    public boolean isStartedBy(final T element) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:541:    public String toString() {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:560:    public String toString(final String format) {
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 325-345)`

<details>
<summary>21 lines</summary>

```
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
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 495-545)`

<details>
<summary>48 lines</summary>

```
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
```

</details>


### `grep`

**Comparator\<T> getComparator|static \<T> Range\<T> of\\(**

`"Comparator<T> getComparator|static <T> Range<T> of\(" (src/main/java/org/apache/commons/lang3/Range.java)`

```
/workspace/src/main/java/org/apache/commons/lang3/Range.java:182:    public static <T> Range<T> of(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:356:    public Comparator<T> getComparator() {
```


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/Range.java updated with changes.
```


### `bash`

**cd /workspace \&\& mvn -o -q compile 2>\&1 | tail -20; echo exit=\$?**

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
<shellId: 0 completed with exit code 0>
```

</details>


### `bash`

**cd /workspace \&\& grep -E "^ ?!" target/rat.txt | head -20; git status --short**

`$ cd /workspace && grep -E "^ ?!" target/rat.txt | head -20; git status --short`

<details>
<summary>13 lines</summary>

```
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
<shellId: 1 completed with exit code 0>
```

</details>


### Copilot

The RAT failure is from pre-existing files I didn't touch, so I'll re-run the compile with RAT skipped.

### `bash`

**cd /workspace \&\& mvn -o -q compile -Drat.skip=true 2>\&1 | tail -20; echo exit=\${PIPESTATUS\[0\]}**

`$ cd /workspace && mvn -o -q compile -Drat.skip=true 2>&1 | tail -20; echo exit=${PIPESTATUS[0]}`

```
exit=0
<shellId: 2 completed with exit code 0>
```


### Copilot

I added `Range.span(final Range<T> other)` to `src/main/java/org/apache/commons/lang3/Range.java`, between `isStartedBy` and `toString` (about lines 535–557). It follows your sketch.

**Compile:** plain `mvn -o -q compile` fails at the `apache-rat-plugin` license check. It reports 11 files without license headers, none of which I touched: `AGENTS.md`, `.github/agents/*.md` and `.github/skills/*/SKILL.md`. With `-Drat.skip=true`, `mvn -o -q compile` succeeds.

**Behaviour:**
- `Objects.requireNonNull(other, "other")` runs first.
- It returns `this` (same instance) if `containsRange(other)`.
- Otherwise it builds the range from the smaller minimum and larger maximum, using `getComparator()` and `of(min, max, getComparator())`.

**Javadoc:** it has a summary, the notes you listed, `@param other  ...` with two spaces, `@return`, `@throws NullPointerException if {@code other} is {@code null}`, and `@since 3.19.0`.

**Ambiguity:** I also added `@throws RuntimeException if ranges cannot be compared`, mirroring `isOverlappedBy`. You didn't ask for it, so remove it if you'd rather not have it.

I didn't touch any tests.


---

<sub>54s</sub>

### task (Completed)

### `grep`

**testSerializing|testToString\\(|^import|span**

`"testSerializing|testToString\(|^import|span" (src/test/java/org/apache/commons/lang3/RangeTest.java)`

<details>
<summary>13 matches</summary>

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
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:429:    void testSerializing() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:434:    void testToString() {
```

</details>


### `grep`

**span|public .\*(getComparator|isNaturalOrdering|of\\(|between\\()**

`"span|public .*(getComparator|isNaturalOrdering|of\(|between\()" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>6 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/Range.java:79:    public static <T extends Comparable<? super T>> Range<T> between(final T fromInclusive, final T toInclusive) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:103:    public static <T> Range<T> between(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:159:    public static <T extends Comparable<? super T>> Range<T> of(final T fromInclusive, final T toInclusive) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:182:    public static <T> Range<T> of(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:356:    public Comparator<T> getComparator() {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:495:    public boolean isNaturalOrdering() {
```

</details>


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

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 415-445)`

<details>
<summary>25 lines</summary>

```
        assertFalse(rbstr.contains("houses"), "should not contain houses");
        assertFalse(rbstr.contains(""), "should not contain ''");

        assertNullPointerException(() -> Range.of(null, null, lengthComp));
    }

    @Test
    void testRangeOfChars() {
        final Range<Character> chars = Range.between('a', 'z');
        assertTrue(chars.contains('b'));
        assertFalse(chars.contains('B'));
    }

    @Test
    void testSerializing() {
        SerializationUtils.clone(intRange);
    }

    @Test
    void testToString() {
        assertNotNull(byteRange.toString());

        final String str = intRange.toString();
        assertEquals("[10..20]", str);
        assertEquals("[-20..-10]", Range.between(-20, -10).toString());
    }

    @Test
    void testToStringFormat() {
        final String str = intRange.toString("From %1$s to %2$s");
        assertEquals("From 10 to 20", str);
```

</details>


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java updated with changes.
```


### `bash`

**Check whether span exists yet**

`$ cd /workspace && grep -n "span" src/main/java/org/apache/commons/lang3/Range.java; git status --short`

```
542:     * @param other  the range to span with this range, not null
548:    public Range<T> span(final Range<T> other) {
 M src/main/java/org/apache/commons/lang3/Range.java
 M src/test/java/org/apache/commons/lang3/RangeTest.java
<shellId: 3 completed with exit code 0>
```


### `bash`

**Run range tests**

`$ cd /workspace && mvn -o -q test -Dtest='RangeTest,IntegerRangeTest,LongRangeTest,DoubleRangeTest' -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -40; echo EXIT=${PIPESTATUS[0]}; for f in target/surefire-reports/*Range*Test.txt; do tail -n +4 $f | head -2; done`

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
EXIT=1
tail: cannot open 'target/surefire-reports/*Range*Test.txt' for reading: No such file or directory
<shellId: 4 completed with exit code 0>
```

</details>


### `bash`

**Inspect RAT report**

`$ cd /workspace && grep -n "^ *!\?\(UN\|\!\)" target/rat.txt | head -20; git status --short --ignored | head`

<details>
<summary>15 lines</summary>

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
 M src/main/java/org/apache/commons/lang3/Range.java
 M src/test/java/org/apache/commons/lang3/RangeTest.java
!! target/
<shellId: 5 completed with exit code 0>
```

</details>


### `bash`

**Run range tests skipping RAT**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest='RangeTest,IntegerRangeTest,LongRangeTest,DoubleRangeTest' -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -40; echo EXIT=${PIPESTATUS[0]}; for f in target/surefire-reports/*Range*Test.txt; do tail -n +4 $f | head -2; done`

<details>
<summary>6 lines</summary>

```
EXIT=0
Tests run: 27, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.082 s -- in org.apache.commons.lang3.DoubleRangeTest
Tests run: 28, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.025 s -- in org.apache.commons.lang3.IntegerRangeTest
Tests run: 29, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.224 s -- in org.apache.commons.lang3.LongRangeTest
Tests run: 39, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.061 s -- in org.apache.commons.lang3.RangeTest
<shellId: 6 completed with exit code 0>
```

</details>


### Copilot

I added 11 `testSpan*` tests to `RangeTest.java`, and all of them pass against the `span` already in `Range.java`. The command as you gave it failed at the build's license check, so the passing run needed `-Drat.skip=true`.

**Tests added**, between `testSerializing` and `testToString`:
- `testSpanOverlapping`: other overlaps from above and from below, and the operand is left unchanged.
- `testSpanDisjointOtherAbove` and `testSpanDisjointOtherBelow`.
- `testSpanThisContainsOther`: `assertSame` for a strictly inner range, an equal range, `this` itself, and ranges sharing a boundary.
- `testSpanOtherContainsThis`: the result equals the other range, with correct min and max. The shared-boundary cases are also covered.
- `testSpanTouchingBoundaries`: `[10..20]` with `[20..30]`, `[0..10]` and `[21..40]`.
- `testSpanSingleElement`: single with single (equal and different), and a single inside, outside and around a larger range.
- `testSpanNull`: `NullPointerException` with natural ordering and with an explicit comparator.
- `testSpanNaturalOrdering`: results from natural-ordering ranges are `isNaturalOrdering()`.
- `testSpanCustomComparatorLength`: `Comparator.comparingInt(String::length)` with below, above, overlap and contained cases. Each checks `assertSame` on `getComparator()` and the min and max, and the overlap result is not natural ordering. The contained case returns the same instance.
- `testSpanCustomComparatorUsesThisComparator`: `Comparator.reverseOrder()` on integers, covering the same four cases.

All locals are `final`, there are no wildcard imports and no new imports, and it is Java 8 compatible.

**Command run:**
`mvn -o -q test -Dtest=RangeTest -Dsurefire.failIfNoSpecifiedTests=false` fails before any test runs:
```
[ERROR] ... apache-rat-plugin:0.16.1:check (rat-check) ... Too many files with unapproved license: 11
```
The unapproved files are untracked and not mine: `.github/agents/*.md`, `.github/skills/*/SKILL.md` and `AGENTS.md` (listed in `target/rat.txt`). I did not touch them. I reran with `-Drat.skip=true` and the classes `RangeTest,IntegerRangeTest,LongRangeTest,DoubleRangeTest` (exit code 0):

| Class | Tests run | Failures | Errors | Skipped |
|---|---|---|---|---|
| `RangeTest` | 39 | 0 | 0 | 0 |
| `IntegerRangeTest` | 28 | 0 | 0 | 0 |
| `LongRangeTest` | 29 | 0 | 0 | 0 |
| `DoubleRangeTest` | 27 | 0 | 0 | 0 |

The `RangeTest` count of 39 includes the 11 new tests. The counts come from `target/surefire-reports/*.txt`.

Because the license check blocks a plain run, someone needs to either add license headers to those files or exclude them from the RAT check.


---

<sub>1m 57s</sub>

### task (Completed)

### `bash`

**Show diff**

`$ cd /workspace && git --no-pager status --short && git --no-pager diff`

<details>
<summary>203 lines</summary>

```diff
 M src/main/java/org/apache/commons/lang3/Range.java
 M src/test/java/org/apache/commons/lang3/RangeTest.java
diff --git a/src/main/java/org/apache/commons/lang3/Range.java b/src/main/java/org/apache/commons/lang3/Range.java
index ab5c2c5..638787b 100644
--- a/src/main/java/org/apache/commons/lang3/Range.java
+++ b/src/main/java/org/apache/commons/lang3/Range.java
@@ -530,6 +530,31 @@ public boolean isStartedBy(final T element) {
         return comparator.compare(element, minimum) == 0;
     }
 
+    /**
+     * Gets the smallest range that contains both this range and the specified range.
+     *
+     * <p>The ranges need not overlap. The result uses this range's comparator.</p>
+     *
+     * <p>If this range already contains the specified range, then this range is returned.</p>
+     *
+     * <p>This method may fail if the ranges have two different comparators or element types.</p>
+     *
+     * @param other  the range to span with this range, not null
+     * @return the smallest range containing both this range and the specified range
+     * @throws NullPointerException if {@code other} is {@code null}
+     * @throws RuntimeException if ranges cannot be compared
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
index 167dfdf..3e8f060 100644
--- a/src/test/java/org/apache/commons/lang3/RangeTest.java
+++ b/src/test/java/org/apache/commons/lang3/RangeTest.java
@@ -430,6 +430,161 @@ void testSerializing() {
         SerializationUtils.clone(intRange);
     }
 
+    @Test
+    void testSpanCustomComparatorLength() {
+        final Comparator<String> lengthComp = Comparator.comparingInt(String::length);
+        final Range<String> range = Range.of("aaa", "bbbb", lengthComp);
+        // other below
+        final Range<String> below = range.span(Range.of("c", "dd", lengthComp));
+        assertSame(lengthComp, below.getComparator());
+        assertEquals("c", below.getMinimum());
+        assertEquals("bbbb", below.getMaximum());
+        // other above
+        final Range<String> above = range.span(Range.of("eeeee", "ffffff", lengthComp));
+        assertSame(lengthComp, above.getComparator());
+        assertEquals("aaa", above.getMinimum());
+        assertEquals("ffffff", above.getMaximum());
+        // overlapping
+        final Range<String> overlap = range.span(Range.of("zzzz", "yyyyy", lengthComp));
+        assertSame(lengthComp, overlap.getComparator());
+        assertEquals("aaa", overlap.getMinimum());
+        assertEquals("yyyyy", overlap.getMaximum());
+        assertFalse(overlap.isNaturalOrdering());
+        // contained
+        assertSame(range, range.span(Range.of("xxx", "yyy", lengthComp)));
+    }
+
+    @Test
+    void testSpanCustomComparatorUsesThisComparator() {
+        final Comparator<Integer> reverse = Comparator.reverseOrder();
+        // In reverse order, 20 is the minimum and 10 is the maximum.
+        final Range<Integer> range = Range.of(20, 10, reverse);
+        assertEquals(20, range.getMinimum());
+        assertEquals(10, range.getMaximum());
+        // other is "below" in reverse order
+        final Range<Integer> below = range.span(Range.of(30, 25, reverse));
+        assertSame(reverse, below.getComparator());
+        assertEquals(30, below.getMinimum());
+        assertEquals(10, below.getMaximum());
+        // other is "above" in reverse order
+        final Range<Integer> above = range.span(Range.of(8, 5, reverse));
+        assertSame(reverse, above.getComparator());
+        assertEquals(20, above.getMinimum());
+        assertEquals(5, above.getMaximum());
+        // overlapping
+        final Range<Integer> overlap = range.span(Range.of(15, 3, reverse));
+        assertSame(reverse, overlap.getComparator());
+        assertEquals(20, overlap.getMinimum());
+        assertEquals(3, overlap.getMaximum());
+        // this contains other
+        assertSame(range, range.span(Range.of(15, 12, reverse)));
+    }
+
+    @Test
+    void testSpanDisjointOtherAbove() {
+        final Range<Integer> result = intRange.span(Range.of(30, 40));
+        assertEquals(Range.of(10, 40), result);
+        assertEquals(10, result.getMinimum());
+        assertEquals(40, result.getMaximum());
+    }
+
+    @Test
+    void testSpanDisjointOtherBelow() {
+        final Range<Integer> result = intRange.span(Range.of(-5, 0));
+        assertEquals(Range.of(-5, 20), result);
+        assertEquals(-5, result.getMinimum());
+        assertEquals(20, result.getMaximum());
+    }
+
+    @Test
+    void testSpanNaturalOrdering() {
+        assertTrue(intRange.span(Range.of(15, 30)).isNaturalOrdering());
+        assertTrue(intRange.span(Range.of(30, 40)).isNaturalOrdering());
+        assertTrue(intRange.span(Range.of(1, 2)).isNaturalOrdering());
+        assertTrue(intRange.span(Range.of(0, 100)).isNaturalOrdering());
+        assertTrue(intRange.span(Range.of(12, 14)).isNaturalOrdering());
+    }
+
+    @Test
+    void testSpanNull() {
+        assertNullPointerException(() -> intRange.span(null));
+        assertNullPointerException(() -> Range.of("a", "b", Comparator.<String>naturalOrder()).span(null));
+    }
+
+    @Test
+    void testSpanOtherContainsThis() {
+        final Range<Integer> other = Range.of(0, 100);
+        final Range<Integer> result = intRange.span(other);
+        assertEquals(other, result);
+        assertEquals(0, result.getMinimum());
+        assertEquals(100, result.getMaximum());
+        // shares a boundary
+        assertEquals(Range.of(10, 30), intRange.span(Range.of(10, 30)));
+        assertEquals(Range.of(5, 20), intRange.span(Range.of(5, 20)));
+    }
+
+    @Test
+    void testSpanOverlapping() {
+        final Range<Integer> overlapAbove = intRange.span(Range.of(15, 30));
+        assertEquals(Range.of(10, 30), overlapAbove);
+        assertEquals(10, overlapAbove.getMinimum());
+        assertEquals(30, overlapAbove.getMaximum());
+        final Range<Integer> overlapBelow = intRange.span(Range.of(0, 15));
+        assertEquals(Range.of(0, 20), overlapBelow);
+        assertEquals(0, overlapBelow.getMinimum());
+        assertEquals(20, overlapBelow.getMaximum());
+        // operands are unchanged
+        assertEquals(Range.of(10, 20), intRange);
+    }
+
+    @Test
+    void testSpanSingleElement() {
+        final Range<Integer> single = Range.of(5, 5);
+        // single with single, equal
+        assertSame(single, single.span(Range.of(5, 5)));
+        // single with single, different
+        assertEquals(Range.of(5, 9), single.span(Range.of(9, 9)));
+        assertEquals(Range.of(1, 5), single.span(Range.of(1, 1)));
+        // single inside a larger range
+        assertSame(intRange, intRange.span(Range.of(15, 15)));
+        assertSame(intRange, intRange.span(Range.of(10, 10)));
+        assertSame(intRange, intRange.span(Range.of(20, 20)));
+        // larger range around a single
+        assertEquals(Range.of(5, 20), Range.of(5, 5).span(intRange).span(Range.of(5, 5)));
+        assertEquals(Range.of(10, 20), Range.of(15, 15).span(intRange));
+        // single outside a larger range
+        assertEquals(Range.of(10, 25), intRange.span(Range.of(25, 25)));
+        assertEquals(Range.of(3, 20), intRange.span(Range.of(3, 3)));
+    }
+
+    @Test
+    void testSpanThisContainsOther() {
+        final Range<Integer> inner = Range.of(12, 18);
+        assertSame(intRange, intRange.span(inner));
+        // equal range returns the same instance
+        assertSame(intRange, intRange.span(Range.of(10, 20)));
+        assertSame(intRange, intRange.span(intRange));
+        // shared boundaries
+        assertSame(intRange, intRange.span(Range.of(10, 15)));
+        assertSame(intRange, intRange.span(Range.of(15, 20)));
+    }
+
+    @Test
+    void testSpanTouchingBoundaries() {
+        // other starts where this ends
+        final Range<Integer> upper = intRange.span(Range.of(20, 30));
+        assertEquals(Range.of(10, 30), upper);
+        assertEquals(10, upper.getMinimum());
+        assertEquals(30, upper.getMaximum());
+        // other ends where this starts
+        final Range<Integer> lower = intRange.span(Range.of(0, 10));
+        assertEquals(Range.of(0, 20), lower);
+        assertEquals(0, lower.getMinimum());
+        assertEquals(20, lower.getMaximum());
+        // adjacent but not overlapping (no gap element for integers, still a span)
+        assertEquals(Range.of(10, 40), intRange.span(Range.of(21, 40)));
+    }
+
     @Test
     void testToString() {
         assertNotNull(byteRange.toString());
<shellId: 7 completed with exit code 0>
```

</details>


### `bash`

**Check imports and run tests**

`$ cd /workspace && grep -n "^import" src/main/java/org/apache/commons/lang3/Range.java; grep -n "^import" src/test/java/org/apache/commons/lang3/RangeTest.java; (mvn -o -q test -Dtest=RangeTest -Drat.skip -Dcheckstyle.skip -Dspotbugs.skip -Dpmd.skip -Djapicmp.skip 2>&1 | tail -30)`

<details>
<summary>15 lines</summary>

```
19:import java.io.Serializable;
20:import java.util.Comparator;
21:import java.util.Objects;
20:import static org.apache.commons.lang3.LangAssertions.assertIllegalArgumentException;
21:import static org.apache.commons.lang3.LangAssertions.assertNullPointerException;
22:import static org.junit.jupiter.api.Assertions.assertEquals;
23:import static org.junit.jupiter.api.Assertions.assertFalse;
24:import static org.junit.jupiter.api.Assertions.assertNotEquals;
25:import static org.junit.jupiter.api.Assertions.assertNotNull;
26:import static org.junit.jupiter.api.Assertions.assertSame;
27:import static org.junit.jupiter.api.Assertions.assertTrue;
29:import java.util.Comparator;
31:import org.junit.jupiter.api.BeforeEach;
32:import org.junit.jupiter.api.Test;
<shellId: 8 completed with exit code 0>
```

</details>


### `bash`

**Verify version and test results**

`$ cd /workspace && grep -m3 -n "<version>" pom.xml; grep -n "intRange =" src/test/java/org/apache/commons/lang3/RangeTest.java; ls target/surefire-reports | grep RangeTest; grep -h "Tests run" target/surefire-reports/*RangeTest.txt`

<details>
<summary>17 lines</summary>

```
25:    <version>85</version>
29:  <version>3.18.0</version>
74:      <version>5.6.0</version>
67:        intRange = Range.of(10, 20);
org.apache.commons.lang3.DoubleRangeTest.txt
org.apache.commons.lang3.IntegerRangeTest.txt
org.apache.commons.lang3.LongRangeTest.txt
org.apache.commons.lang3.RangeTest.txt
TEST-org.apache.commons.lang3.DoubleRangeTest.xml
TEST-org.apache.commons.lang3.IntegerRangeTest.xml
TEST-org.apache.commons.lang3.LongRangeTest.xml
TEST-org.apache.commons.lang3.RangeTest.xml
Tests run: 27, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.082 s -- in org.apache.commons.lang3.DoubleRangeTest
Tests run: 28, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.025 s -- in org.apache.commons.lang3.IntegerRangeTest
Tests run: 29, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.224 s -- in org.apache.commons.lang3.LongRangeTest
Tests run: 39, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.180 s -- in org.apache.commons.lang3.RangeTest
<shellId: 9 completed with exit code 0>
```

</details>


### Copilot

I found no correctness, Javadoc or convention problems that need fixing before merge. `RangeTest` passes (39 tests, 0 failures) when run offline with the rat, checkstyle, spotbugs, pmd and japicmp checks skipped. I only read the code and ran that one test class.

**Correctness (`Range.java:533-556`)**
- `Objects.requireNonNull(other, "other")` runs first. This matters because `containsRange(null)` returns `false`, so without it a null argument would fail later with a less clear NPE.
- `containsRange(other)` returns `this`, which gives the same-instance behaviour for contained and equal ranges.
- Otherwise it takes the smaller minimum and larger maximum using `getComparator()`, so the result uses this range's comparator. `Range.of(min, max, comparator)` passes that comparator through.
- Non-natural comparators work. The reverse-order test (`Range.of(20, 10, reverse)`) shows the minimum and maximum are chosen by comparator order, not numeric order.
- The comparison style `< 0` / `> 0` is consistent with the rest of the class. `Objects` was already imported.

**Javadoc**
- It covers the "need not overlap" case, the use of this range's comparator, the `this`-return case, `@param`, `@return`, `@throws NullPointerException`, and `@since 3.19.0`.
- The `@throws RuntimeException` line matches the wording style of the neighbouring methods.
- The `<p>` tags are consistent with the file.
- The method sits between `isStartedBy` and `toString`, which keeps the alphabetical order.

**Conventions**
- Parameters and locals are `final`.
- It is Java 8 compatible.
- There are no wildcard imports and no new imports in either file; `assertSame`, `assertFalse` and `Comparator` were already imported in the test.
- The diff touches only `Range.java` and `RangeTest.java`.

**Test quality (nits only)**
- **Coverage:** the tests cover disjoint ranges above and below, overlapping, touching boundaries, containment both ways, single-element ranges, a custom comparator (string length), a reverse comparator, the null argument, and `assertSame` for the return-`this` cases.
- **Low severity, `RangeTest.java` `testSpanSingleElement`:** the line `Range.of(5, 5).span(intRange).span(Range.of(5, 5))` is convoluted. It checks nothing a simpler assertion wouldn't. Consider replacing it with `assertEquals(Range.of(5, 20), Range.of(5, 5).span(intRange))`.
- **Low severity, `testSpanNaturalOrdering`:** it largely repeats cases from other tests. It adds little, but it does no harm.
- **Cosmetic, `testSpanTouchingBoundaries`:** the final comment ("no gap element for integers, still a span") is slightly confusing, but the assertion is correct.
- **Cosmetic, `testSpanNull`:** the second assertion, on a String range with `Comparator.<String>naturalOrder()`, is redundant but harmless.
- **Optional gap:** there is no test for a mismatched-comparator or incomparable input. The Javadoc only says this "may fail", so omitting it is acceptable.


---

<sub>2m 25s</sub>

### Copilot

I added `Range#span` and 11 tests for it. `RangeTest`, `IntegerRangeTest`, `LongRangeTest` and `DoubleRangeTest` pass, but only with `-Drat.skip=true`. A plain `mvn -o -q compile` or `test` fails at the apache-rat license check. It flags 11 untracked, pre-existing files (`AGENTS.md`, `.github/agents/*.md`, `.github/skills/*/SKILL.md`), none of which I touched.

**`Range.java`**
- The new `public Range<T> span(final Range<T> other)` sits between `isStartedBy` and `toString`.
- It throws `NullPointerException` for a null argument, and returns `this` (same instance) if `this` already contains `other`.
- Otherwise it takes the smaller minimum and larger maximum under this range's comparator, and builds the result with `of(min, max, getComparator())`.
- The Javadoc has `@since 3.19.0`. It also says the call may fail if the ranges have different comparators or element types, and has a `@throws RuntimeException` line mirroring `isOverlappedBy`.

**`RangeTest.java`**
- The 11 `testSpan*` tests cover overlapping, disjoint above and below, touching boundaries, either range containing the other, single-element ranges, null, natural ordering and custom comparators.
- The custom-comparator cases use string length and reverse order, and check that the result keeps this range's comparator.

A reviewer found no correctness, Javadoc or convention problems. Its only findings were minor test nits (one convoluted assertion in `testSpanSingleElement` and some redundant cases), which I left as they are.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
