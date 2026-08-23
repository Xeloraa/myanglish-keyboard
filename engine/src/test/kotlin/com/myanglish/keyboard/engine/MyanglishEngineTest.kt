package com.myanglish.keyboard.engine

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class MyanglishEngineTest {

    private val engine = MyanglishEngine()

    @Test
    fun knownMingalarparProducesGreeting() {
        val result = engine.suggest("mingalarpar")
        assertEquals(listOf("မင်္ဂလာပါ"), result.map { it.text })
        assertEquals(1.0, result.single().score)
    }

    @Test
    fun knownKyayzuProducesThanks() {
        val result = engine.suggest("kyayzu")
        assertEquals(listOf("ကျေးဇူး"), result.map { it.text })
        assertEquals(1.0, result.single().score)
    }

    @Test
    fun knownInputIsNormalizedBeforeLookup() {
        val result = engine.suggest("  Mingalarpar  ")
        assertEquals(listOf("မင်္ဂလာပါ"), result.map { it.text })
    }

    @Test
    fun remainingFixtureExamplesResolve() {
        assertEquals(
            listOf(DevLexicon.NAYKAUNGLAR),
            FixtureDictionary.entries.getValue("naykaunglar"),
        )
        assertEquals(
            FixtureDictionary.entries.getValue("naykaunglar"),
            engine.suggest("naykaunglar").map { it.text },
        )
        assertEquals(
            FixtureDictionary.entries.getValue("myanmar"),
            engine.suggest("myanmar").map { it.text },
        )
        assertEquals(
            FixtureDictionary.entries.getValue("kyayzubar"),
            engine.suggest("kyayzubar").map { it.text },
        )
    }

    @Test
    fun unknownInputDoesNotFabricateBurmese() {
        val result = engine.suggest("hello")
        assertTrue(result.isEmpty())
        assertTrue(engine.suggest("zzzznotaword").isEmpty())
        assertTrue(engine.suggest("mingalarpar!").isEmpty())
        assertTrue(result.none { MyanmarScript.containsMyanmar(it.text) })
    }

    @Test
    fun maxCandidatesIsRespected() {
        val many = MyanglishEngine(
            mapOf("demo" to listOf("က", "ခ", "ဂ", "ဃ", "င", "စ")),
        )
        val limited = many.suggest("demo", maxCandidates = 3)
        assertEquals(3, limited.size)
        assertEquals(listOf("က", "ခ", "ဂ"), limited.map { it.text })
        assertEquals(
            listOf(
                MyanglishEngine.exactMatchScore(0),
                MyanglishEngine.exactMatchScore(1),
                MyanglishEngine.exactMatchScore(2),
            ),
            limited.map { it.score },
        )
        assertTrue(many.suggest("demo", maxCandidates = 0).isEmpty())
    }

    @Test
    fun defaultLimitDoesNotExceedFive() {
        val many = MyanglishEngine(
            mapOf("demo" to listOf("က", "ခ", "ဂ", "ဃ", "င", "စ", "ဆ")),
        )
        assertEquals(5, many.suggest("demo").size)
    }

    @Test
    fun candidatesAreSortedDeterministically() {
        val shuffledMeanings = MyanglishEngine(
            mapOf("demo" to listOf("ဂ", "က", "ခ")),
        )
        // Higher score (earlier dictionary index) wins; text is the tie-break only.
        assertEquals(
            listOf("ဂ", "က", "ခ"),
            shuffledMeanings.suggest("demo").map { it.text },
        )
    }

    @Test
    fun burmeseInputIsNotCorrupted() {
        val original = "မင်္ဂလာပါ"
        assertEquals(original, Normalizer.normalize(original))
        val suggestions = engine.suggest(original)
        assertTrue(suggestions.isEmpty())
        assertTrue(suggestions.none { it.text != original })

        val padded = engine.suggest("  မင်္ဂလာပါ  ")
        assertTrue(padded.isEmpty())
        assertEquals("မင်္ဂလာပါ", Normalizer.normalize("  မင်္ဂလာပါ  "))
    }

    @Test
    fun blankInputYieldsNoCandidates() {
        assertTrue(engine.suggest("").isEmpty())
        assertTrue(engine.suggest("   ").isEmpty())
    }
}
