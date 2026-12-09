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

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotSame;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

import org.junit.jupiter.api.Test;

/** Hidden oracle for task feature-array-chunk. */
class ArrayUtilsChunkBenchTest extends AbstractLangTest {

    @Test
    void objectEvenSplit() {
        final String[][] c = ArrayUtils.chunk(new String[] {"a", "b", "c", "d"}, 2);
        assertArrayEquals(new String[][] {{"a", "b"}, {"c", "d"}}, c);
    }

    @Test
    void objectRemainderAndRuntimeType() {
        final String[][] c = ArrayUtils.chunk(new String[] {"a", "b", "c"}, 2);
        assertEquals(2, c.length);
        assertArrayEquals(new String[] {"c"}, c[1]);
        assertEquals(String[][].class, c.getClass());
    }

    @Test
    void objectSizeLargerThanArray() {
        final Integer[] in = {1, 2};
        final Integer[][] c = ArrayUtils.chunk(in, 10);
        assertEquals(1, c.length);
        assertArrayEquals(in, c[0]);
        assertNotSame(in, c[0]);
    }

    @Test
    void emptyAndNull() {
        assertEquals(0, ArrayUtils.chunk(new String[0], 3).length);
        assertNull(ArrayUtils.chunk((String[]) null, 3));
        assertNull(ArrayUtils.chunk((int[]) null, 3));
        assertNull(ArrayUtils.chunk((long[]) null, 3));
        assertEquals(0, ArrayUtils.chunk(new int[0], 1).length);
    }

    @Test
    void invalidSize() {
        assertThrows(IllegalArgumentException.class, () -> ArrayUtils.chunk(new String[] {"a"}, 0));
        assertThrows(IllegalArgumentException.class, () -> ArrayUtils.chunk(new int[] {1}, -1));
        assertThrows(IllegalArgumentException.class, () -> ArrayUtils.chunk(new long[] {1}, 0));
        assertThrows(IllegalArgumentException.class, () -> ArrayUtils.chunk((int[]) null, 0));
    }

    @Test
    void primitives() {
        assertArrayEquals(new int[][] {{1, 2, 3}, {4, 5}}, ArrayUtils.chunk(new int[] {1, 2, 3, 4, 5}, 3));
        assertArrayEquals(new long[][] {{1L}, {2L}, {3L}}, ArrayUtils.chunk(new long[] {1L, 2L, 3L}, 1));
    }
}
