## Bug report: `StringUtils.abbreviateMiddle` returns strings shorter than requested

`StringUtils.abbreviateMiddle("abcdef", ".", 4)` returns `"a.f"` (length 3).
The Javadoc says the result should have the requested length (`"ab.f"`). It seems to happen
only for some lengths.

Please fix the bug and make sure the existing test suite passes.
