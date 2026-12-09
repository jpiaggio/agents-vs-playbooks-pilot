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
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.Comparator;

import org.junit.jupiter.api.Test;

/** Hidden oracle for task feature-range-span. */
class RangeSpanBenchTest extends AbstractLangTest {

    @Test
    void overlapping() {
        assertEquals(Range.of(1, 9), Range.of(1, 5).span(Range.of(3, 9)));
    }

    @Test
    void disjointCoversGap() {
        final Range<Integer> s = Range.of(1, 2).span(Range.of(5, 6));
        assertEquals(Range.of(1, 6), s);
        assertTrue(s.contains(3));
    }

    @Test
    void containedReturnsSameInstance() {
        final Range<Integer> r = Range.of(1, 10);
        assertSame(r, r.span(Range.of(3, 4)));
        assertSame(r, r.span(r));
    }

    @Test
    void otherContainsThis() {
        assertEquals(Range.of(1, 10), Range.of(3, 4).span(Range.of(1, 10)));
    }

    @Test
    void usesThisComparator() {
        final Comparator<Integer> rev = Comparator.reverseOrder();
        final Range<Integer> s = Range.of(1, 5, rev).span(Range.of(7, 8, rev));
        assertSame(rev, s.getComparator());
        assertEquals(8, s.getMinimum());
        assertEquals(1, s.getMaximum());
        assertTrue(s.contains(6));
        assertFalse(s.contains(9));
    }

    @Test
    void worksForIntegerRange() {
        final Range<Integer> s = IntegerRange.of(1, 2).span(IntegerRange.of(4, 5));
        assertEquals(1, s.getMinimum());
        assertEquals(5, s.getMaximum());
    }

    @Test
    void nullThrowsNpe() {
        assertThrows(NullPointerException.class, () -> Range.of(1, 2).span(null));
    }
}
