package com.myanglish.keyboard.engine

import kotlin.test.Test
import kotlin.test.assertEquals

class NormalizerTest {

    @Test
    fun uppercaseMyanglishBecomesLowercase() {
        assertEquals("mingalarpar", Normalizer.normalize("Mingalarpar"))
        assertEquals("kyayzu", Normalizer.normalize("KYAYZU"))
    }

    @Test
    fun surroundingWhitespaceIsRemoved() {
        assertEquals("mingalarpar", Normalizer.normalize("  mingalarpar  "))
        assertEquals("kyayzu", Normalizer.normalize("\tkyayzu\n"))
    }

    @Test
    fun repeatedWhitespaceCollapsesToSingleSpace() {
        assertEquals("mingalar par", Normalizer.normalize("mingalar    par"))
    }

    @Test
    fun punctuationIsPreserved() {
        assertEquals("mingalarpar!", Normalizer.normalize("Mingalarpar!"))
    }

    @Test
    fun burmeseUnicodeIsNotChanged() {
        assertEquals("မင်္ဂလာပါ", Normalizer.normalize("မင်္ဂလာပါ"))
        assertEquals("မင်္ဂလာပါ", Normalizer.normalize("  မင်္ဂလာပါ  "))
    }

    @Test
    fun blankInputBecomesEmpty() {
        assertEquals("", Normalizer.normalize("   "))
        assertEquals("", Normalizer.normalize(""))
    }
}
