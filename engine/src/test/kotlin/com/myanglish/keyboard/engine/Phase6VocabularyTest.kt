package com.myanglish.keyboard.engine

import com.myanglish.keyboard.engine.data.DevelopmentMappings
import com.myanglish.keyboard.engine.data.MappingKind
import com.myanglish.keyboard.engine.data.Phase6Mappings
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class Phase6VocabularyTest {

    private val engine = MyanglishEngine()

    @Test
    fun everyCategoryHasRepresentativeCoverage() {
        val cases = listOf(
            "hotepar" to "ဟုတ်ပါ",
            "kyundaw" to "ကျွန်တော်",
            "ako" to "အကို",
            "bathu" to "ဘယ်သူ",
            "phat" to "ဖတ်",
            "athit" to "အသစ်",
            "khwe" to "ခွေး",
            "mohinga" to "မုန့်ဟင်းခါး",
            "kawfi" to "ကော်ဖီ",
            "kyaungtha" to "ကျောင်းသား",
            "yone" to "ရုံး",
            "computer" to "ကွန်ပျူတာ",
            "teksi" to "တက္စီ",
            "naypyitaw" to "နေပြည်တော်",
            "kyap" to "ကျပ်",
            "sanay" to "စနေ",
            "seh" to "\u1006\u1031\u101C\u103A",
            "moeywa" to "မိုးရွာ",
            "wunnae" to "ဝမ်းနည်း",
            "sayawun" to "ဆရာဝန်",
            "toae" to "တော့",
            "okay" to "အိုကေ",
            "taungpanpar" to "တောင်းပန်ပါ",
        )
        for ((input, expected) in cases) {
            val result = engine.suggest(input)
            assertTrue(result.isNotEmpty(), "expected a candidate for '$input'")
            assertEquals(expected, result.first().text, input)
        }
    }

    @Test
    fun phase3And5bExamplesRemainUnchanged() {
        assertEquals(DevLexicon.MINGALARPAR, engine.suggest("mingalarpar").first().text)
        assertEquals(DevLexicon.KYAYZU, engine.suggest("kyaezu").first().text)
        assertEquals(DevLexicon.SARTAL, engine.suggest("sartal").first().text)
        assertEquals(DevLexicon.KHINBYAR, engine.suggest("khin byar").first().text)
        assertEquals(DevLexicon.PHONE, engine.suggest("phone").first().text)
        assertEquals(1.0, engine.suggest("mingalarpar").first().score)
        assertEquals(MyanglishEngine.SCORE_VARIANT_SEGMENTS, engine.suggest("kyaezu").first().score)
    }

    @Test
    fun documentedVariantsRankBelowCanonical() {
        for ((canonical, variant) in listOf(
            "kyundaw" to "kyundor",
            "phayphay" to "phayphae",
            "wel" to "wele",
            "computer" to "computor",
            "teksi" to "teksii",
            "hotel" to "hoteel",
            "pagan" to "bagan",
            "kyaung" to "kyoung",
            "sayar" to "sayarr",
        )) {
            val clean = engine.suggest(canonical).first()
            val weak = engine.suggest(variant).first()
            assertEquals(clean.text, weak.text, "$canonical vs $variant")
            assertTrue(weak.score < clean.score, "$variant should rank below $canonical")
        }
    }

    @Test
    fun shortAmbiguousTokensStayEmpty() {
        for (input in listOf("ma", "ba", "beh", "ko", "la", "a", "bu", "way", "lite", "tone", "ok")) {
            assertTrue(engine.suggest(input).isEmpty(), "expected no candidates for '$input'")
        }
        assertTrue(engine.suggest("beh mar").isEmpty())
        assertTrue(engine.suggest("ma hote").isEmpty())
    }

    @Test
    fun ordinaryEnglishStaysUnsupported() {
        for (input in listOf(
            "hello", "this", "china", "github", "google", "windows", "payment",
            "please", "thanks", "because", "today", "friend", "school", "house",
            "asdfghjkl", "qwerty",
        )) {
            assertTrue(engine.suggest(input).isEmpty(), "expected no candidates for '$input'")
        }
    }

    @Test
    fun intentionalEnglishOverlapIsDocumented() {
        assertEquals("ဖုန်း", engine.suggest("phone").first().text)
        assertEquals("နာမည်", engine.suggest("name").first().text)
        assertEquals("အိုကေ", engine.suggest("okay").first().text)
        assertEquals("ကွန်ပျူတာ", engine.suggest("computer").first().text)
        assertEquals("အင်တာနက်", engine.suggest("internet").first().text)
        assertEquals("အွန်လိုင်း", engine.suggest("online").first().text)
        assertEquals("ဟိုတယ်", engine.suggest("hotel").first().text)
    }

    @Test
    fun unicodeSamplesHaveExpectedCodePoints() {
        val ten = engine.suggest("seh").first().text
        assertEquals(listOf(0x1006, 0x1031, 0x101C, 0x103A), ten.map { it.code })

        val bagan = engine.suggest("pagan").first().text
        assertEquals(0x1015, bagan[0].code)
        assertTrue(MyanmarScript.containsMyanmar(bagan))

        val monday = engine.suggest("tananla").first().text
        assertTrue(monday.any { it.code == 0x1039 })
    }

    @Test
    fun tableHasNoDuplicatePatternsAndVariantsPointAtCanonical() {
        val mappings = DevelopmentMappings.all
        assertEquals(mappings.size, mappings.map { it.pattern }.distinct().size)
        assertTrue(mappings.all { it.note.isNotBlank() && it.category.isNotBlank() })
        val canonical = mappings.filter { it.kind == MappingKind.CANONICAL }.map { it.name }.toSet()
        for (variant in mappings.filter { it.kind == MappingKind.VARIANT }) {
            assertTrue(variant.canonicalName in canonical, variant.name)
        }
        assertTrue(Phase6Mappings.all.size in 800..8000, "got ${Phase6Mappings.all.size}")
    }

    @Test
    fun lookupStaysDeterministicAndLightweight() {
        val sample = listOf(
            "kyundaw", "mohinga", "computer", "manekphyat", "taungpanpar",
            "mingalarpar", "sartal", "okay", "bathu", "kyaungtha",
        )
        val first = sample.associateWith { engine.suggest(it) }
        repeat(8) {
            for (input in sample) {
                assertEquals(first.getValue(input), engine.suggest(input), input)
            }
        }
        val start = System.nanoTime()
        repeat(40) {
            for (input in sample) {
                engine.suggest(input)
            }
        }
        val elapsedMs = (System.nanoTime() - start) / 1_000_000
        assertTrue(elapsedMs < 2_000, "400 lookups took ${elapsedMs}ms")
    }
}
