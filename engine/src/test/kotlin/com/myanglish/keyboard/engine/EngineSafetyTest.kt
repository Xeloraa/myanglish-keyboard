package com.myanglish.keyboard.engine

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class EngineSafetyTest {

    private val engine = MyanglishEngine()

    @Test
    fun randomLatinDoesNotFabricateBurmese() {
        for (input in listOf("asdfghjkl", "hello", "zzzznotaword", "qwerty", "hellofoobarxyz")) {
            val result = engine.suggest(input)
            assertTrue(result.isEmpty(), "expected no candidates for '$input'")
        }
    }

    @Test
    fun singleKnownSyllableIsNotEnough() {
        assertTrue(engine.suggest("par").isEmpty())
        assertTrue(engine.suggest("mar").isEmpty())
        assertTrue(engine.suggest("zu").isEmpty())
        assertTrue(engine.suggest("kyay").isEmpty())
    }

    @Test
    fun leftoverLatinAfterAPrefixDoesNotFabricate() {
        assertTrue(engine.suggest("mingalarxyz").isEmpty())
        assertTrue(engine.suggest("kyayzuhello").isEmpty())
    }

    @Test
    fun punctuationIsNotStrippedOrRewritten() {
        assertEquals("mingalarpar!", Normalizer.normalize("Mingalarpar!"))
        assertTrue(engine.suggest("mingalarpar!").isEmpty())
        assertTrue(engine.suggest("kyayzu.").isEmpty())
    }

    @Test
    fun burmeseInputIsUnchangedAndNotRewritten() {
        val original = DevLexicon.MINGALARPAR
        assertEquals(original, Normalizer.normalize(original))
        assertTrue(engine.suggest(original).isEmpty())
        assertTrue(engine.suggest("  $original  ").isEmpty())
    }

    @Test
    fun emptyInputReturnsNoCandidates() {
        assertTrue(engine.suggest("").isEmpty())
        assertTrue(engine.suggest("   ").isEmpty())
    }

    @Test
    fun mixedMyanmarAndLatinIsNotRewritten() {
        assertTrue(engine.suggest(DevLexicon.MINGALARPAR + " par").isEmpty())
        assertTrue(engine.suggest("mingalarpar " + DevLexicon.PAR).isEmpty())
    }

    @Test
    fun candidateOrderIsDeterministicAcrossRepeats() {
        val first = engine.suggest("mingalarpar")
        repeat(8) {
            assertEquals(first, engine.suggest("mingalarpar"))
        }
        val variant = engine.suggest("kyaezubar")
        repeat(8) {
            assertEquals(variant, engine.suggest("kyaezubar"))
        }
    }
}
