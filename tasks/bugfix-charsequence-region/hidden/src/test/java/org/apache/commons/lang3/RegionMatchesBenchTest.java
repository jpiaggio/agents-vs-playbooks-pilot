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

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.nio.CharBuffer;

import org.junit.jupiter.api.Test;

/** Hidden oracle for task bugfix-charsequence-region. */
class RegionMatchesBenchTest extends AbstractLangTest {

    @Test
    void startsWithLongerPrefixOnBuilder() {
        assertFalse(StringUtils.startsWith(new StringBuilder("abc"), "abcd"));
        assertFalse(StringUtils.startsWithIgnoreCase(new StringBuilder("ab"), "ABC"));
    }

    @Test
    void regionLongerThanSubstring() {
        assertFalse(CharSequenceUtils.regionMatches(new StringBuilder("abcdef"), false, 0, CharBuffer.wrap("ab"), 0, 3));
        assertFalse(CharSequenceUtils.regionMatches(new StringBuilder("abc"), true, 1, "bcd", 0, 3));
    }

    @Test
    void stillMatchesValidRegions() {
        assertTrue(StringUtils.startsWith(new StringBuilder("abcd"), "abc"));
        assertTrue(CharSequenceUtils.regionMatches(new StringBuilder("xABCx"), true, 1, CharBuffer.wrap("abc"), 0, 3));
    }
}
