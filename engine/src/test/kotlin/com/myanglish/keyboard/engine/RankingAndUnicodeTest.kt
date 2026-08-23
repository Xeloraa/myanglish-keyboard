package com.myanglish.keyboard.engine

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class RankingAndUnicodeTest {

    private val engine = MyanglishEngine()

    @Test
    fun variantHeavyRanksBelowCleanerAssembly() {
        val clean = engine.suggest("kyayzupar").first()
        val heavy = engine.suggest("kyaezubar").first()
        assertEquals(DevLexicon.KYAYZUBAR, clean.text)
        assertEquals(clean.text, heavy.text)
        assertTrue(heavy.score < clean.score)
    }

    @Test
    fun chatAbbreviationRanksBelowCanonicalTal() {
        val canonical = engine.suggest("sar tal").first()
        val abbreviated = engine.suggest("sar tl").first()
        assertEquals(canonical.text, abbreviated.text)
        assertTrue(abbreviated.score < canonical.score)
    }

    @Test
    fun myanmarPathsDedupToOneCandidate() {
        val result = engine.suggest("myanmar")
        assertEquals(1, result.size)
        assertEquals(DevLexicon.MYANMAR, result.single().text)
        assertEquals(1.0, result.single().score)
    }

    @Test
    fun eatSyllableHasExpectedCodePoints() {
        val text = engine.suggest("sar").first().text
        assertEquals(DevLexicon.SAR, text)
        assertEquals(3, text.length)
        assertEquals(0x1005, text[0].code)
        assertEquals(0x102C, text[1].code)
        assertEquals(0x1038, text[2].code)
    }

    @Test
    fun goSyllableHasMedialWa() {
        val text = engine.suggest("thwa").first().text
        assertEquals(DevLexicon.THWA, text)
        assertTrue(text.any { it.code == 0x103D })
        assertTrue(MyanmarScript.containsMyanmar(text))
    }

    @Test
    fun greetingRemainsMultiCodePointCluster() {
        val text = engine.suggest("mingalarpar").first().text
        assertEquals(DevLexicon.MINGALARPAR, text)
        assertTrue(text.length > 4)
        assertTrue(text.all { !it.isISOControl() })
        assertEquals(text, Normalizer.normalize(text))
    }

    @Test
    fun mixedWhitespaceDoesNotAlterMyanmar() {
        val spaced = Normalizer.normalize("  mingalar   par  ")
        assertEquals("mingalar par", spaced)
        assertEquals(DevLexicon.MINGALARPAR, engine.suggest(spaced).first().text)
    }
}
