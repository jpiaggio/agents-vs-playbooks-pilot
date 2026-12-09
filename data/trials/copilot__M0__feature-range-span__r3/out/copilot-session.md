# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `6dc729a4-eb5f-4f02-a8bc-e1554380bf56`  
> - **Started:** 12/9/2026, 9:40:39 PM  
> - **Duration:** 3m 9s  
> - **Exported:** 12/9/2026, 9:43:49 PM  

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

### Copilot

I'll start by having the explorer investigate.

---

<sub>4s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java`

```
File too large to read at once (20.2 KB). Consider using the grep tool to search within the file, or view with view_range to read specific sections.
```


### `grep`

**@Test|^import|void test|class**

`"@Test|^import|void test|class " (src/test/java/org/apache/commons/lang3/RangeTest.java)`

<details>
<summary>73 matches</summary>

```
[grep content: 71 matches across 1 file(s) under /workspace/src/test/java/org/apache/commons/lang3; delimited groups]

RangeTest.java (71 match(es)):
  20: import static org.apache.commons.lang3.LangAssertions.assertIllegalArgumentException;
  21: import static org.apache.commons.lang3.LangAssertions.assertNullPointerException;
  22: import static org.junit.jupiter.api.Assertions.assertEquals;
  23: import static org.junit.jupiter.api.Assertions.assertFalse;
  24: import static org.junit.jupiter.api.Assertions.assertNotEquals;
  25: import static org.junit.jupiter.api.Assertions.assertNotNull;
  26: import static org.junit.jupiter.api.Assertions.assertSame;
  27: import static org.junit.jupiter.api.Assertions.assertTrue;
  29: import java.util.Comparator;
  31: import org.junit.jupiter.api.BeforeEach;
  32: import org.junit.jupiter.api.Test;
  38: class RangeTest extends AbstractLangTest {
  40:     abstract static class AbstractComparable implements Comparable<AbstractComparable> {
  46:     static final class DerivedComparableA extends AbstractComparable {
  49:     static final class DerivedComparableB extends AbstractComparable {
  73:     @Test
  74:     void testBetweenWithCompare() {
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


### `glob`

**src/changes/\***

`"src/changes/*"`

```
./src/changes/changes.xml
./src/changes/release-notes.vm
```


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 17-640)`

<details>
<summary>510 lines</summary>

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
        return String.format(format, minimum, maximum, comparator);
    }

}
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 34-260)`

<details>
<summary>191 lines</summary>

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
```

</details>


### `grep`

**\<release version|Range**

`"<release version|Range" (src/changes/changes.xml)`

<details>
<summary>22 matches</summary>

```
[grep content: 20 matches across 1 file(s) under /workspace/src/changes; delimited groups]

changes.xml (20 match(es)):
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
  566:   <release version="3.12.0" date="2021-02-26" description="New features and bug fixes (Java 8 or above).">
  613:     <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add Range.INTEGER.</action>
  644:   <release version="3.11" date="2020-07-12" description="New features and bug fixes (Java 8 or above).">
  694:   <release version="3.10" date="2020-03-22" description="New features and bug fixes. Requires Java 8 or above, supports Java 9, 10, 11.">
  705:     <action issue="LANG-1479" type="add" dev="ggregory">Add Range.fit(T) to fit a value into a range.</action>
  761:   <release version="3.9" date="2019-04-09" description="New features and bug fixes. Requires Java 8 or above, supports Java 9, 10, 11.">
  778:   <release version="3.8.1" date="2018-09-19" description="This release is a bugfix for Restoring Bundle-SymbolicName in the MANIFEST.mf file.">
  782:   <release version="3.8" date="2018-08-15" description="New features and bug fixes. Requires Java 7, supports Java 8, 9, 10.">
  811:   <release version="3.7" date="2017-11-04" description="New features and bug fixes. Requires Java 7, supports Java 8, 9, 10.">
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 258-450)`

<details>
<summary>154 lines</summary>

```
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
        assertFalse(intRange.isAfterRange(null));

        assertTrue(intRange.isAfterRange(Range.between(5, 9)));

        assertFalse(intRange.isAfterRange(Range.between(5, 10)));
        assertFalse(intRange.isAfterRange(Range.between(5, 20)));
        assertFalse(intRange.isAfterRange(Range.between(5, 25)));
        assertFalse(intRange.isAfterRange(Range.between(15, 25)));

        assertFalse(intRange.isAfterRange(Range.between(21, 25)));

        assertFalse(intRange.isAfterRange(Range.between(10, 20)));
    }

    @Test
    void testIsBefore() {
        assertFalse(intRange.isBefore(null));

        assertFalse(intRange.isBefore(5));
        assertFalse(intRange.isBefore(10));
        assertFalse(intRange.isBefore(15));
        assertFalse(intRange.isBefore(20));
        assertTrue(intRange.isBefore(25));
    }

    @Test
    void testIsBeforeRange() {
        assertFalse(intRange.isBeforeRange(null));

        assertFalse(intRange.isBeforeRange(Range.between(5, 9)));

        assertFalse(intRange.isBeforeRange(Range.between(5, 10)));
        assertFalse(intRange.isBeforeRange(Range.between(5, 20)));
        assertFalse(intRange.isBeforeRange(Range.between(5, 25)));
        assertFalse(intRange.isBeforeRange(Range.between(15, 25)));

        assertTrue(intRange.isBeforeRange(Range.between(21, 25)));

        assertFalse(intRange.isBeforeRange(Range.between(10, 20)));
    }

    @Test
    void testIsEndedBy() {
        assertFalse(intRange.isEndedBy(null));

        assertFalse(intRange.isEndedBy(5));
        assertFalse(intRange.isEndedBy(10));
        assertFalse(intRange.isEndedBy(15));
        assertTrue(intRange.isEndedBy(20));
        assertFalse(intRange.isEndedBy(25));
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


### `view`

**view the file at /workspace/src/changes/changes.xml.**

`/workspace/src/changes/changes.xml (lines 44-125)`

<details>
<summary>82 lines</summary>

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
    <action issue="LANG-1759" type="fix" dev="ggregory" due-to="IBue, Gary Gregory, Piotr P. Karwasz">[StringUtils::indexOfAnyBut] redesign due to inconsistent/faulty behavior regarding UTF-16 surrogates #1327.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Undeprecate ObjectUtils.toString(Object).</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix Spotbugs [ERROR] Medium: The field org.apache.commons.lang3.builder.DiffBuilder$SDiff.leftSupplier is transient but isn't set by deserialization [org.apache.commons.lang3.builder.DiffBuilder$SDiff] In DiffBuilder.java SE_TRANSIENT_FIELD_NOT_RESTORED.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix Spotbugs [ERROR] Medium: The field org.apache.commons.lang3.builder.DiffBuilder$SDiff.rightSupplier is transient but isn't set by deserialization [org.apache.commons.lang3.builder.DiffBuilder$SDiff] In DiffBuilder.java SE_TRANSIENT_FIELD_NOT_RESTORED.</action>
    <action issue="LANG-1762" type="fix" dev="ggregory" due-to="Alonso Gonzalez, Gary Gregory">StopWatch methods should not delegate to deprecated methods.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Don't call TypeUtils.toString(Type) on every array item in TypeUtils.parameterize[WithOwner](Type, Class, Map, Type>) unless required.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Remove -nouses directive from maven-bundle-plugin. OSGi package imports now state 'uses' definitions for package imports, this doesn't affect JPMS (from org.apache.commons:commons-parent:80).</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Instead of throwing a NullPointerException, ArrayUtils.toStringArray(Object[]) should return "null" for null elements like ArrayUtils.toStringArray(Object[], String) returns its valueForNullElements.</action>
    <action issue="LANG-1764" type="fix" dev="ggregory" due-to="Gary Gregory">Deprecate NumericEntityUnescaper.OPTION in favor of Apache Commons Text.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Several hash collisions in Fraction class.</action>
    <action issue="LANG-1768" type="fix" dev="ggregory" due-to="Wang Hailong, Gary Gregory">MutableLong and friends should provide better parsing exceptions Javadocs.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Reimplement StringUtils.toCodePoints(CharSequence) to use java.lang.CharSequence.codePoints().</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Reimplement StringUtils.capitalize(String) to use java.lang.CharSequence.codePoints().</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Reimplement StringUtils.uncapitalize(String) to use java.lang.CharSequence.codePoints().</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">org.apache.commons.lang3.ClassUtils.getCanonicalName(String) now throws an IllegalArgumentException for array dimensions greater than 255.</action>
    <action                   type="fix" dev="ggregory" due-to="Sridhar Balijepalli, Piotr P. Karwasz">Fix Javadoc typo and improve clarity in defaultIfBlank method #1376.</action>
    <action issue="LANG-1773" type="fix" dev="ggregory" due-to="Éamonn McManus, Gary Gregory">Apache Commons Lang no longer builds on Android #1381.</action>
    <action issue="LANG-1772" type="fix" dev="ggregory" due-to="James Winters, Piotr P. Karwasz, Gary Gregory">Restrict size of cache to prevent overflow errors #1379.</action>
    <action issue="LANG-1772" type="fix" dev="ggregory" due-to="Gary Gregory">Reimplement org.apache.commons.lang3.ClassUtils.hierarchy(Class, Interfaces) using an AtomicReference.</action>
    <action                   type="fix" dev="ggregory" due-to="Ken Dombeck">Fix Javadoc code examples in DiffBuilder and ReflectionDiffBuilder #1400.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix generics in org.apache.commons.lang3.stream.Streams.toArray(Class) signature.</action>
    <action issue="LANG-1727" type="fix" dev="ggregory" due-to="Elliotte Rusty Harold, Gary Gregory">EventListenerSupport doesn't document ordering of events.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix edge-case NullPointerException in org.apache.commons.lang3.SystemUtils.IS_OS_ANDROID.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix edge-case NullPointerException in org.apache.commons.lang3.SystemUtils.isJavaVersionAtLeast(JavaVersion).</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix edge-case NullPointerException in org.apache.commons.lang3.SystemUtils.isJavaVersionAtMost(JavaVersion).</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Return the default enum if a SecurityException is caught in getEnumSystemProperty().</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix edge-case NullPointerException in org.apache.commons.lang3.EnumUtils.getEnum(Class, String, E).</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">org.apache.commons.lang3.EnumUtils.getFirstEnumIgnoreCase(Class, String, Function, E) now returns the given default enum on null enumClass input.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">org.apache.commons.lang3.EnumUtils.getEnumIgnoreCase(Class, String, E) now returns the given default enum on null enumClass input.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">org.apache.commons.lang3.EnumUtils.getEnumIgnoreCase(Class, String) now returns the given default enum on null enumClass input.</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix NullPointerException in org.apache.commons.lang3.compare.ComparableUtils.ComparableCheckBuilder.equalTo(A).</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix NullPointerException in org.apache.commons.lang3.compare.ComparableUtils.ComparableCheckBuilder.greaterThan(A).</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix NullPointerException in org.apache.commons.lang3.compare.ComparableUtils.ComparableCheckBuilder.greaterThanOrEqualTo(A).</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix NullPointerException in org.apache.commons.lang3.compare.ComparableUtils.ComparableCheckBuilder.lessThan(A).</action>
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix NullPointerException in org.apache.commons.lang3.compare.ComparableUtils.ComparableCheckBuilder.lessThanOrEqualTo(A).</action>
    <action issue="LANG-1776" type="fix" dev="pkarwasz">Use GitHub URL in POM for improved automation support.</action>
    <!-- ADD -->
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add Strings and refactor StringUtils.</action>
    <action issue="LANG-1747" type="add" dev="ggregory" due-to="Oliver B. Fischer, Gary Gregory">Add StopWatch.run([Failable]Runnable) and get([Failable]Supplier).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add JavaVersion.JAVA_23.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add JavaVersion.JAVA_24.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemUtils.IS_JAVA_23.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemUtils.IS_JAVA_24.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add IntegerRange.toIntStream().</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add LongRange.toLongStream().</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add IntStrams.of(int...).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add ArrayUtils.containsAny(int[], int...).</action>
    <action                   type="add" dev="ggregory" due-to="asgh, Gary Gregory">Add CalendarUtils.toLocalDate() #725.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemUtils.IS_OS_MAC_OSX_SEQUOIA.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add BasicThreadFactory.builder() and deprecate BasicThreadFactory.Builder().</action>
```

</details>


### `grep`

**\<version>3\\.|\<commons.release.version|\<commons.module.name**

`"<version>3\.|<commons.release.version|<commons.module.name" (pom.xml)`

```
/workspace/pom.xml:29:  <version>3.18.0</version>
/workspace/pom.xml:99:      <version>3.0.2</version>
/workspace/pom.xml:134:    <commons.module.name>org.apache.commons.lang3</commons.module.name>
/workspace/pom.xml:136:    <commons.release.version>3.18.0</commons.release.version>
```


### `grep`

**@since 3\\.(19|20)**

`"@since 3\.(19|20)" (src/main/java)`

```
No matches found.
```


### `grep`

**@since 3\\.1\[89\]**

`"@since 3\.1[89]" (src/main/java)`

<details>
<summary>66 matches</summary>

```
[grep content: 54 matches across 23 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

Strings.java:30:  * @since 3.18.0

EnumUtils.java (2 match(es)):
  343:      * @since 3.18.0
  463:      * @since 3.18.0

time/CalendarUtils.java:201:      * @since 3.18.0

ArrayUtils.java (2 match(es)):
  1753:      * @since 3.18.0
  7909:      * @since 3.18.0

time/StopWatch.java (4 match(es)):
  294:      * @since 3.18.0
  468:      * @since 3.18.0
  583:      * @since 3.18.0
  600:      * @since 3.18.0

util/IterableStringTokenizer.java:33:  * @since 3.18.0

stream/IntStreams.java:36:      * @since 3.18.0

LongRange.java:91:      * @since 3.18.0

function/FailableToBooleanFunction.java:25:  * @since 3.18

ArrayFill.java (2 match(es)):
  39:      * @since 3.18.0
  168:      * @since 3.18.0

mutable/Mutable.java:42:      * @since 3.18.0

SystemUtils.java (7 match(es)):
  1108:      * @since 3.18.0
  1124:      * @since 3.18.0
  1591:      * @since 3.18.0
  2088:      * @since 3.18.0
  2112:      * @since 3.18.0
  2188:      * @since 3.18.0
  2218:      * @since 3.18.0

function/FailableIntToFloatFunction.java:26:  * @since 3.18.0

function/Predicates.java:25:  * @since 3.18.0

JavaVersion.java (2 match(es)):
  184:      * @since 3.18.0
  191:      * @since 3.18.0

ObjectUtils.java:732:      * @since 3.18.0

Validate.java:594:      * @since 3.18.0

CharUtils.java (2 match(es)):
  248:      * @since 3.18.0
  259:      * @since 3.18.0

IntegerRange.java:91:      * @since 3.18.0

SystemProperties.java (5 match(es)):
  515:      * @since 3.18.0
  526:      * @since 3.18.0
  537:      * @since 3.18.0
  546:      * @since 3.18.0
  4090:      * @since 3.18.0

concurrent/BasicThreadFactory.java (2 match(es)):
  148:          * @since 3.18.0
  241:      * @since 3.18.0

RegExUtils.java (6 match(es)):
  49:      * @since 3.18.0
  101:      * @since 3.18.0
  222:      * @since 3.18.0
  337:      * @since 3.18.0
  550:      * @since 3.18.0
  689:      * @since 3.18.0

concurrent/locks/LockingVisitors.java (8 match(es)):
  153:          * @since 3.18.0
  481:          * @since 3.18.0
  510:          * @since 3.18.0
  545:      * @since 3.18.0
  553:          * @since 3.18.0
  583:          * @since 3.18.0
  628:          * @since 3.18.0
  658:          * @since 3.18.0
```

</details>


### `grep`

**\<!-- UPDATE -->|\</release>**

`"<!-- UPDATE -->|</release>" (src/changes/changes.xml)`

```
/workspace/src/changes/changes.xml:156:    <!-- UPDATE -->
/workspace/src/changes/changes.xml:161:  </release>
/workspace/src/changes/changes.xml:180:    <!-- UPDATE -->
```


### Copilot

## Summary

`Range.java` has no `@since` newer than 3.13.0, and the project is at 3.18.0. `changes.xml` has no Range-related entries yet.

### `Range.java` (`src/main/java/org/apache/commons/lang3/Range.java`, 4-space indent, `final` params)

**Class** (lines 24–36): `public class Range<T> implements Serializable`, `@since 3.0`. The Javadoc reads "An immutable range of objects from a minimum to maximum point inclusive". It adds "#ThreadSafe# if the objects and comparator are thread-safe".

**Fields:** `comparator`, `maximum`, `minimum`, plus transient cached `hashCode` and `toString`. A private enum `ComparableComparator.INSTANCE` is the natural-ordering comparator.

**Constructor** (~lines 181–196): package-private `Range(T element1, T element2, Comparator<T> comp)`.
- It calls `Objects.requireNonNull(element1, "element1")` and the same for `element2`, so null elements throw NPE.
- A null comparator becomes `ComparableComparator.INSTANCE`.
- It swaps the arguments if `compare(e1, e2) >= 1`, so min and max are always ordered.

**Factories**
- `of(T, T)` (~line 134) is `@since 3.13.0`. It delegates to `of(from, to, null)`.
- `of(T, T, Comparator<T>)` (~line 156) is `@since 3.13.0`. It calls `new Range<>(...)`.
- `between(T, T)` and `between(T, T, Comparator<T>)` are `@Deprecated` with `@deprecated Use {@link #of(...)}`. They have no `@since`.
- `is(T)` and `is(T, Comparator<T>)` (~lines 90–118) are not deprecated and have no `@since`.
- Javadoc contract for `of`:
  - "Creates a range with the specified minimum and maximum values (both inclusive)."
  - "The arguments may be passed in the order (min,max) or (max,min)."
  - `@throws NullPointerException if either element is null`
  - `@throws ClassCastException if the elements are not Comparable`

**`contains(T element)`** (~lines 198–206)
- Returns false for null.
- Otherwise it returns `compare(element, minimum) > -1 && compare(element, maximum) < 1`.
- Javadoc: "Checks whether the specified element occurs within this range." `@param element the element to check for, null returns false`.

**`containsRange(Range<T>)`** (~lines 208–222)
- Returns false for null.
- Otherwise it returns `contains(other.minimum) && contains(other.maximum)`.
- Javadoc: "Checks whether this range contains all the elements of the specified range." It adds "This method may fail if the ranges have two different comparators or element types." `@throws RuntimeException if ranges cannot be compared`. It has no `@since`.
- There is no `contains(Range)` overload. The range version is named `containsRange`.

**`elementCompareTo(T)`** (~lines 224–245)
- Throws NPE on null via `Objects.requireNonNull(element, "element")`, with the comment "Comparable API says throw NPE on null".
- Returns -1 if `isAfter(element)`, meaning the range is after the element, so the element is before the range.
- Returns 1 if `isBefore(element)`.
- Returns 0 otherwise.
- Javadoc: "Checks where the specified element occurs relative to this range... -1 if the element is before the range, 0 if contained, 1 if after."

**`getComparator()`** (~line 295)
- Returns the `comparator` field.
- Javadoc: "Natural ordering uses an internal comparator implementation, thus this method never returns null. See `isNaturalOrdering()`."
- `isNaturalOrdering()` is `comparator == ComparableComparator.INSTANCE`.

**`intersectionWith(Range<T> other)`** (~lines 340–355)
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
    if (this.equals(other)) { return this; }
    final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
    final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
    return of(min, max, getComparator());
}
```
- **Nulls:** a null `other` makes `isOverlappedBy` return false, so it throws `IllegalArgumentException`, not NPE. The null case is only implicit in the Javadoc, and `testIntersectionWithNull` asserts this.
- **Comparators:** only `this.getComparator()` is used, and the result is built with it. `other`'s comparator is ignored.
- **Equality shortcut:** `equals` ignores comparators, so an equal range returns `this` (same instance).
- The Javadoc style here is older, with no `<p>` paragraphs and no blank line before the tags.

**`isOverlappedBy(Range<T>)`** (~lines 435–446)
- Returns false for null.
- Otherwise it returns `other.contains(minimum) || other.contains(maximum) || contains(other.minimum)`.
- Javadoc: "Two ranges overlap if there is at least one element in common." It adds the comparator and element type warning, `@throws RuntimeException if ranges cannot be compared`, and no `@since`.

**Other methods:**
- `isAfter`, `isBefore`, `isAfterRange`, `isBeforeRange`, `isStartedBy`, `isEndedBy` are all null-safe and return false for null.
- `fit(T)` is `@since 3.10`.
- `equals` compares min and max only. `hashCode` is cached. `toString()` gives `[min..max]`, and `toString(String format)` uses `String.format(format, minimum, maximum, comparator)`.

**Javadoc and `@since` style**
- Javadoc paragraphs use `<p>...</p>`.
- Parameters are written as `@param name  desc`, with two spaces after the name.
- Tags go in the order `@param`, `@return`, `@throws`, `@since`.
- `@since` uses the full form, e.g. `3.13.0`. Older entries use short forms such as `3.10` and `3.0.1`.
- Elsewhere in the project, the latest `@since` is `3.18.0`, e.g. in `IntegerRange.java:91`, `LongRange.java:91`, `Strings.java`, `ArrayUtils` and `StopWatch`.
- A few files use `@since 3.18`, e.g. `FailableToBooleanFunction`. No `3.19` or `3.20` appears anywhere in `src/main`.
- `pom.xml` sets `<version>3.18.0</version>` (line 29) and `commons.release.version` 3.18.0 (line 136). The version has no `-SNAPSHOT` suffix, so the next `@since` is ambiguous. The project's convention would suggest 3.18.0 or the next release.

### `RangeTest.java` (`src/test/java/org/apache/commons/lang3/RangeTest.java`)

- **Framework:** JUnit 5 (Jupiter). It uses `org.junit.jupiter.api.Test` and `BeforeEach`, and the class is package-private: `class RangeTest extends AbstractLangTest`.
- **Assertions:**
  - It statically imports `assertEquals`, `assertFalse`, `assertNotEquals`, `assertNotNull`, `assertSame` and `assertTrue` from `org.junit.jupiter.api.Assertions`.
  - It also imports `LangAssertions.assertIllegalArgumentException` and `assertNullPointerException`, which take lambdas.
- **Naming:** methods are `void testXxx()`, package-private, with `@Test`, in alphabetical order by method name.
- **Fixtures:** `@SuppressWarnings("boxing")` is on the class. `@BeforeEach public void setUp()` builds `byteRange` (0..5), `byteRange2`, `byteRange3` (0..10), `intRange` (10..20), `longRange`, `floatRange` and `doubleRange`, all via `Range.of`.
- **Messages:** the factory tests pass a message string, e.g. `assertTrue(rb.contains(10), "should contain 10")`. Most other tests use no message.
- **Section comments:** `// null handling`, `// easy inside range`, `// touches lower boundary`, and so on.

**Existing coverage**

| Method | Test | Lines |
|---|---|---|
| `contains` | `testContains` | 134 |
| `containsRange` | `testContainsRange` | 145 |
| `elementCompareTo` | `testElementCompareTo` | 177 |
| `intersectionWith` | `testIntersectionWith`, `testIntersectionWithNonOverlapping`, `testIntersectionWithNull` | 242–261 |
| `isOverlappedBy` | `testIsOverlappedBy` | 328 |
| `of` / `between` / `is` | `testBetweenWithCompare`, `testOfWithCompare`, `testIsWithCompare`, `testComparableConstructors`, `testConstructorSignatureWithAbstractComparableClasses` | 73–134 |

- `testIntersectionWith` covers self-intersection (`assertSame` for int, byte, long, float and double ranges) and `Range.between(5, 15)` against `intRange`, expecting `Range.between(10, 15)`.
- `testIntersectionWithNonOverlapping` uses `Range.between(0, 9)` and expects `IllegalArgumentException`.
- `testIntersectionWithNull` expects `IllegalArgumentException`.
- **Gaps:**
  - `getComparator()` and `isNaturalOrdering()` have no dedicated test. `isNaturalOrdering` is only touched in `testComparableConstructors`.
  - `intersectionWith` has no test with a custom comparator.
  - `intersectionWith` has no test with partial overlap in the other direction, e.g. `Range.between(15, 25)`.
  - `testIsOverlappedBy` has a misindented closing brace at its end (line ~361).

### `src/changes/changes.xml`

- The top release is `<release version="3.18.0" date="2025-07-06" ...>` (line 47).
- It contains `<!-- FIX -->` and `<!-- ADD -->` groups, followed by `<!-- UPDATE -->` (line 156) and `</release>` (line 161).
- There are no Range-method entries in 3.18.0. The only Range-related lines are `Add IntegerRange.toIntStream().` and `Add LongRange.toLongStream().` (lines 119–120). Older Range entries include 3.10's `Add Range.fit(T)` (line 705, with `issue="LANG-1479"`) and 3.13.0's `Make Range constructors more generic #810` (line 380).
- Any new Range feature would need an `<action type="add" dev="ggregory" due-to="...">` line in the `<!-- ADD -->` block.
- Entry format, with alignment padding after `\<action`:
  `\<action                   type="add" dev="ggregory" due-to="Gary Gregory">Add X.y().\</action>`
- With a JIRA issue: `<action issue="LANG-xxxx" type="add" dev="ggregory" due-to="...">`.
- There is no separate section for a version after 3.18.0. If the maintainers treat 3.18.0 as already released, a new section would be needed.


---

<sub>45s</sub>

### task (Completed)

### `grep`

**public .\*\\(|^import|@since**

`"public .*\(|^import|@since" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>37 matches</summary>

```
[grep content: 35 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

Range.java (35 match(es)):
  19: import java.io.Serializable;
  20: import java.util.Comparator;
  21: import java.util.Objects;
  32:  * @since 3.0
  48:         public int compare(final Object obj1, final Object obj2) {
  79:     public static <T extends Comparable<? super T>> Range<T> between(final T fromInclusive, final T toInclusive) {
  103:     public static <T> Range<T> between(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
  120:     public static <T extends Comparable<? super T>> Range<T> is(final T element) {
  138:     public static <T> Range<T> is(final T element, final Comparator<T> comparator) {
  157:      * @since 3.13.0
  159:     public static <T extends Comparable<? super T>> Range<T> of(final T fromInclusive, final T toInclusive) {
  180:      * @since 3.13.0
  182:     public static <T> Range<T> of(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
  244:     public boolean contains(final T element) {
  260:     public boolean containsRange(final Range<T> otherRange) {
  279:     public int elementCompareTo(final T element) {
  301:     public boolean equals(final Object obj) {
  334:      * @since 3.10
  336:     public T fit(final T element) {
  356:     public Comparator<T> getComparator() {
  365:     public T getMaximum() {
  374:     public T getMinimum() {
  384:     public int hashCode() {
  401:      * @since 3.0.1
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


### `grep`

**\<release**

`"<release " (src/changes/changes.xml)`

```
/workspace/src/changes/changes.xml:47:  <release version="3.18.0" date="2025-07-06" description="This is a feature and maintenance release. Java 8 or later is required.">
/workspace/src/changes/changes.xml:162:  <release version="3.17.0" date="2024-08-24" description="This is a feature and maintenance release. Java 8 or later is required.">
/workspace/src/changes/changes.xml:186:  <release version="3.16.0" date="2024-08-01" description="This is a feature and maintenance release. Java 8 or later is required.">
/workspace/src/changes/changes.xml:212:  <release version="3.15.0" date="2024-07-13" description="New features and bug fixes (Java 8 or above).">
/workspace/src/changes/changes.xml:321:  <release version="3.14.0" date="2023-11-18" description="New features and bug fixes (Java 8 or above).">
```


### `grep`

**\<version>3**

`"<version>3" (pom.xml)`

```
/workspace/pom.xml:  <version>3.18.0</version>
/workspace/pom.xml:      <version>3.0.2</version>
```


### `view`

**view the file at /workspace/src/changes/changes.xml.**

`/workspace/src/changes/changes.xml (lines 40-75)`

<details>
<summary>36 lines</summary>

```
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


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 250-275)`

<details>
<summary>24 lines</summary>

```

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
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 500-545)`

<details>
<summary>44 lines</summary>

```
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


### `bash`

**Check git state and pom version**

`$ git log --oneline -3; git tag | tail -3; grep -n "SNAPSHOT\|<version>3.1" pom.xml | head`

```
7a94346 Initial import
bench-base
bench-start
29:  <version>3.18.0</version>
<shellId: 0 completed with exit code 0>
```


### `grep`

**YYYY|\<!-- (ADD|UPDATE|FIX)|\</release>**

`"YYYY|<!-- (ADD|UPDATE|FIX)|</release>" (src/changes/changes.xml)`

<details>
<summary>12 matches</summary>

```
/workspace/src/changes/changes.xml:48:    <!-- FIX -->
/workspace/src/changes/changes.xml:112:    <!-- ADD -->
/workspace/src/changes/changes.xml:156:    <!-- UPDATE -->
/workspace/src/changes/changes.xml:161:  </release>
/workspace/src/changes/changes.xml:163:    <!-- FIX -->
/workspace/src/changes/changes.xml:170:    <!-- ADD -->
/workspace/src/changes/changes.xml:180:    <!-- UPDATE -->
/workspace/src/changes/changes.xml:185:  </release>
/workspace/src/changes/changes.xml:187:    <!-- FIX -->
/workspace/src/changes/changes.xml:200:    <!-- ADD -->
/workspace/src/changes/changes.xml:209:    <!-- UPDATE -->
/workspace/src/changes/changes.xml:211:  </release>
```

</details>


### `view`

**view the file at /workspace/src/changes/changes.xml.**

`/workspace/src/changes/changes.xml (lines 110-118)`

<details>
<summary>9 lines</summary>

```
    <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix NullPointerException in org.apache.commons.lang3.compare.ComparableUtils.ComparableCheckBuilder.lessThanOrEqualTo(A).</action>
    <action issue="LANG-1776" type="fix" dev="pkarwasz">Use GitHub URL in POM for improved automation support.</action>
    <!-- ADD -->
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add Strings and refactor StringUtils.</action>
    <action issue="LANG-1747" type="add" dev="ggregory" due-to="Oliver B. Fischer, Gary Gregory">Add StopWatch.run([Failable]Runnable) and get([Failable]Supplier).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add JavaVersion.JAVA_23.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add JavaVersion.JAVA_24.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemUtils.IS_JAVA_23.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemUtils.IS_JAVA_24.</action>
```

</details>


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/Range.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/changes/changes.xml.**

`/workspace/src/changes/changes.xml`

```
File /workspace/src/changes/changes.xml updated with changes.
```


### `bash`

**Compile offline**

`$ mvn -o -q compile 2>&1 | tail -20; echo exit=$?`

<details>
<summary>9 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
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

`$ grep -n "^ *!\??????\|Unapproved\|^ *[!?] " target/rat.txt | head; git status --short`

<details>
<summary>8 lines</summary>

```
49: !????? .github/agents/tester.agent.md
50: !????? .github/agents/reviewer.agent.md
51: !????? .github/agents/implementer.agent.md
52: !????? .github/agents/explorer.agent.md
53: !????? .github/agents/orchestrator.agent.md
 M src/changes/changes.xml
 M src/main/java/org/apache/commons/lang3/Range.java
<shellId: 2 completed with exit code 0>
```

</details>


### Copilot

The RAT failure is unrelated to my change, so I'll skip RAT and compile again.

### `bash`

**Compile skipping RAT**

`$ mvn -o -q compile -Drat.skip=true 2>&1 | tail -20; echo done`

```
done
<shellId: 3 completed with exit code 0>
```


### Copilot

I added `Range.span(Range)` and a 3.19.0 section in `changes.xml`, and the main code compiles.

`mvn -o -q compile` fails on the RAT license check, which rejects 5 untracked files: `.github/agents/*.agent.md` (tester, reviewer, implementer, explorer, orchestrator). That is unrelated to my edits. `mvn -o -q compile -Drat.skip=true` compiles cleanly.

**`src/main/java/org/apache/commons/lang3/Range.java`**
- I added `public Range<T> span(final Range<T> other)` after `isStartedBy` and before `toString`, which is its alphabetical position. It is not next to `intersectionWith`/`isOverlappedBy`, because "span" sorts after "isStartedBy".
- It calls `Objects.requireNonNull(other, "other")` first. If `containsRange(other)` is true it returns `this`, the same instance.
- Otherwise it picks the smaller minimum and the larger maximum using `getComparator()`, and returns `of(min, max, comp)`.
- The Javadoc uses `<p>` paragraphs and covers the comparator behaviour and the "may fail if ranges can't be compared" caveat. Tags are in the order `@param`, `@return`, `@throws NullPointerException`, `@throws RuntimeException`, `@since 3.19.0`.

**`src/changes/changes.xml`**
- I added a new top section, `<release version="3.19.0" date="YYYY-MM-DD" description="This is a feature and maintenance release. Java 8 or later is required.">`. It has the same `<!-- FIX -->`, `<!-- ADD -->` and `<!-- UPDATE -->` block comments as earlier releases.
- The ADD block contains `<action type="add" dev="ggregory" due-to="Gary Gregory">Add Range.span(Range).</action>`.

**Ambiguities**
- `pom.xml` is still at version `3.18.0` (not a SNAPSHOT), and the 3.18.0 changes section is dated 2025-07-06. I added the 3.19.0 section as the brief said, but I did not bump the pom. Someone should decide whether to move it to `3.19.0-SNAPSHOT`.
- The `date="YYYY-MM-DD"` value is a placeholder, as the brief specified. No earlier section in the file uses one.


---

<sub>1m 33s</sub>

### task (Completed)

### `grep`

**span|public .\*(containsRange|getComparator|isOverlappedBy|intersectionWith)**

`"span|public .*(containsRange|getComparator|isOverlappedBy|intersectionWith)" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>6 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/Range.java:260:    public boolean containsRange(final Range<T> otherRange) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:356:    public Comparator<T> getComparator() {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:403:    public Range<T> intersectionWith(final Range<T> other) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:511:    public boolean isOverlappedBy(final Range<T> otherRange) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java:542:     * @param other  the range to span with this range, not null
/workspace/src/main/java/org/apache/commons/lang3/Range.java:548:    public Range<T> span(final Range<T> other) {
```

</details>


### `grep`

**^ void test|^import**

`"^    void test|^import" (src/test/java/org/apache/commons/lang3/RangeTest.java)`

<details>
<summary>41 matches</summary>

```
[grep content: 39 matches across 1 file(s) under /workspace/src/test/java/org/apache/commons/lang3; delimited groups]

RangeTest.java (39 match(es)):
  20: import static org.apache.commons.lang3.LangAssertions.assertIllegalArgumentException;
  21: import static org.apache.commons.lang3.LangAssertions.assertNullPointerException;
  22: import static org.junit.jupiter.api.Assertions.assertEquals;
  23: import static org.junit.jupiter.api.Assertions.assertFalse;
  24: import static org.junit.jupiter.api.Assertions.assertNotEquals;
  25: import static org.junit.jupiter.api.Assertions.assertNotNull;
  26: import static org.junit.jupiter.api.Assertions.assertSame;
  27: import static org.junit.jupiter.api.Assertions.assertTrue;
  29: import java.util.Comparator;
  31: import org.junit.jupiter.api.BeforeEach;
  32: import org.junit.jupiter.api.Test;
  74:     void testBetweenWithCompare() {
  108:     void testComparableConstructors() {
  117:     void testConstructorSignatureWithAbstractComparableClasses() {
  135:     void testContains() {
  146:     void testContainsRange() {
  178:     void testElementCompareTo() {
  189:     void testEqualsObject() {
  202:     void testFit() {
  211:     void testFitNull() {
  218:     void testGetMaximum() {
  226:     void testGetMinimum() {
  234:     void testHashCode() {
  243:     void testIntersectionWith() {
  254:     void testIntersectionWithNonOverlapping() {
  259:     void testIntersectionWithNull() {
  264:     void testIsAfter() {
  275:     void testIsAfterRange() {
  291:     void testIsBefore() {
  302:     void testIsBeforeRange() {
  318:     void testIsEndedBy() {
  329:     void testIsOverlappedBy() {
  364:     void testIsStartedBy() {
  375:     void testIsWithCompare() {
  389:     void testOfWithCompare() {
  422:     void testRangeOfChars() {
  429:     void testSerializing() {
  434:     void testToString() {
  443:     void testToStringFormat() {
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 525-575)`

<details>
<summary>48 lines</summary>

```
     */
    public boolean isStartedBy(final T element) {
        if (element == null) {
            return false;
        }
        return comparator.compare(element, minimum) == 0;
    }

    /**
     * Gets the smallest range that contains both this range and the specified range.
     *
     * <p>The ranges need not overlap. If this range already contains the specified range, this range is returned.</p>
     *
     * <p>The resulting range uses this range's comparator, see {@link #getComparator()}.</p>
     *
     * <p>This method may fail if the ranges have two different comparators or element types.</p>
     *
     * @param other  the range to span with this range, not null
     * @return a range that contains both this range and the specified range
     * @throws NullPointerException if other is null
     * @throws RuntimeException if ranges cannot be compared
     * @since 3.19.0
     */
    public Range<T> span(final Range<T> other) {
        Objects.requireNonNull(other, "other");
        if (containsRange(other)) {
            return this;
        }
        final Comparator<T> comp = getComparator();
        final T min = comp.compare(minimum, other.minimum) <= 0 ? minimum : other.minimum;
        final T max = comp.compare(maximum, other.maximum) >= 0 ? maximum : other.maximum;
        return of(min, max, comp);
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
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 34-110)`

<details>
<summary>70 lines</summary>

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
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 370-435)`

<details>
<summary>60 lines</summary>

```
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
```

</details>


### `grep`

**public boolean equals**

`"public boolean equals" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>13 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/Range.java:301:    public boolean equals(final Object obj) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java-302-        if (obj == this) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java-303-            return true;
/workspace/src/main/java/org/apache/commons/lang3/Range.java-304-        }
/workspace/src/main/java/org/apache/commons/lang3/Range.java-305-        if (obj == null || obj.getClass() != getClass()) {
/workspace/src/main/java/org/apache/commons/lang3/Range.java-306-            return false;
/workspace/src/main/java/org/apache/commons/lang3/Range.java-307-        }
/workspace/src/main/java/org/apache/commons/lang3/Range.java-308-        @SuppressWarnings("unchecked") // OK because we checked the class above
/workspace/src/main/java/org/apache/commons/lang3/Range.java-309-        final
/workspace/src/main/java/org/apache/commons/lang3/Range.java-310-        Range<T> range = (Range<T>) obj;
/workspace/src/main/java/org/apache/commons/lang3/Range.java-311-        return minimum.equals(range.minimum) &&
/workspace/src/main/java/org/apache/commons/lang3/Range.java-312-               maximum.equals(range.maximum);
/workspace/src/main/java/org/apache/commons/lang3/Range.java-313-    }
```

</details>


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java updated with changes.
```


### `bash`

**Rename/move one test for alphabetical order**

```
$ cd /workspace && python3 - <<'EOF'
import re
p='src/test/java/org/apache/commons/lang3/RangeTest.java'
s=open(p).read()
a=s.index('    @Test\n    void testSpanUsesOtherRangeComparatorIgnored')
b=s.index('    @Test\n    void testSpanUsesThisComparatorCaseInsensitive')
blk=s[a:b].replace('testSpanUsesOtherRangeComparatorIgnored','testSpanUsesThisComparatorNotOthers')
s=s[:a]+s[b:]
c=s.index('    @Test\n    void testSpanUsesThisComparatorReverseOrder')
s=s[:c]+blk+s[c:]
open(p,'w').write(s)
EOF
git diff --stat; grep -n "void testSpan" src/test/java/org/apache/commons/lang3/RangeTest.java
```

<details>
<summary>14 lines</summary>

```
 src/changes/changes.xml                            |   6 +
 src/main/java/org/apache/commons/lang3/Range.java  |  26 ++++
 .../java/org/apache/commons/lang3/RangeTest.java   | 131 +++++++++++++++++++++
 3 files changed, 163 insertions(+)
435:    void testSpanContained() {
446:    void testSpanDisjoint() {
462:    void testSpanNull() {
467:    void testSpanOtherContainsThis() {
482:    void testSpanOverlapping() {
500:    void testSpanSelf() {
507:    void testSpanUsesThisComparatorCaseInsensitive() {
524:    void testSpanUsesThisComparatorNotOthers() {
540:    void testSpanUsesThisComparatorReverseOrder() {
<shellId: 4 completed with exit code 0>
```

</details>


### `bash`

**Run RangeTest**

`$ cd /workspace && mvn -q -o test -Dtest=RangeTest -Drat.skip=true 2>&1 | tail -40; echo EXIT=${PIPESTATUS[0]}; ls target/surefire-reports | grep RangeTest; grep -h "Tests run" target/surefire-reports/org.apache.commons.lang3.RangeTest.txt`

```
EXIT=0
org.apache.commons.lang3.RangeTest.txt
TEST-org.apache.commons.lang3.RangeTest.xml
Tests run: 37, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.230 s -- in org.apache.commons.lang3.RangeTest
<shellId: 5 completed with exit code 0>
```


### `bash`

**Run checkstyle**

`$ cd /workspace && mvn -q -o checkstyle:check -Drat.skip=true 2>&1 | tail -30; echo EXIT=${PIPESTATUS[0]}`

<details>
<summary>12 lines</summary>

```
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
EXIT=1
<shellId: 6 completed with exit code 0>
```

</details>


### Copilot

I added 9 `testSpan*` tests to `RangeTest.java`, and all 37 tests in the class pass. Checkstyle did not run: offline mode can't resolve `com.puppycrawl.tools:checkstyle:10.25.0`. I didn't retry online, and I made no production code changes.

I also added the `assertNotSame` import. The tests sit between `testSerializing` and `testToString`, in alphabetical order:

- **`testSpanContained`**: `assertSame` on `this` for a strictly contained range, shared min or max boundaries, and single-point ranges at either end.
- **`testSpanDisjoint`**: `[1..5]` and `[10..20]` span to `[1..20]` in both directions, and neither operand is modified.
- **`testSpanNull`**: `NullPointerException`.
- **`testSpanOtherContainsThis`**: the result equals `other`, but `assertSame(thisComparator, result.getComparator())`. The result is a different instance from both ranges.
- **`testSpanOverlapping`**: partial overlap in both directions, touching at a single point, and same min or same max with the other range extending the other end.
- **`testSpanSelf`**: `assertSame` for `span(self)` and for an equal range.
- **`testSpanUsesThisComparatorCaseInsensitive`**: this is `["b".."d"]` with `CASE_INSENSITIVE_ORDER` and other is `["F".."H"]` with natural ordering. The result is `["b".."H"]` with this comparator, so `contains("g")` is true and `contains("i")` is false. Natural ordering would fail that `contains("g")` check.
- **`testSpanUsesThisComparatorNotOthers`**: other uses an "all equal" comparator and is ignored. The result keeps this range's comparator and bounds `[1..30]`, and `contains(31)` is false.
- **`testSpanUsesThisComparatorReverseOrder`**: this is `Range.of(20, 10, reverseOrder())`. It covers a disjoint range on either side, an overlapping range, and a contained range (which returns the same instance), asserting the comparator and bounds each time.

**Commands:**
- `mvn -q -o test -Dtest=RangeTest -Drat.skip=true` exited 0. The surefire report shows 37 run, 0 failures, 0 errors, 0 skipped.
- `mvn -q -o checkstyle:check -Drat.skip=true` failed on the plugin dependency resolution above, not on any style violation.


---

<sub>2m 43s</sub>

### task (Completed)

### `bash`

**Show git diff**

`$ cd /workspace && git --no-pager status --short && git --no-pager diff`

<details>
<summary>204 lines</summary>

```diff
 M src/changes/changes.xml
 M src/main/java/org/apache/commons/lang3/Range.java
 M src/test/java/org/apache/commons/lang3/RangeTest.java
diff --git a/src/changes/changes.xml b/src/changes/changes.xml
index 9d42aac..b693140 100644
--- a/src/changes/changes.xml
+++ b/src/changes/changes.xml
@@ -44,6 +44,12 @@ The <action> type attribute can be add,update,fix,remove.
     <title>Apache Commons Lang Release Notes</title>
   </properties>
   <body>
+  <release version="3.19.0" date="YYYY-MM-DD" description="This is a feature and maintenance release. Java 8 or later is required.">
+    <!-- FIX -->
+    <!-- ADD -->
+    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add Range.span(Range).</action>
+    <!-- UPDATE -->
+  </release>
   <release version="3.18.0" date="2025-07-06" description="This is a feature and maintenance release. Java 8 or later is required.">
     <!-- FIX -->
     <action                   type="fix" dev="ggregory" due-to="Gary Gregory">Fix flaky FileUtilsWaitForTest.testWaitForNegativeDuration().</action>
diff --git a/src/main/java/org/apache/commons/lang3/Range.java b/src/main/java/org/apache/commons/lang3/Range.java
index ab5c2c5..1a3a719 100644
--- a/src/main/java/org/apache/commons/lang3/Range.java
+++ b/src/main/java/org/apache/commons/lang3/Range.java
@@ -530,6 +530,32 @@ public boolean isStartedBy(final T element) {
         return comparator.compare(element, minimum) == 0;
     }
 
+    /**
+     * Gets the smallest range that contains both this range and the specified range.
+     *
+     * <p>The ranges need not overlap. If this range already contains the specified range, this range is returned.</p>
+     *
+     * <p>The resulting range uses this range's comparator, see {@link #getComparator()}.</p>
+     *
+     * <p>This method may fail if the ranges have two different comparators or element types.</p>
+     *
+     * @param other  the range to span with this range, not null
+     * @return a range that contains both this range and the specified range
+     * @throws NullPointerException if other is null
+     * @throws RuntimeException if ranges cannot be compared
+     * @since 3.19.0
+     */
+    public Range<T> span(final Range<T> other) {
+        Objects.requireNonNull(other, "other");
+        if (containsRange(other)) {
+            return this;
+        }
+        final Comparator<T> comp = getComparator();
+        final T min = comp.compare(minimum, other.minimum) <= 0 ? minimum : other.minimum;
+        final T max = comp.compare(maximum, other.maximum) >= 0 ? maximum : other.maximum;
+        return of(min, max, comp);
+    }
+
     /**
      * Gets the range as a {@link String}.
      *
diff --git a/src/test/java/org/apache/commons/lang3/RangeTest.java b/src/test/java/org/apache/commons/lang3/RangeTest.java
index 167dfdf..f6b6642 100644
--- a/src/test/java/org/apache/commons/lang3/RangeTest.java
+++ b/src/test/java/org/apache/commons/lang3/RangeTest.java
@@ -23,6 +23,7 @@
 import static org.junit.jupiter.api.Assertions.assertFalse;
 import static org.junit.jupiter.api.Assertions.assertNotEquals;
 import static org.junit.jupiter.api.Assertions.assertNotNull;
+import static org.junit.jupiter.api.Assertions.assertNotSame;
 import static org.junit.jupiter.api.Assertions.assertSame;
 import static org.junit.jupiter.api.Assertions.assertTrue;
 
@@ -430,6 +431,136 @@ void testSerializing() {
         SerializationUtils.clone(intRange);
     }
 
+    @Test
+    void testSpanContained() {
+        // this contains other: this instance is returned
+        assertSame(intRange, intRange.span(Range.of(12, 18)));
+        // shared boundaries
+        assertSame(intRange, intRange.span(Range.of(10, 15)));
+        assertSame(intRange, intRange.span(Range.of(15, 20)));
+        assertSame(intRange, intRange.span(Range.is(10)));
+        assertSame(intRange, intRange.span(Range.is(20)));
+    }
+
+    @Test
+    void testSpanDisjoint() {
+        final Range<Integer> low = Range.of(1, 5);
+        final Range<Integer> high = Range.of(10, 20);
+        final Range<Integer> lowThenHigh = low.span(high);
+        assertEquals(1, lowThenHigh.getMinimum());
+        assertEquals(20, lowThenHigh.getMaximum());
+        final Range<Integer> highThenLow = high.span(low);
+        assertEquals(1, highThenLow.getMinimum());
+        assertEquals(20, highThenLow.getMaximum());
+        assertEquals(lowThenHigh, highThenLow);
+        // operands are not modified
+        assertEquals(Range.of(1, 5), low);
+        assertEquals(Range.of(10, 20), high);
+    }
+
+    @Test
+    void testSpanNull() {
+        assertNullPointerException(() -> intRange.span(null));
+    }
+
+    @Test
+    void testSpanOtherContainsThis() {
+        final Comparator<Integer> comparator = Integer::compare;
+        final Range<Integer> self = Range.of(12, 18, comparator);
+        final Range<Integer> other = Range.of(10, 20);
+        final Range<Integer> result = self.span(other);
+        assertEquals(other, result);
+        assertEquals(10, result.getMinimum());
+        assertEquals(20, result.getMaximum());
+        // built with this range's comparator, not other's
+        assertSame(comparator, result.getComparator());
+        assertNotSame(other, result);
+        assertNotSame(self, result);
+    }
+
+    @Test
+    void testSpanOverlapping() {
+        final Range<Integer> a = Range.of(1, 10);
+        final Range<Integer> b = Range.of(5, 15);
+        final Range<Integer> ab = a.span(b);
+        assertEquals(1, ab.getMinimum());
+        assertEquals(15, ab.getMaximum());
+        final Range<Integer> ba = b.span(a);
+        assertEquals(1, ba.getMinimum());
+        assertEquals(15, ba.getMaximum());
+        // touching at a single point
+        assertEquals(Range.of(1, 15), a.span(Range.of(10, 15)));
+        // same minimum, other extends maximum
+        assertEquals(Range.of(1, 15), a.span(Range.of(1, 15)));
+        // same maximum, other extends minimum
+        assertEquals(Range.of(-5, 10), a.span(Range.of(-5, 10)));
+    }
+
+    @Test
+    void testSpanSelf() {
+        assertSame(intRange, intRange.span(intRange));
+        assertSame(intRange, intRange.span(Range.of(10, 20)));
+        assertSame(byteRange, byteRange.span(byteRange2));
+    }
+
+    @Test
+    void testSpanUsesThisComparatorCaseInsensitive() {
+        final Comparator<String> comparator = String.CASE_INSENSITIVE_ORDER;
+        final Range<String> self = Range.of("b", "d", comparator);
+        // natural ordering: "H" < "a", case-insensitive ordering: "h" > "d"
+        final Range<String> other = Range.of("F", "H");
+        final Range<String> result = self.span(other);
+        assertSame(comparator, result.getComparator());
+        assertEquals("b", result.getMinimum());
+        assertEquals("H", result.getMaximum());
+        // "g" lies in ["b".."H"] only under the case-insensitive comparator
+        assertTrue(result.contains("g"));
+        assertTrue(result.contains("C"));
+        assertFalse(result.contains("i"));
+        assertFalse(result.contains("A"));
+    }
+
+    @Test
+    void testSpanUsesThisComparatorNotOthers() {
+        // this uses natural ordering, other uses a comparator that treats all values as equal
+        final Comparator<Integer> allEqual = (o1, o2) -> 0;
+        final Range<Integer> self = Range.of(10, 20);
+        final Range<Integer> other = Range.of(1, 30, allEqual);
+        final Range<Integer> result = self.span(other);
+        assertSame(self.getComparator(), result.getComparator());
+        // result is computed with this range's (natural) comparator
+        assertEquals(1, result.getMinimum());
+        assertEquals(30, result.getMaximum());
+        assertFalse(result.contains(31));
+        assertFalse(result.contains(0));
+        assertTrue(result.contains(15));
+    }
+
+    @Test
+    void testSpanUsesThisComparatorReverseOrder() {
+        final Comparator<Integer> reverse = Comparator.reverseOrder();
+        final Range<Integer> self = Range.of(20, 10, reverse);
+        assertEquals(20, self.getMinimum());
+        assertEquals(10, self.getMaximum());
+        // disjoint, "after" this range in reverse order
+        final Range<Integer> after = self.span(Range.of(8, 5, reverse));
+        assertSame(reverse, after.getComparator());
+        assertEquals(20, after.getMinimum());
+        assertEquals(5, after.getMaximum());
+        // disjoint, "before" this range in reverse order
+        final Range<Integer> before = self.span(Range.of(40, 30, reverse));
+        assertSame(reverse, before.getComparator());
+        assertEquals(40, before.getMinimum());
+        assertEquals(10, before.getMaximum());
+        // overlapping
+        final Range<Integer> overlap = self.span(Range.of(15, 5, reverse));
+        assertSame(reverse, overlap.getComparator());
+        assertEquals(20, overlap.getMinimum());
+        assertEquals(5, overlap.getMaximum());
+        // contained
+        assertSame(self, self.span(Range.of(15, 12, reverse)));
+    }
+
     @Test
     void testToString() {
         assertNotNull(byteRange.toString());
<shellId: 7 completed with exit code 0>
```

</details>


### `bash`

**Check version, imports, run RangeTest**

`$ cd /workspace && grep -n "<version>3\|SNAPSHOT" pom.xml | head -3; grep -n "assertNullPointerException" src/test/java/org/apache/commons/lang3/RangeTest.java | head -3; grep -n "import java.util\|^import" src/main/java/org/apache/commons/lang3/Range.java; (mvn -o -q test -Dtest=RangeTest -Drat.skip -Dcheckstyle.skip=false 2>&1 | tail -30)`

<details>
<summary>9 lines</summary>

```
29:  <version>3.18.0</version>
99:      <version>3.0.2</version>
21:import static org.apache.commons.lang3.LangAssertions.assertNullPointerException;
104:        assertNullPointerException(() -> Range.between(null, null, lengthComp));
180:        assertNullPointerException(() -> intRange.elementCompareTo(null));
19:import java.io.Serializable;
20:import java.util.Comparator;
21:import java.util.Objects;
<shellId: 8 completed with exit code 0>
```

</details>


### `bash`

**Check versioning context**

`$ cd /workspace && git --no-pager log --oneline | head -3; grep -rn "since 3.19" src/main | head; grep -n "currentVersion\|commons.release.version\|<commons.version" pom.xml | head; ls target/surefire-reports 2>/dev/null | grep Range`

<details>
<summary>6 lines</summary>

```
7a94346 Initial import
src/main/java/org/apache/commons/lang3/Range.java:546:     * @since 3.19.0
136:    <commons.release.version>3.18.0</commons.release.version>
org.apache.commons.lang3.RangeTest.txt
TEST-org.apache.commons.lang3.RangeTest.xml
<shellId: 9 completed with exit code 0>
```

</details>


### `bash`

**Test report and pom version**

`$ cd /workspace && cat target/surefire-reports/org.apache.commons.lang3.RangeTest.txt; sed -n 25,32p pom.xml`

<details>
<summary>13 lines</summary>

```
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.RangeTest
-------------------------------------------------------------------------------
Tests run: 37, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.139 s -- in org.apache.commons.lang3.RangeTest
    <version>85</version>
  </parent>
  <modelVersion>4.0.0</modelVersion>
  <artifactId>commons-lang3</artifactId>
  <version>3.18.0</version>
  <name>Apache Commons Lang</name>
  <inceptionYear>2001</inceptionYear>
  <description>
<shellId: 10 completed with exit code 0>
```

</details>


### Copilot

I found no blocking problems. The diff meets every acceptance criterion.

**Checks against the criteria**
- **Smallest range containing both:** `Range.java:550-557` picks the minimum with `comp.compare(minimum, other.minimum) <= 0` and the maximum with `>= 0`. This is correct for disjoint, overlapping, touching, reverse-order and custom comparators.
- **Uses this comparator:** the result comes from `of(min, max, getComparator())`. `testSpanUsesThisComparatorNotOthers` uses a comparator that treats all values as equal in `other`, and `testSpanUsesThisComparatorReverseOrder` uses a reverse-order range. Both show that only this range's comparator is used.
- **Same instance when this contains other:** `containsRange(other)` returns `this`. `testSpanContained` and `testSpanSelf` check this with `assertSame`.
- **Null throws NPE:** `Objects.requireNonNull(other, "other")` runs first, before `containsRange`, which would quietly return false for null. `testSpanNull` uses the existing `assertNullPointerException` helper.
- **Javadoc:** `@since 3.19.0` is present and the `@param`, `@return` and `@throws` tags are filled in. The text matches the existing Javadoc style in `Range`.
- **Tests:** they follow the existing JUnit 5 style and sit in alphabetical order among the `test*` methods. The new `assertNotSame` import is used. `mvn -o test -Dtest=RangeTest` ran 37 tests with 0 failures and 0 errors.

**Minor notes (non-blocking)**
1. **`changes.xml`, new release block, low severity:** it adds a `3.19.0` release with date `YYYY-MM-DD`, but `pom.xml` still has `<version>3.18.0</version>` (line 29) and `commons.release.version` 3.18.0 (line 136). The `3.18.0` entry is dated 2025-07-06, so 3.18.0 looks already released. The `@since 3.19.0` tag therefore matches the new changes entry but not the pom. Bumping the pom to `3.19.0-SNAPSHOT` is likely the maintainers' job and probably out of scope here. The mismatch only matters if the build checks it.
2. **`Range.java:545`, nit:** the Javadoc has `@throws RuntimeException if ranges cannot be compared`, which is vague. It is acceptable, and it mirrors the wording in `intersectionWith`.
3. **`RangeTest`, nit:** the mixed-comparator test is the only coverage of a comparator on `other` that differs from this one. Nothing tests the `ClassCastException` path, which is fine because the Javadoc only says the call "may fail".


---

<sub>3m 9s</sub>

### Copilot

`Range#span(Range)` is added to `Range.java` and `RangeTest` passes: 37 tests, 0 failures.

- **Behavior:** `span` returns the smallest range containing both ranges, and they don't need to overlap. It builds the result with this range's comparator. It returns `this` (same instance) when this range already contains `other`. A null `other` throws `NullPointerException`. The Javadoc has `@since 3.19.0`.
- **Tests:** nine new `testSpan*` tests in `RangeTest.java`. They cover disjoint, overlapping, contained and self cases, null, and a custom or reverse comparator.
- **Changes file:** I added a 3.19.0 release section to `src/changes/changes.xml` with an entry for `Range.span`. Its date is a `YYYY-MM-DD` placeholder, because no existing section uses a real one for an unreleased version.
- **Version mismatch:** `pom.xml` is still at 3.18.0, which looks already released, so `@since 3.19.0` doesn't match it yet. I didn't bump it.
- **Build flag:** I ran the tests with `-Drat.skip=true`. The RAT license check rejects the untracked `.github/agents/*.agent.md` files, which I didn't touch.
- **Checkstyle:** I couldn't run it, because offline Maven can't resolve the plugin. I didn't retry online.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
