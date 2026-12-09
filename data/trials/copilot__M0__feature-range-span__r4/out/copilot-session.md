# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `2789d345-f242-4ecd-8177-790697c5c520`  
> - **Started:** 12/9/2026, 9:37:04 PM  
> - **Duration:** 3m 0s  
> - **Exported:** 12/9/2026, 9:40:05 PM  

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

### Copilot

Starting with the explorer to map `Range` and its tests.

---

<sub>5s</sub>

### task (Completed)

### `glob`

**\*\*/Range.java**

`"**/Range.java"`

```
./src/main/java/org/apache/commons/lang3/Range.java
```


### `glob`

**\*\*/RangeTest.java**

`"**/RangeTest.java"`

```
./src/test/java/org/apache/commons/lang3/RangeTest.java
```


### `glob`

**src/changes/\***

`"src/changes/*"`

```
./src/changes/changes.xml
./src/changes/release-notes.vm
```


### `grep`

**\<version>|\<commons.release.version>|\<commons.bc.version>**

`"<version>|<commons.release.version>|<commons.bc.version>" (pom.xml)`

<details>
<summary>8 matches</summary>

```
/workspace/pom.xml:25:    <version>85</version>
/workspace/pom.xml:29:  <version>3.18.0</version>
/workspace/pom.xml:74:      <version>5.6.0</version>
/workspace/pom.xml:81:      <version>${commons.text.version}</version>
/workspace/pom.xml:87:      <version>${jmh.version}</version>
/workspace/pom.xml:93:      <version>${jmh.version}</version>
/workspace/pom.xml:99:      <version>3.0.2</version>
/workspace/pom.xml:136:    <commons.release.version>3.18.0</commons.release.version>
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java`

```
File too large to read at once (20.2 KB). Consider using the grep tool to search within the file, or view with view_range to read specific sections.
```


### `grep`

**^import|^ private|^ \[A-Za-z\].\*Range|@Test|^public|^class|@since|@BeforeEach**

`"^import|^    private|^    [A-Za-z].*Range|@Test|^public|^class|@since|@BeforeEach" (src/test/java/org/apache/commons/lang3/RangeTest.java)`

<details>
<summary>54 matches</summary>

```
[grep content: 52 matches across 1 file(s) under /workspace/src/test/java/org/apache/commons/lang3; delimited groups]

RangeTest.java (52 match(es)):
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
  53:     private Range<Byte> byteRange;
  54:     private Range<Byte> byteRange2;
  55:     private Range<Byte> byteRange3;
  56:     private Range<Double> doubleRange;
  57:     private Range<Float> floatRange;
  58:     private Range<Integer> intRange;
  59:     private Range<Long> longRange;
  61:     @BeforeEach
  73:     @Test
  107:     @Test
  116:     @Test
  134:     @Test
  145:     @Test
  146:     void testContainsRange() {
  177:     @Test
  188:     @Test
  201:     @Test
  210:     @Test
  217:     @Test
  225:     @Test
  233:     @Test
  242:     @Test
  253:     @Test
  258:     @Test
  263:     @Test
  274:     @Test
  275:     void testIsAfterRange() {
  290:     @Test
  301:     @Test
  302:     void testIsBeforeRange() {
  317:     @Test
  328:     @Test
  363:     @Test
  374:     @Test
  388:     @Test
  421:     @Test
  422:     void testRangeOfChars() {
  428:     @Test
  433:     @Test
  442:     @Test
```

</details>


### `view`

**view the file at /workspace/src/changes/changes.xml.**

`/workspace/src/changes/changes.xml (lines 15-70)`

<details>
<summary>48 lines</summary>

```
     See the License for the specific language governing permissions and
     limitations under the License.
  -->

<!--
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
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 17-260)`

<details>
<summary>225 lines</summary>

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
```

</details>


### `grep`

**@since|^ public|^ private|^ \[A-Za-z\<\].\*\\(.\*\\) \\{**

`"@since|^    public|^    private|^    [A-Za-z<].*\(.*\) \{" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>41 matches</summary>

```
[grep content: 39 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

Range.java (39 match(es)):
  32:  * @since 3.0
  37:     private enum ComparableComparator implements Comparator {
  58:     private static final long serialVersionUID = 1L;
  79:     public static <T extends Comparable<? super T>> Range<T> between(final T fromInclusive, final T toInclusive) {
  103:     public static <T> Range<T> between(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
  120:     public static <T extends Comparable<? super T>> Range<T> is(final T element) {
  138:     public static <T> Range<T> is(final T element, final Comparator<T> comparator) {
  157:      * @since 3.13.0
  159:     public static <T extends Comparable<? super T>> Range<T> of(final T fromInclusive, final T toInclusive) {
  180:      * @since 3.13.0
  182:     public static <T> Range<T> of(final T fromInclusive, final T toInclusive, final Comparator<T> comparator) {
  189:     private final Comparator<T> comparator;
  194:     private transient int hashCode;
  199:     private final T maximum;
  204:     private final T minimum;
  209:     private transient String toString;
  221:     Range(final T element1, final T element2, final Comparator<T> comp) {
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

**\<release |\<!-- (ADD|FIX|UPDATE|REMOVE)|Range**

`"<release |<!-- (ADD|FIX|UPDATE|REMOVE)|Range" (src/changes/changes.xml)`

<details>
<summary>42 matches</summary>

```
[grep content: 40 matches across 1 file(s) under /workspace/src/changes; delimited groups]

changes.xml (40 match(es)):
  47:   <release version="3.18.0" date="2025-07-06" description="This is a feature and maintenance release. Java 8 or later is required.">
  48:     <!-- FIX -->
  112:     <!-- ADD -->
  119:     <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add IntegerRange.toIntStream().</action>
  120:     <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add LongRange.toLongStream().</action>
  156:     <!-- UPDATE -->
  162:   <release version="3.17.0" date="2024-08-24" description="This is a feature and maintenance release. Java 8 or later is required.">
  163:     <!-- FIX -->
  170:     <!-- ADD -->
  180:     <!-- UPDATE -->
  186:   <release version="3.16.0" date="2024-08-01" description="This is a feature and maintenance release. Java 8 or later is required.">
  187:     <!-- FIX -->
  200:     <!-- ADD -->
  209:     <!-- UPDATE -->
  212:   <release version="3.15.0" date="2024-07-13" description="New features and bug fixes (Java 8 or above).">
  213:     <!-- ADD -->
  237:     <!-- FIX -->
  312:     <!-- UPDATE -->
  318:     <!-- REMOVE -->
  321:   <release version="3.14.0" date="2023-11-18" description="New features and bug fixes (Java 8 or above).">
  322:     <!-- FIX -->
  339:     <!-- ADD -->
  357:     <!-- UPDATE -->
  363:   <release version="3.13.0" date="2023-07-23" description="New features and bug fixes (Java 8 or above).">
  364:     <!-- FIX -->
  379:     <action                   type="fix" dev="ggregory" due-to="Rushi98, Gary Gregory">Add test idea for RangeTest from PR #815 by Rushi98, but with a new comment.</action>
  380:     <action issue="LANG-1674" type="fix" dev="ggregory" due-to="singhbaljit, Gary Gregory">Make Range constructors more generic #810.</action>
  444:     <!-- ADD -->
  528:     <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add NumberRange, DoubleRange, IntegerRange, LongRange.</action>
  538:     <!-- UPDATE -->
  566:   <release version="3.12.0" date="2021-02-26" description="New features and bug fixes (Java 8 or above).">
  567:     <!-- FIX -->
  600:     <!-- ADD -->
  613:     <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add Range.INTEGER.</action>
  618:     <!-- UPDATE -->
  644:   <release version="3.11" date="2020-07-12" description="New features and bug fixes (Java 8 or above).">
  694:   <release version="3.10" date="2020-03-22" description="New features and bug fixes. Requires Java 8 or above, supports Java 9, 10, 11.">
  705:     <action issue="LANG-1479" type="add" dev="ggregory">Add Range.fit(T) to fit a value into a range.</action>
  761:   <release version="3.9" date="2019-04-09" description="New features and bug fixes. Requires Java 8 or above, supports Java 9, 10, 11.">
  778:   <release version="3.8.1" date="2018-09-19" description="This release is a bugfix for Restoring Bundle-SymbolicName in the MANIFEST.mf file.">
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 260-420)`

<details>
<summary>152 lines</summary>

```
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
```

</details>


### `view`

**view the file at /workspace/src/changes/changes.xml.**

`/workspace/src/changes/changes.xml (lines 108-162)`

<details>
<summary>55 lines</summary>

```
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
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add BasicThreadFactory.daemon().</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add ArrayUtils.startsWith.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add Predicates.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add RegExUtils methods typed to CharSequence input and deprecate old versions typed to String.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add IterableStringTokenizer.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add FailableIntToFloatFunction.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add Validate.isTrue(boolean, Supplier&lt;String&gt;).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add EnumUtils.getFirstEnum(Class&lt;E&gt;, int, ToIntFunction&lt;E&gt;, E).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add FailableToBooleanFunction.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add the @FunctionalInterface annotation to org.apache.commons.lang3.concurrent.Computable.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemUtils.getJavaIoTmpDirPath().</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemUtils.getJavaHomePath().</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemUtils.getUserDirPath().</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemUtils.getUserHomePath().</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add ArrayFill.fill(T[], FailableIntFunction)).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemProperties.JAVA_SECURITY_DEBUG.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemProperties.JAVA_SECURITY_KERBEROS_CONF.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemProperties.JAVA_SECURITY_KERBEROS_KDC.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add SystemProperties.JAVA_SECURITY_KERBEROS_REAL.</action>
    <action                   type="add" dev="ggregory" due-to="kommalapatiraviteja">Add ArrayFill.fill(boolean[], boolean) #1386.</action>
    <action                   type="add" dev="ggregory" due-to="Pankraz76, Gary Gregory">Add ObjectUtils.getIfNull(Object, Object) and deprecate defaultIfNull(Object, Object).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">org.apache.commons.lang3.mutable.Mutable now extends Supplier.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add org.apache.commons.lang3.CharUtils.isHex(char).</action>    
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add org.apache.commons.lang3.CharUtils.isOctal(char).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add org.apache.commons.lang3.concurrent.locks.LockingVisitors.reentrantLockVisitor(Object).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add org.apache.commons.lang3.concurrent.locks.LockingVisitors.create(Object, ReentrantLock).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add org.apache.commons.lang3.concurrent.locks.LockingVisitors.ReentrantLockVisitor.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add builders for LockingVisitors implementations.</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add EnumSet.stream(Class).</action>
    <action                   type="add" dev="ggregory" due-to="Gary Gregory">Add org.apache.commons.lang3.SystemProperties.isPropertySet(String).</action>
    <!-- UPDATE -->
    <action                   type="update" dev="ggregory" due-to="Gary Gregory, Dependabot">Bump org.apache.commons:commons-parent from 73 to 85 #1267, #1277, #1283, #1288, #1302, #1377.</action>
    <action                   type="update" dev="ggregory" due-to="Gary Gregory, Dependabot">[site] Bump org.codehaus.mojo:taglist-maven-plugin from 3.1.0 to 3.2.1 #1300.</action>
    <action                   type="update" dev="ggregory" due-to="Gary Gregory, Dependabot">[test] Bump org.easymock:easymock from 5.4.0 to 5.6.0 #1317, #1387.</action>
    <action                   type="update" dev="ggregory" due-to="Gary Gregory, Dependabot">[test] Bump org.apache.commons:commons-text from 1.12.0 to 1.13.1 #1336.</action>
  </release>
  <release version="3.17.0" date="2024-08-24" description="This is a feature and maintenance release. Java 8 or later is required.">
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 17-135)`

<details>
<summary>101 lines</summary>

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
```

</details>


### `grep`

**void test(Fit|Intersect|ElementCompare|Equals)**

`"void test(Fit|Intersect|ElementCompare|Equals)" (src/test/java/org/apache/commons/lang3/RangeTest.java)`

<details>
<summary>7 matches</summary>

```
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:178:    void testElementCompareTo() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:189:    void testEqualsObject() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:202:    void testFit() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:211:    void testFitNull() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:243:    void testIntersectionWith() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:254:    void testIntersectionWithNonOverlapping() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:259:    void testIntersectionWithNull() {
```

</details>


### `view`

**view the file at /workspace/pom.xml.**

`/workspace/pom.xml (lines 22-32)`

<details>
<summary>11 lines</summary>

```
  <parent>
    <groupId>org.apache.commons</groupId>
    <artifactId>commons-parent</artifactId>
    <version>85</version>
  </parent>
  <modelVersion>4.0.0</modelVersion>
  <artifactId>commons-lang3</artifactId>
  <version>3.18.0</version>
  <name>Apache Commons Lang</name>
  <inceptionYear>2001</inceptionYear>
  <description>
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 176-265)`

<details>
<summary>76 lines</summary>

```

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

    @Test
    void testIsAfter() {
        assertFalse(intRange.isAfter(null));
```

</details>


### `grep`

**isOverlappedBy**

`"isOverlappedBy" (src/main/java/org/apache/commons/lang3/Range.java)`

<details>
<summary>36 matches</summary>

```
[grep content: 2 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

Range.java (2 match(es)):
  396-     /**
  397-      * Calculate the intersection of {@code this} and an overlapping Range.
  398-      * @param other overlapping Range
  399-      * @return range representing the intersection of {@code this} and {@code other} ({@code this} if equal)
  400-      * @throws IllegalArgumentException if {@code other} does not overlap {@code this}
  401-      * @since 3.0.1
  402-      */
  403-     public Range<T> intersectionWith(final Range<T> other) {
  404:         if (!this.isOverlappedBy(other)) {
  405-             throw new IllegalArgumentException(String.format(
  406-                 "Cannot calculate intersection with non-overlapping range %s", other));
  407-         }
  408-         if (this.equals(other)) {
  409-             return this;
  410-         }
  411-         final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
  412-         final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
  503-      *
  504-      * <p>This method may fail if the ranges have two different comparators or element types.</p>
  505-      *
  506-      * @param otherRange  the range to test, null returns false
  507-      * @return true if the specified range overlaps with this
  508-      *  range; otherwise, {@code false}
  509-      * @throws RuntimeException if ranges cannot be compared
  510-      */
  511:     public boolean isOverlappedBy(final Range<T> otherRange) {
  512-         if (otherRange == null) {
  513-             return false;
  514-         }
  515-         return otherRange.contains(minimum)
  516-             || otherRange.contains(maximum)
  517-             || contains(otherRange.minimum);
  518-     }
  519-
```

</details>


### `grep`

**assert(NullPointer|IllegalArgument)Exception**

`"assert(NullPointer|IllegalArgument)Exception" (src/test/java/org/apache/commons/lang3/LangAssertions.java)`

```
/workspace/src/test/java/org/apache/commons/lang3/LangAssertions.java:43:    public static IllegalArgumentException assertIllegalArgumentException(final Executable executable) {
/workspace/src/test/java/org/apache/commons/lang3/LangAssertions.java:61:    public static IllegalArgumentException assertIllegalArgumentException(final Executable executable, final String message) {
/workspace/src/test/java/org/apache/commons/lang3/LangAssertions.java:113:    public static NullPointerException assertNullPointerException(final Executable executable) {
/workspace/src/test/java/org/apache/commons/lang3/LangAssertions.java:131:    public static NullPointerException assertNullPointerException(final Executable executable, final String message) {
```


### Copilot

Overall: `pom.xml` is at 3.18.0, and the newest `@since` tag in `Range` is 3.13.0. `RangeTest` uses JUnit 5. There is no 3.19.0 section in `changes.xml` yet.

## Range (`src/main/java/org/apache/commons/lang3/Range.java`)

**Class**
- Declared at line 32 as `public class Range<T> implements Serializable`, with `@since 3.0`.
- Class Javadoc is `<p>…</p>` paragraphs, `@param <T> The type of range values.`, and the marker `#ThreadSafe# if the objects and comparator are thread-safe.`

**Fields (lines 189–209)**
- `private final Comparator<T> comparator`
- `private final T maximum`
- `private final T minimum`
- `private transient int hashCode` (cached)
- `private transient String toString` (cached)
- `private static final long serialVersionUID = 1L`
- A private enum `ComparableComparator` (`INSTANCE`) is the natural-order comparator.

**Constructor (lines 221–236)**
- It is package-private: `Range(final T element1, final T element2, final Comparator<T> comp)`.
- Javadoc: "Creates an instance." with `@param element1 the first element, not null`, `@param comp the comparator to be used, null for natural ordering`, and `@throws NullPointerException when element1 is null.` (same for element2).
- It calls `Objects.requireNonNull(element1, "element1")` and likewise for `element2`.
- A null `comp` becomes `ComparableComparator.INSTANCE`.
- It stores the smaller element as `minimum` and the larger as `maximum`, so argument order doesn't matter: `if (this.comparator.compare(element1, element2) < 1)`.

**Factories**
- `between(...)` (lines 79 and 103) is `@Deprecated`, with no `@since`.
- `is(...)` (lines 120 and 138) has no `@since`.
- `of(T, T)` (line 159) and `of(T, T, Comparator<T>)` (line 182) are `@since 3.13.0`. These are the latest `@since` tags in the file.
- New instances are created with `of(min, max, getComparator())`.

**`elementCompareTo` (lines 269–289)**
- Javadoc:
  - Summary: "Checks where the specified element occurs relative to this range."
  - A `\<p>` paragraph says the API mirrors Comparable: `-1` if the element is before the range, `0` if contained, `1` if after.
  - Tags: `@param element the element to check for, not null`, `@return -1, 0 or +1 depending on the element's location relative to the range`, and `@throws NullPointerException if {@code element} is {@code null}`.
  - There is no `@since`.
- Code:
  - It starts with the comment `// Comparable API says throw NPE on null`, then `Objects.requireNonNull(element, "element");`.
  - `if (isAfter(element)) return -1; if (isBefore(element)) return 1; return 0;`
  - So the sign is inverted: an element below the range returns -1.

**`fit` (lines 316–345)**
- Javadoc:
  - Summary: "Fits the given element into this range by returning the given element or, if out of bounds, the range minimum if below, or the range maximum if above."
  - A `\<pre>{@code … }\</pre>` example block follows, using `Range.between(16, 64)` and lines like `range.fit(-9) -->  16`.
  - Tags: `@param element the element to check for, not null`, `@return …`, `@throws NullPointerException if {@code element} is {@code null}`, and `@since 3.10`.
- Code: the same null-check comment and `requireNonNull` as above. `isAfter` returns `minimum`, `isBefore` returns `maximum`, otherwise it returns `element`.

**`intersectionWith` (lines 396–414)**
- Javadoc is terse, with no `<p>` blocks:
  ```
  Calculate the intersection of {@code this} and an overlapping Range.
  @param other overlapping Range
  @return range representing the intersection of {@code this} and {@code other} ({@code this} if equal)
  @throws IllegalArgumentException if {@code other} does not overlap {@code this}
  @since 3.0.1
  ```
- Code:
  - If `!this.isOverlappedBy(other)`, it throws `new IllegalArgumentException(String.format("Cannot calculate intersection with non-overlapping range %s", other))`.
  - Because `isOverlappedBy(null)` returns false, a null `other` also gives an `IllegalArgumentException`, not an NPE.
  - If `this.equals(other)`, it returns `this`.
  - It takes `min`/`max` using `getComparator().compare(...)` and returns `of(min, max, getComparator())`.

**Null-handling and comparator conventions across the class**
- Query methods return false for null and document it as `@param x the element to check for, null returns false`. `contains`, `containsRange`, `isOverlappedBy`, `isAfter` and similar methods work this way.
- Methods that must compare throw an NPE through `Objects.requireNonNull(x, "x")`, as in `elementCompareTo` and `fit`.
- Comparisons always go through the `comparator` field, or `getComparator()` in `intersectionWith`.
- Several methods say "This method may fail if the ranges have two different comparators or element types" and use `@throws RuntimeException if ranges cannot be compared`.
- Javadoc uses double spaces after the param name (`@param otherRange  the range to check`) in several places.
- Code style: `final` parameters and locals, and 4-space indentation.

## Version

- `pom.xml` line 29: `<version>3.18.0</version>`. This is not a SNAPSHOT.
- `pom.xml` line 136: `<commons.release.version>3.18.0</commons.release.version>`.
- The parent is `commons-parent` 85.
- The top release in `changes.xml` is also 3.18.0 (dated 2025-07-06), and it still collects new `add` entries. If this is the in-progress release, a new feature would be `@since 3.18.0`. If 3.18.0 has already shipped, it would be `@since 3.19.0`. Confirm with the maintainers, because the repo doesn't make this clear.

## RangeTest (`src/test/java/org/apache/commons/lang3/RangeTest.java`)

**Framework and assertions**
- It uses JUnit Jupiter 5 (`org.junit.jupiter.api.Test` and `BeforeEach`, pom dependency 5.6.0).
- The class is `class RangeTest extends AbstractLangTest`, package-private, with `@SuppressWarnings("boxing")`. Test methods are package-private `void testXxx()` with `@Test`.
- Assertions are static imports from `org.junit.jupiter.api.Assertions`: `assertEquals`, `assertFalse`, `assertNotEquals`, `assertNotNull`, `assertSame`, `assertTrue`.
- Exception checks use `LangAssertions.assertNullPointerException(() -> …)` and `assertIllegalArgumentException(() -> …)` (`LangAssertions.java` lines 43 and 113), not `assertThrows`.

**Helper fields (lines 53–59)**
- `Range<Byte> byteRange`, `byteRange2`, `byteRange3`
- `Range<Double> doubleRange`
- `Range<Float> floatRange`
- `Range<Integer> intRange`
- `Range<Long> longRange`

**`setUp` (`@BeforeEach`, line 61)**
- `byteRange = Range.of((byte) 0, (byte) 5)`, and `byteRange2` is the same.
- `byteRange3 = Range.of((byte) 0, (byte) 10)`.
- `intRange = Range.of(10, 20)`, `longRange = Range.of(10L, 20L)`.
- `floatRange` and `doubleRange` are both 10 to 20.

**Nested helper classes (lines 40–52)**
- `AbstractComparable`, `DerivedComparableA` and `DerivedComparableB`.

**Existing tests for the methods in question**
- `testElementCompareTo` (line 178): `assertNullPointerException(() -> intRange.elementCompareTo(null))`, then `assertEquals` for 5 → -1, 10, 15 and 20 → 0, and 25 → 1.
- `testFit` (line 202) and `testFitNull` (line 211): `testFit` checks the min and max edges, `Integer.MIN_VALUE` and `Integer.MAX_VALUE`, and 15. `testFitNull` expects an NPE.
- `testIntersectionWith` (line 243): uses `assertSame(x, x.intersectionWith(x))` for each of the int, byte, long, float and double ranges. It also checks `assertEquals(Range.between(10, 15), intRange.intersectionWith(Range.between(5, 15)))`.
- `testIntersectionWithNonOverlapping` (line 254): `Range.between(0, 9)` gives an `IllegalArgumentException`.
- `testIntersectionWithNull` (line 259): null gives an `IllegalArgumentException`.
- Tests for other methods use `testBetweenWithCompare` (a custom Comparator example, line 73), `testContainsRange`, `testIsAfterRange`, `testIsBeforeRange`, `testRangeOfChars` and similar.
- The tests have no Javadoc. Failure messages appear only in older tests, such as `assertTrue(rb.contains(10), "should contain 10")`.

## changes.xml convention

- The file is `src/changes/changes.xml`. It feeds the maven-changes-plugin release notes (`release-notes.vm` is in the same directory). Its header says "Add items when you fix a bug or add a feature" and "The \<action> type attribute can be add,update,fix,remove."
- The top `<release version="3.18.0" date="2025-07-06" …>` is subdivided by comments in the order `<!-- FIX -->`, `<!-- ADD -->`, `<!-- UPDATE -->`.
- The `ADD` section (lines 112–155) is where new features go. Append the new `<action>` at the end of that block, just before `<!-- UPDATE -->` at line 156.
- Entry format:
  ```xml
  \<action                   type="add" dev="ggregory" due-to="Gary Gregory">Add Range.xxx(...).\</action>
  ```
  - `type="add"` is padded so the attributes line up.
  - Add `issue="LANG-NNNN"` when there is a JIRA ticket, e.g. `\<action issue="LANG-1479" type="add" dev="ggregory">Add Range.fit(T) to fit a value into a range.\</action>` in 3.10 at line 705.
  - `due-to` takes the contributors, and a PR number may be appended, such as `#1386`.
  - Text follows the pattern "Add Class.method(ParamTypes).", and generics are XML-escaped (`&lt;` and `&gt;`).
- Existing Range-related add entries: "Add Range.INTEGER." (3.12.0), "Add NumberRange, DoubleRange, IntegerRange, LongRange." (3.13.0), and "Add IntegerRange.toIntStream()." and "Add LongRange.toLongStream()." (3.18.0).
- I didn't check for any other change-log files, such as `RELEASE-NOTES.txt`, which is generated.


---

<sub>54s</sub>

### task (Completed)

### `grep`

**intersectionWith|^import|public static .\* of\\(|getComparator\\(\\)|@since**

`"intersectionWith|^import|public static .* of\(|getComparator\(\)|@since" (src/main/java/org/apache/commons/lang3/Range.java)`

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


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 385-430)`

<details>
<summary>43 lines</summary>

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
```

</details>


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/Range.java updated with changes.
```


### `bash`

**Compile project offline**

`$ cd /workspace && mvn -q -o compile 2>&1 | tail -20`

<details>
<summary>8 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
<shellId: 1 completed with exit code 0>
```

</details>


### `bash`

**Compile skipping RAT; check status**

`$ cd /workspace && grep -E "^ ?!" target/rat.txt | head; mvn -q -o compile -Drat.skip=true 2>&1 | tail -20; git status --short`

<details>
<summary>8 lines</summary>

```
 !????? .github/agents/tester.agent.md
 !????? .github/agents/reviewer.agent.md
 !????? .github/agents/implementer.agent.md
 !????? .github/agents/explorer.agent.md
 !????? .github/agents/orchestrator.agent.md
 M src/main/java/org/apache/commons/lang3/Range.java
 M src/test/java/org/apache/commons/lang3/RangeTest.java
<shellId: 2 completed with exit code 0>
```

</details>


### Copilot

I added `Range.span(final Range<T> other)` to `Range.java`, directly after `intersectionWith`. `mvn -q -o compile` fails on the RAT license check, so I compiled with `-Drat.skip=true`, which succeeds.

**What `span` does**
- `Objects.requireNonNull(other, "other")` is the first statement, so a null argument throws `NullPointerException`.
- If `containsRange(other)` is true, it returns `this`, the same instance.
- Otherwise it takes the smaller minimum and the larger maximum using `getComparator()` and returns `of(min, max, getComparator())`.
- The Javadoc follows your brief and has a short `<pre>{@code}</pre>` example. It says the result uses this range's comparator.

**RAT failure**
The check reports five unapproved-license files under `.github/agents/*.agent.md` (tester, reviewer, implementer, explorer, orchestrator). I didn't touch them.

**Tests**
`git status` shows `src/test/java/org/apache/commons/lang3/RangeTest.java` as modified. I did not edit it, so the change was already there before I started.

Nothing in the brief was ambiguous.


---

<sub>54s</sub>

### task (Completed)

### `bash`

**Check Range for span and view test file**

`$ cd /workspace && grep -n "span" src/main/java/org/apache/commons/lang3/Range.java; grep -n "assertNullPointerException\|^import\|intRange\b" src/test/java/org/apache/commons/lang3/RangeTest.java | head -50; tail -30 src/test/java/org/apache/commons/lang3/RangeTest.java`

<details>
<summary>76 lines</summary>

```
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
58:    private Range<Integer> intRange;
67:        intRange = Range.of(10, 20);
103:        assertNullPointerException(() -> Range.between(null, null, lengthComp));
136:        assertFalse(intRange.contains(null));
138:        assertFalse(intRange.contains(5));
139:        assertTrue(intRange.contains(10));
140:        assertTrue(intRange.contains(15));
141:        assertTrue(intRange.contains(20));
142:        assertFalse(intRange.contains(25));
149:        assertFalse(intRange.containsRange(null));
152:        assertTrue(intRange.containsRange(Range.between(12, 18)));
155:        assertFalse(intRange.containsRange(Range.between(32, 45)));
156:        assertFalse(intRange.containsRange(Range.between(2, 8)));
159:        assertTrue(intRange.containsRange(Range.between(10, 20)));
162:        assertFalse(intRange.containsRange(Range.between(9, 14)));
163:        assertFalse(intRange.containsRange(Range.between(16, 21)));
166:        assertTrue(intRange.containsRange(Range.between(10, 19)));
167:        assertFalse(intRange.containsRange(Range.between(10, 21)));
170:        assertTrue(intRange.containsRange(Range.between(11, 20)));
171:        assertFalse(intRange.containsRange(Range.between(9, 20)));
174:        assertFalse(intRange.containsRange(Range.between(-11, -18)));
179:        assertNullPointerException(() -> intRange.elementCompareTo(null));
181:        assertEquals(-1, intRange.elementCompareTo(5));
182:        assertEquals(0, intRange.elementCompareTo(10));
183:        assertEquals(0, intRange.elementCompareTo(15));
184:        assertEquals(0, intRange.elementCompareTo(20));
185:        assertEquals(1, intRange.elementCompareTo(25));
203:        assertEquals(intRange.getMinimum(), intRange.fit(Integer.MIN_VALUE));
204:        assertEquals(intRange.getMinimum(), intRange.fit(intRange.getMinimum()));
205:        assertEquals(intRange.getMaximum(), intRange.fit(Integer.MAX_VALUE));
206:        assertEquals(intRange.getMaximum(), intRange.fit(intRange.getMaximum()));
207:        assertEquals(15, intRange.fit(15));
212:        assertNullPointerException(() -> {
213:            intRange.fit(null);
219:        assertEquals(20, (int) intRange.getMaximum());
227:        assertEquals(10, (int) intRange.getMinimum());
238:        assertEquals(intRange.hashCode(), intRange.hashCode());
239:        assertTrue(intRange.hashCode() != 0);
244:        assertSame(intRange, intRange.intersectionWith(intRange));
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
<shellId: 0 completed with exit code 0>
```

</details>


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java updated with changes.
```


### `bash`

**Wait for span to appear in Range.java**

`$ cd /workspace && for i in $(seq 1 20); do grep -q "span(" src/main/java/org/apache/commons/lang3/Range.java && break; sleep 15; done; grep -n "span" src/main/java/org/apache/commons/lang3/Range.java`

```
424:     * Range.of(1, 3).span(Range.of(5, 8)) = Range.of(1, 8)
432:    public Range<T> span(final Range<T> other) {
<shellId: 3 completed with exit code 0>
```


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Range.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Range.java (lines 410-455)`

<details>
<summary>43 lines</summary>

```
        }
        final T min = getComparator().compare(minimum, other.minimum) < 0 ? other.minimum : minimum;
        final T max = getComparator().compare(maximum, other.maximum) < 0 ? maximum : other.maximum;
        return of(min, max, getComparator());
    }

    /**
     * Calculates the smallest range that contains both {@code this} range and the specified range.
     *
     * <p>
     * The ranges need not overlap. The result uses this range's comparator.
     * </p>
     *
     * <pre>{@code
     * Range.of(1, 3).span(Range.of(5, 8)) = Range.of(1, 8)
     * }</pre>
     *
     * @param other the other range, not null
     * @return a range that contains both this range and the other range
     * @throws NullPointerException if {@code other} is {@code null}
     * @since 3.19.0
     */
    public Range<T> span(final Range<T> other) {
        Objects.requireNonNull(other, "other");
        if (containsRange(other)) {
            return this;
        }
        final T min = getComparator().compare(minimum, other.minimum) < 0 ? minimum : other.minimum;
        final T max = getComparator().compare(maximum, other.maximum) < 0 ? other.maximum : maximum;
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
```

</details>


### `bash`

**Run RangeTest**

`$ cd /workspace && mvn -q -Dtest=RangeTest test 2>&1 | tail -40`

<details>
<summary>8 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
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

**Inspect RAT failure causes**

`$ cd /workspace && grep -n "^ *!\??????\|Unapproved\|^  [!?]" target/rat.txt | head; git status --short`

<details>
<summary>8 lines</summary>

```
49: !????? .github/agents/tester.agent.md
50: !????? .github/agents/reviewer.agent.md
51: !????? .github/agents/implementer.agent.md
52: !????? .github/agents/explorer.agent.md
53: !????? .github/agents/orchestrator.agent.md
 M src/main/java/org/apache/commons/lang3/Range.java
 M src/test/java/org/apache/commons/lang3/RangeTest.java
<shellId: 5 completed with exit code 0>
```

</details>


### Copilot

The RAT license check fails on files that aren't mine (`.github/agents/*.md`). I'll skip that check for this run.

### `bash`

**Run RangeTest skipping RAT**

`$ cd /workspace && mvn -q -Dtest=RangeTest -Drat.skip=true test 2>&1 | tail -40; grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.RangeTest.xml | head -2`

```
<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report.xsd" version="3.0.2" name="org.apache.commons.lang3.RangeTest" time="0.179" tests="38" errors="0" skipped="0" failures="0">
<shellId: 6 completed with exit code 0>
```


### Copilot

I added 10 `testSpan...` tests to `RangeTest.java`, and `RangeTest` passes: 38 run, 0 failures, 0 errors, 0 skipped. That count comes from the surefire report, since `-q` printed nothing.

**Command:** `mvn -q -Dtest=RangeTest test` failed before any test ran. The `rat-check` plugin reported 5 unapproved-license files, all `.github/agents/*.md`, which I didn't create. I re-ran it as `mvn -q -Dtest=RangeTest -Drat.skip=true test` (online, no `-o` needed), and that run passed.

**Tests added**, placed between `testSerializing` and `testToString`:
- `testSpanOverlapping`: `[10..20]` span `[15..30]` gives 10..30, and span `[0..15]` gives 0..20.
- `testSpanDisjoint`: span `[30..40]` gives 10..40, and span `[-10..0]` gives -10..20. It also checks that the gap values 25 and 5 fall inside the result.
- `testSpanOtherOnBothSides`: span `[0..30]` gives 0..30.
- `testSpanContainingReturnsThis`: `assertSame` for `[12..18]`, `[10..15]` and `[15..20]`.
- `testSpanContainedByOther`: this range inside `[0..30]` returns a range equal to `[0..30]`. The spec only requires `assertSame` for the case where this contains other, so I did not assert identity here.
- `testSpanEqualRanges`: `assertSame` for both `intRange` itself and an equal `Range.of(10, 20)`.
- `testSpanNull`: `assertNullPointerException`.
- `testSpanDoesNotModifyOperands`: neither range changes after the call.
- `testSpanUsesThisComparator`: this is `Range.of(20, 10, Comparator.reverseOrder())`. Overlapping gives min 20 and max 3, a disjoint range on each side gives 20..5 and 40..10, and a contained range returns the same instance. `getComparator()` is `assertSame` to the reverse comparator each time.
- `testSpanResultComparatorIsThisComparator`: the result keeps this range's comparator for both a reverse-order and a natural-order range.

In the comparator tests, `other` also uses the reverse comparator. I did this to keep the expected values unambiguous. A test where `other` uses a different comparator than this range isn't covered.

I didn't edit `Range.java`, which already contained `span` when I ran the tests.


---

<sub>2m 0s</sub>

### task (Completed)

### `bash`

**Show diff**

`$ cd /workspace && git --no-pager status --short && git --no-pager diff -- . ':!.github'`

<details>
<summary>157 lines</summary>

```diff
 M src/main/java/org/apache/commons/lang3/Range.java
 M src/test/java/org/apache/commons/lang3/RangeTest.java
diff --git a/src/main/java/org/apache/commons/lang3/Range.java b/src/main/java/org/apache/commons/lang3/Range.java
index ab5c2c5..d10b0d4 100644
--- a/src/main/java/org/apache/commons/lang3/Range.java
+++ b/src/main/java/org/apache/commons/lang3/Range.java
@@ -413,6 +413,32 @@ public Range<T> intersectionWith(final Range<T> other) {
         return of(min, max, getComparator());
     }
 
+    /**
+     * Calculates the smallest range that contains both {@code this} range and the specified range.
+     *
+     * <p>
+     * The ranges need not overlap. The result uses this range's comparator.
+     * </p>
+     *
+     * <pre>{@code
+     * Range.of(1, 3).span(Range.of(5, 8)) = Range.of(1, 8)
+     * }</pre>
+     *
+     * @param other the other range, not null
+     * @return a range that contains both this range and the other range
+     * @throws NullPointerException if {@code other} is {@code null}
+     * @since 3.19.0
+     */
+    public Range<T> span(final Range<T> other) {
+        Objects.requireNonNull(other, "other");
+        if (containsRange(other)) {
+            return this;
+        }
+        final T min = getComparator().compare(minimum, other.minimum) < 0 ? minimum : other.minimum;
+        final T max = getComparator().compare(maximum, other.maximum) < 0 ? other.maximum : maximum;
+        return of(min, max, getComparator());
+    }
+
     /**
      * Checks whether this range is after the specified element.
      *
diff --git a/src/test/java/org/apache/commons/lang3/RangeTest.java b/src/test/java/org/apache/commons/lang3/RangeTest.java
index 167dfdf..0d6cb8a 100644
--- a/src/test/java/org/apache/commons/lang3/RangeTest.java
+++ b/src/test/java/org/apache/commons/lang3/RangeTest.java
@@ -430,6 +430,114 @@ void testSerializing() {
         SerializationUtils.clone(intRange);
     }
 
+    @Test
+    void testSpanOverlapping() {
+        final Range<Integer> span = intRange.span(Range.of(15, 30));
+        assertEquals(10, (int) span.getMinimum());
+        assertEquals(30, (int) span.getMaximum());
+        final Range<Integer> span2 = intRange.span(Range.of(0, 15));
+        assertEquals(0, (int) span2.getMinimum());
+        assertEquals(20, (int) span2.getMaximum());
+    }
+
+    @Test
+    void testSpanDisjoint() {
+        // other entirely above
+        final Range<Integer> above = intRange.span(Range.of(30, 40));
+        assertEquals(10, (int) above.getMinimum());
+        assertEquals(40, (int) above.getMaximum());
+        // other entirely below, symmetric
+        final Range<Integer> below = intRange.span(Range.of(-10, 0));
+        assertEquals(-10, (int) below.getMinimum());
+        assertEquals(20, (int) below.getMaximum());
+        // gap is included on both sides
+        assertTrue(above.contains(25));
+        assertTrue(below.contains(5));
+    }
+
+    @Test
+    void testSpanOtherOnBothSides() {
+        final Range<Integer> span = intRange.span(Range.of(0, 30));
+        assertEquals(0, (int) span.getMinimum());
+        assertEquals(30, (int) span.getMaximum());
+    }
+
+    @Test
+    void testSpanContainingReturnsThis() {
+        assertSame(intRange, intRange.span(Range.of(12, 18)));
+        assertSame(intRange, intRange.span(Range.of(10, 15)));
+        assertSame(intRange, intRange.span(Range.of(15, 20)));
+    }
+
+    @Test
+    void testSpanContainedByOther() {
+        final Range<Integer> other = Range.of(0, 30);
+        final Range<Integer> span = intRange.span(other);
+        assertEquals(0, (int) span.getMinimum());
+        assertEquals(30, (int) span.getMaximum());
+        assertEquals(other, span);
+    }
+
+    @Test
+    void testSpanEqualRanges() {
+        assertSame(intRange, intRange.span(intRange));
+        assertSame(intRange, intRange.span(Range.of(10, 20)));
+    }
+
+    @Test
+    void testSpanNull() {
+        assertNullPointerException(() -> intRange.span(null));
+    }
+
+    @Test
+    void testSpanDoesNotModifyOperands() {
+        final Range<Integer> other = Range.of(30, 40);
+        intRange.span(other);
+        assertEquals(Range.of(10, 20), intRange);
+        assertEquals(Range.of(30, 40), other);
+    }
+
+    @Test
+    void testSpanUsesThisComparator() {
+        final Comparator<Integer> reverse = Comparator.reverseOrder();
+        // Under reverse order, 20 is the "minimum" and 10 is the "maximum".
+        final Range<Integer> reverseRange = Range.of(20, 10, reverse);
+        assertEquals(20, (int) reverseRange.getMinimum());
+        assertEquals(10, (int) reverseRange.getMaximum());
+
+        // overlapping
+        final Range<Integer> overlapping = reverseRange.span(Range.of(15, 3, reverse));
+        assertSame(reverse, overlapping.getComparator());
+        assertEquals(20, (int) overlapping.getMinimum());
+        assertEquals(3, (int) overlapping.getMaximum());
+
+        // disjoint "above" in reverse order (numerically lower)
+        final Range<Integer> disjointLow = reverseRange.span(Range.of(8, 5, reverse));
+        assertSame(reverse, disjointLow.getComparator());
+        assertEquals(20, (int) disjointLow.getMinimum());
+        assertEquals(5, (int) disjointLow.getMaximum());
+
+        // disjoint on the other side (numerically higher)
+        final Range<Integer> disjointHigh = reverseRange.span(Range.of(40, 30, reverse));
+        assertSame(reverse, disjointHigh.getComparator());
+        assertEquals(40, (int) disjointHigh.getMinimum());
+        assertEquals(10, (int) disjointHigh.getMaximum());
+
+        // containing returns this
+        assertSame(reverseRange, reverseRange.span(Range.of(15, 12, reverse)));
+    }
+
+    @Test
+    void testSpanResultComparatorIsThisComparator() {
+        final Comparator<Integer> reverse = Comparator.reverseOrder();
+        final Range<Integer> reverseRange = Range.of(20, 10, reverse);
+        final Range<Integer> span = reverseRange.span(Range.of(40, 30, reverse));
+        assertSame(reverseRange.getComparator(), span.getComparator());
+        // result of natural-order range keeps natural comparator
+        final Range<Integer> natural = intRange.span(Range.of(30, 40));
+        assertSame(intRange.getComparator(), natural.getComparator());
+    }
+
     @Test
     void testToString() {
         assertNotNull(byteRange.toString());
<shellId: 7 completed with exit code 0>
```

</details>


### `bash`

**Check imports, run tests**

`$ cd /workspace && grep -n "^import" src/main/java/org/apache/commons/lang3/Range.java | head -20; grep -n "import.*assertSame\|import.*Comparator\|assertNullPointerException" src/test/java/org/apache/commons/lang3/RangeTest.java | head -5; (mvn -o -q test -Dtest=RangeTest -Drat.skip -Dcheckstyle.skip -Dspotbugs.skip -Dpmd.skip -Djapicmp.skip 2>&1 | tail -20); grep -n "since 3.1[89]" src/main/java/org/apache/commons/lang3/*.java | head -3; grep -n "<version>" pom.xml | head -3`

<details>
<summary>15 lines</summary>

```
19:import java.io.Serializable;
20:import java.util.Comparator;
21:import java.util.Objects;
21:import static org.apache.commons.lang3.LangAssertions.assertNullPointerException;
26:import static org.junit.jupiter.api.Assertions.assertSame;
29:import java.util.Comparator;
103:        assertNullPointerException(() -> Range.between(null, null, lengthComp));
179:        assertNullPointerException(() -> intRange.elementCompareTo(null));
src/main/java/org/apache/commons/lang3/ArrayFill.java:39:     * @since 3.18.0
src/main/java/org/apache/commons/lang3/ArrayFill.java:168:     * @since 3.18.0
src/main/java/org/apache/commons/lang3/ArrayUtils.java:1753:     * @since 3.18.0
25:    <version>85</version>
29:  <version>3.18.0</version>
74:      <version>5.6.0</version>
<shellId: 8 completed with exit code 0>
```

</details>


### `bash`

**Check version and test results**

`$ cd /workspace && sed -n 27,32p pom.xml; grep -rn "3.19.0" src/main/java | head -3; ls target/surefire-reports 2>/dev/null | grep RangeTest; grep -h "Tests run" target/surefire-reports/*RangeTest.txt`

<details>
<summary>11 lines</summary>

```
  <modelVersion>4.0.0</modelVersion>
  <artifactId>commons-lang3</artifactId>
  <version>3.18.0</version>
  <name>Apache Commons Lang</name>
  <inceptionYear>2001</inceptionYear>
  <description>
src/main/java/org/apache/commons/lang3/Range.java:430:     * @since 3.19.0
org.apache.commons.lang3.RangeTest.txt
TEST-org.apache.commons.lang3.RangeTest.xml
Tests run: 38, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.403 s -- in org.apache.commons.lang3.RangeTest
<shellId: 9 completed with exit code 0>
```

</details>


### Copilot

I found no correctness or contract problems in `git diff`, only minor test redundancy and Javadoc points. `RangeTest` passes (38 tests, 0 failures) when run offline with Maven.

**Implementation (`Range.java`, `span`, lines ~416–440)**
- **Null handling:** `Objects.requireNonNull(other, "other")` runs first, so a null argument throws `NullPointerException` as required.
- **Containment:** `containsRange(other)` returns `this` (the same instance) when this range already contains `other`, and equal ranges take that path too.
- **Min and max:** the minimum and maximum are picked with this range's comparator. `of(min, max, getComparator())` builds the result, so it uses this range's comparator, including with reverse-order comparators.
- **Javadoc:** it has `@param`, `@return`, `@throws NullPointerException` and `@since 3.19.0`. The `pom.xml` version is 3.18.0, so 3.19.0 is the next release. I found no inconsistency.

**Minor issues (low severity, optional)**
1. **Redundant test (`RangeTest.java`, ~lines 533–541):** `testSpanResultComparatorIsThisComparator` duplicates the `assertSame(reverse, …getComparator())` checks already in `testSpanUsesThisComparator`. The only new assertion is the natural-order comparator check. Fold that into `testSpanDisjoint`, or delete the test.
2. **Overlapping tests:**
   - `testSpanEqualRanges` is largely covered by `testSpanContainingReturnsThis`. The `Range.of(10, 15)` and `Range.of(15, 20)` cases already cover the boundary-equal case, and only `span(intRange)` (same reference) is unique.
   - `testSpanContainedByOther` and `testSpanOtherOnBothSides` assert nearly the same thing (other `[0,30]` vs. `[0,30]`). The first additionally checks `assertEquals(other, span)`.
   - `testSpanDoesNotModifyOperands` is low-value because `Range` is immutable.
   - Merging a few of these would keep the suite concise and in the style of `RangeTest`.
3. **Mixed comparators (not tested or documented):** if `other` has a different comparator, the result silently uses this range's comparator. That matches the spec, but a one-line Javadoc note or a test would make it explicit. Ranges are normally compared with the same comparator.


---

<sub>2m 28s</sub>

### task (Completed)

### `grep`

**testSpan**

`"testSpan" (src/test/java/org/apache/commons/lang3/RangeTest.java)`

<details>
<summary>10 matches</summary>

```
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:434:    void testSpanOverlapping() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:444:    void testSpanDisjoint() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:459:    void testSpanOtherOnBothSides() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:466:    void testSpanContainingReturnsThis() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:473:    void testSpanContainedByOther() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:482:    void testSpanEqualRanges() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:488:    void testSpanNull() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:493:    void testSpanDoesNotModifyOperands() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:501:    void testSpanUsesThisComparator() {
/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java:531:    void testSpanResultComparatorIsThisComparator() {
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/RangeTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/RangeTest.java (lines 425-550)`

<details>
<summary>108 lines</summary>

```
        assertFalse(chars.contains('B'));
    }

    @Test
    void testSerializing() {
        SerializationUtils.clone(intRange);
    }

    @Test
    void testSpanOverlapping() {
        final Range<Integer> span = intRange.span(Range.of(15, 30));
        assertEquals(10, (int) span.getMinimum());
        assertEquals(30, (int) span.getMaximum());
        final Range<Integer> span2 = intRange.span(Range.of(0, 15));
        assertEquals(0, (int) span2.getMinimum());
        assertEquals(20, (int) span2.getMaximum());
    }

    @Test
    void testSpanDisjoint() {
        // other entirely above
        final Range<Integer> above = intRange.span(Range.of(30, 40));
        assertEquals(10, (int) above.getMinimum());
        assertEquals(40, (int) above.getMaximum());
        // other entirely below, symmetric
        final Range<Integer> below = intRange.span(Range.of(-10, 0));
        assertEquals(-10, (int) below.getMinimum());
        assertEquals(20, (int) below.getMaximum());
        // gap is included on both sides
        assertTrue(above.contains(25));
        assertTrue(below.contains(5));
    }

    @Test
    void testSpanOtherOnBothSides() {
        final Range<Integer> span = intRange.span(Range.of(0, 30));
        assertEquals(0, (int) span.getMinimum());
        assertEquals(30, (int) span.getMaximum());
    }

    @Test
    void testSpanContainingReturnsThis() {
        assertSame(intRange, intRange.span(Range.of(12, 18)));
        assertSame(intRange, intRange.span(Range.of(10, 15)));
        assertSame(intRange, intRange.span(Range.of(15, 20)));
    }

    @Test
    void testSpanContainedByOther() {
        final Range<Integer> other = Range.of(0, 30);
        final Range<Integer> span = intRange.span(other);
        assertEquals(0, (int) span.getMinimum());
        assertEquals(30, (int) span.getMaximum());
        assertEquals(other, span);
    }

    @Test
    void testSpanEqualRanges() {
        assertSame(intRange, intRange.span(intRange));
        assertSame(intRange, intRange.span(Range.of(10, 20)));
    }

    @Test
    void testSpanNull() {
        assertNullPointerException(() -> intRange.span(null));
    }

    @Test
    void testSpanDoesNotModifyOperands() {
        final Range<Integer> other = Range.of(30, 40);
        intRange.span(other);
        assertEquals(Range.of(10, 20), intRange);
        assertEquals(Range.of(30, 40), other);
    }

    @Test
    void testSpanUsesThisComparator() {
        final Comparator<Integer> reverse = Comparator.reverseOrder();
        // Under reverse order, 20 is the "minimum" and 10 is the "maximum".
        final Range<Integer> reverseRange = Range.of(20, 10, reverse);
        assertEquals(20, (int) reverseRange.getMinimum());
        assertEquals(10, (int) reverseRange.getMaximum());

        // overlapping
        final Range<Integer> overlapping = reverseRange.span(Range.of(15, 3, reverse));
        assertSame(reverse, overlapping.getComparator());
        assertEquals(20, (int) overlapping.getMinimum());
        assertEquals(3, (int) overlapping.getMaximum());

        // disjoint "above" in reverse order (numerically lower)
        final Range<Integer> disjointLow = reverseRange.span(Range.of(8, 5, reverse));
        assertSame(reverse, disjointLow.getComparator());
        assertEquals(20, (int) disjointLow.getMinimum());
        assertEquals(5, (int) disjointLow.getMaximum());

        // disjoint on the other side (numerically higher)
        final Range<Integer> disjointHigh = reverseRange.span(Range.of(40, 30, reverse));
        assertSame(reverse, disjointHigh.getComparator());
        assertEquals(40, (int) disjointHigh.getMinimum());
        assertEquals(10, (int) disjointHigh.getMaximum());

        // containing returns this
        assertSame(reverseRange, reverseRange.span(Range.of(15, 12, reverse)));
    }

    @Test
    void testSpanResultComparatorIsThisComparator() {
        final Comparator<Integer> reverse = Comparator.reverseOrder();
        final Range<Integer> reverseRange = Range.of(20, 10, reverse);
        final Range<Integer> span = reverseRange.span(Range.of(40, 30, reverse));
        assertSame(reverseRange.getComparator(), span.getComparator());
        // result of natural-order range keeps natural comparator
        final Range<Integer> natural = intRange.span(Range.of(30, 40));
        assertSame(intRange.getComparator(), natural.getComparator());
    }

    @Test
    void testToString() {
        assertNotNull(byteRange.toString());

        final String str = intRange.toString();
        assertEquals("[10..20]", str);
        assertEquals("[-20..-10]", Range.between(-20, -10).toString());
    }

    @Test
```

</details>


### Copilot

The natural-order comparator assertion isn't covered elsewhere, so I'll move it into `testSpanDisjoint`. Then I'll delete the three tests.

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

**Run RangeTest**

`$ cd /workspace && mvn -q -Dtest=RangeTest -Drat.skip=true test 2>&1 | tail -40; ls target/surefire-reports | grep RangeTest`

```
org.apache.commons.lang3.RangeTest.txt
TEST-org.apache.commons.lang3.RangeTest.xml
<shellId: 10 completed with exit code 0>
```


### `bash`

**Show surefire summary**

`$ cd /workspace && cat target/surefire-reports/org.apache.commons.lang3.RangeTest.txt; ls -l --time-style=full-iso target/surefire-reports/org.apache.commons.lang3.RangeTest.txt; date`

<details>
<summary>7 lines</summary>

```
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.RangeTest
-------------------------------------------------------------------------------
Tests run: 35, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.168 s -- in org.apache.commons.lang3.RangeTest
-rw-r--r-- 1 agent agent 319 2026-12-09 21:39:56.697686043 +0000 target/surefire-reports/org.apache.commons.lang3.RangeTest.txt
Wed Dec  9 09:39:59 PM UTC 2026
<shellId: 11 completed with exit code 0>
```

</details>


### Copilot

I deleted the three redundant tests, and `RangeTest` passes: 35 run, 0 failures, 0 errors, 0 skipped.

- **Deleted:** `testSpanDoesNotModifyOperands`, `testSpanOtherOnBothSides` and `testSpanResultComparatorIsThisComparator`.
- **Moved assertion:** `testSpanUsesThisComparator` already covered the reverse-comparator check. The natural-order check was not covered anywhere else, so I moved it into `testSpanDisjoint` as `assertSame(intRange.getComparator(), above.getComparator())`.
- **Command:** `mvn -q -Dtest=RangeTest -Drat.skip=true test` exited with code 0. I took the counts from `target/surefire-reports/org.apache.commons.lang3.RangeTest.txt`, because `-q` prints nothing on success.

I only changed `RangeTest.java`, not any production code.


---

<sub>2m 59s</sub>

### Copilot

I added `Range#span` to `Range.java` and 7 `testSpan…` tests to `RangeTest.java`. `RangeTest` passes with 35 tests and 0 failures. I ran it with `-Drat.skip=true`, because the RAT license check fails on the five `.github/agents/*.md` files, which I didn't touch.

- **Behaviour:** `span` throws `NullPointerException` on null and returns `this` (same instance) when `this` already contains `other`. Otherwise it builds the smallest range over both, using this range's comparator. It has Javadoc with `@since 3.19.0`.
- **Tests:** they cover overlapping, disjoint, containing, equal and null cases, plus a reverse-order comparator case.
- **Review:** a review found no correctness problems. I removed the redundant tests it flagged.
- **Not covered:** the case where `other` has a different comparator than `this`.
- **Not done:** I didn't add a `changes.xml` entry, because `pom.xml` is at 3.18.0 and there is no 3.19.0 section yet.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
