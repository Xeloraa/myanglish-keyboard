package com.myanglish.keyboard.engine

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class TransliterationBehaviorTest {

    private val engine = MyanglishEngine()

    @Test
    fun mingalarparIsTopCandidate() {
        val result = engine.suggest("mingalarpar")
        assertEquals(DevLexicon.MINGALARPAR, result.first().text)
        assertEquals(1.0, result.first().score)
    }

    @Test
    fun kyayzuIsTopCandidate() {
        val result = engine.suggest("kyayzu")
        assertEquals(DevLexicon.KYAYZU, result.first().text)
        assertEquals(1.0, result.first().score)
    }

    @Test
    fun naykaunglarIsTopCandidate() {
        val result = engine.suggest("naykaunglar")
        assertEquals(DevLexicon.NAYKAUNGLAR, result.first().text)
        assertEquals(DevLexicon.NAY + DevLexicon.KAUNG + DevLexicon.LAR, result.first().text)
    }

    @Test
    fun myanmarIsTopCandidate() {
        assertEquals(DevLexicon.MYANMAR, engine.suggest("myanmar").first().text)
    }

    @Test
    fun kyayzubarIsTopCandidate() {
        assertEquals(DevLexicon.KYAYZUBAR, engine.suggest("kyayzubar").first().text)
    }

    @Test
    fun kyaezuVariantMapsToThanks() {
        assertTrue("kyaezu" !in FixtureDictionary.entries)
        val result = engine.suggest("kyaezu")
        assertEquals(DevLexicon.KYAYZU, result.first().text)
        assertEquals(MyanglishEngine.SCORE_VARIANT_SEGMENTS, result.first().score)
    }

    @Test
    fun cheyzuVariantMapsToThanks() {
        assertTrue("cheyzu" !in FixtureDictionary.entries)
        assertEquals(DevLexicon.KYAYZU, engine.suggest("cheyzu").first().text)
    }

    @Test
    fun kyayzuparUsesParInsteadOfBar() {
        assertTrue("kyayzupar" !in FixtureDictionary.entries)
        assertEquals(DevLexicon.KYAYZUBAR, engine.suggest("kyayzupar").first().text)
    }

    @Test
    fun mingalarbarUsesBarVariantOfPar() {
        assertTrue("mingalarbar" !in FixtureDictionary.entries)
        val result = engine.suggest("mingalarbar")
        assertEquals(DevLexicon.MINGALARPAR, result.first().text)
        assertEquals(MyanglishEngine.SCORE_VARIANT_SEGMENTS, result.first().score)
    }

    @Test
    fun kyaezubarComposesBothVariantClasses() {
        assertEquals(DevLexicon.KYAYZUBAR, engine.suggest("kyaezubar").first().text)
    }

    @Test
    fun cheyzubarComposesBothVariantClasses() {
        assertEquals(DevLexicon.KYAYZUBAR, engine.suggest("cheyzubar").first().text)
    }

    @Test
    fun variantScoresBelowExactWordMatch() {
        val exact = engine.suggest("kyayzu").first()
        val variant = engine.suggest("kyaezu").first()
        assertEquals(exact.text, variant.text)
        assertTrue(variant.score < exact.score)
    }

    @Test
    fun spaceSeparatedTokensAssemble() {
        assertEquals(DevLexicon.MINGALARPAR, engine.suggest("mingalar par").first().text)
        assertEquals(DevLexicon.NAYKAUNGLAR, engine.suggest("nay kaung lar").first().text)
        assertEquals(DevLexicon.KYAYZU, engine.suggest("kyay zu").first().text)
    }

    @Test
    fun assembledCanonicalWithoutExactKeyStillWorks() {
        // Same syllables as myanmar, written as two tokens and not a fixture key.
        assertTrue("myan mar" !in FixtureDictionary.entries)
        val result = engine.suggest("myan mar")
        assertEquals(DevLexicon.MYANMAR, result.first().text)
        assertEquals(MyanglishEngine.SCORE_CANONICAL_SEGMENTS, result.first().score)
    }
}
