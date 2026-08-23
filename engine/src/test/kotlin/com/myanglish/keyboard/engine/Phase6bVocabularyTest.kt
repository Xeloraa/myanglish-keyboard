package com.myanglish.keyboard.engine

import com.myanglish.keyboard.engine.data.DevelopmentMappings
import com.myanglish.keyboard.engine.data.MappingKind
import com.myanglish.keyboard.engine.data.Phase6Mappings
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class Phase6bVocabularyTest {

    private val engine = MyanglishEngine()

    @Test
    fun newCategoriesHaveRepresentativeCoverage() {
        val cases = listOf(
            "ahni" to "အနီ",
            "sone" to "ဆင်",
            "ahpin" to "အပင်",
            "sonpin" to "ဆံပင်",
            "tishut" to "တီရှပ်",
            "yaykhethada" to "ရေခဲသေတ္တာ",
            "dokta" to "ဒေါက်တာ",
            "bhan" to "ဘဏ်",
            "oupswe" to "အုပ်စု",
            "geim" to "ဂိမ်း",
            "baullone" to "ဘောလုံး",
            "thachinn" to "သီချင်း",
            "yokehsin" to "ရုပ်ရှင်",
            "thingyan" to "သင်္ကြန်",
            "gyapan" to "ဂျပန်",
            "nanat" to "နာနတ်",
            "gawhpi" to "ဂေါ်ဖီ",
            "ahmyan" to "အမြန်",
            "phongyi" to "ဘုန်းကြီး",
            "ayaypau" to "အရေးပေါ်",
            "thincha" to "သင်္ချာ",
            "laaptop" to "လက်တော့ပ်",
            "layhseik" to "လေဆိပ်",
            "khoungmu" to "ခေါင်းမူး",
            "behaachin" to "ဘယ်အချိန်",
            "grusite" to "ဂရုစိုက်",
            "yotha" to "ရိုးသား",
            "saryin" to "စားရင်",
            "chet" to "ချက်",
        )
        for ((input, expected) in cases) {
            val result = engine.suggest(input)
            assertTrue(result.isNotEmpty(), "expected a candidate for '$input'")
            assertEquals(expected, result.first().text, input)
        }
    }

    @Test
    fun phrasesAndVerbParticlesResolve() {
        val cases = listOf(
            "thwakhay",
            "sarkhay",
            "thwayin",
            "loteyin",
            "sarloe",
            "sarnaytal",
            "biteksartal",
            "grusitepar",
            "tadarrphwintpar",
            "hnitthitkumangalar",
        )
        for (input in cases) {
            val mapped = DevelopmentMappings.all.first { it.pattern == input }.myanmar
            val result = engine.suggest(input)
            assertTrue(result.isNotEmpty(), "expected a candidate for '$input'")
            assertEquals(mapped, result.first().text, input)
        }
    }

    @Test
    fun documentedPhase6bVariantsRankBelowCanonical() {
        for ((canonical, variant) in listOf(
            "sone" to "sonee",
            "oupswe" to "grup",
            "gyapan" to "gyapann",
            "ahlu" to "ahlue",
            "tishut" to "tishutt",
            "ahni" to "ahnee",
            "geim" to "geime",
            "laaptop" to "laaptopp",
        )) {
            val clean = engine.suggest(canonical).first()
            val weak = engine.suggest(variant).first()
            assertEquals(clean.text, weak.text, "$canonical vs $variant")
            assertTrue(weak.score < clean.score, "$variant should rank below $canonical")
        }
    }

    @Test
    fun existingPhase1Through6ExamplesRemainUnchanged() {
        assertEquals(DevLexicon.MINGALARPAR, engine.suggest("mingalarpar").first().text)
        assertEquals(DevLexicon.SARTAL, engine.suggest("sartal").first().text)
        assertEquals(DevLexicon.PHONE, engine.suggest("phone").first().text)
        assertEquals("မုန့်ဟင်းခါး", engine.suggest("mohinga").first().text)
        assertEquals("ကွန်ပျူတာ", engine.suggest("computer").first().text)
        assertEquals("ဟုတ်ပါ", engine.suggest("hotepar").first().text)
        assertEquals("ကျွန်တော်", engine.suggest("kyundaw").first().text)
        assertEquals(1.0, engine.suggest("mingalarpar").first().score)
    }

    @Test
    fun englishAndAmbiguousTokensStayEmpty() {
        for (input in listOf(
            "hello", "this", "that", "where", "what", "when", "why",
            "school", "china", "japan", "singapore", "github", "google",
            "youtube", "windows", "android", "apple",
            "son", "wut", "facebook", "laptop", "file", "group", "bank",
            "ma", "ba", "beh", "ko", "la", "ka", "ok", "way", "lite", "tone",
        )) {
            assertTrue(engine.suggest(input).isEmpty(), "expected no candidates for '$input'")
        }
    }

    @Test
    fun intentionalLoanwordsRemainDocumented() {
        assertEquals("ဖုန်း", engine.suggest("phone").first().text)
        assertEquals("အင်တာနက်", engine.suggest("internet").first().text)
        assertEquals("အွန်လိုင်း", engine.suggest("online").first().text)
        assertEquals("အီးမေးလ်", engine.suggest("email").first().text)
        assertEquals("ဝိုင်ဖိုင်", engine.suggest("wifi").first().text)
        assertEquals("ဟိုတယ်", engine.suggest("hotel").first().text)
        assertEquals("ကွန်ပျူတာ", engine.suggest("computer").first().text)
        assertEquals("အိုကေ", engine.suggest("okay").first().text)
    }

    @Test
    fun unicodeSamplesStayWellFormed() {
        val ten = engine.suggest("seh").first().text
        assertEquals(listOf(0x1006, 0x1031, 0x101C, 0x103A), ten.map { it.code })

        val went = engine.suggest("thwakhay").first().text
        assertTrue(went.endsWith("\u1001\u1032\u1037"), "ခဲ့ ending")
        assertTrue(MyanmarScript.containsMyanmar(went))

        val ifEat = engine.suggest("saryin").first().text
        assertTrue(ifEat.startsWith(DevLexicon.SAR))
        assertTrue(ifEat.endsWith("\u101B\u1004\u103A"), "ရင် ending matches existing yin token")
        assertTrue(MyanmarScript.containsMyanmar(ifEat))

        val riceCook = engine.suggest("htaminchet").first().text
        assertTrue(riceCook.startsWith("\u1011\u1019\u102D\u1014\u103A\u1038"))
        assertTrue(MyanmarScript.containsMyanmar(riceCook))
    }

    @Test
    fun tableHasNoDuplicatesAndPhase6bStaysDataDriven() {
        val mappings = DevelopmentMappings.all
        assertEquals(mappings.size, mappings.map { it.pattern }.distinct().size)
        assertTrue(mappings.all { it.note.isNotBlank() && it.category.isNotBlank() })
        val canonical = mappings.filter { it.kind == MappingKind.CANONICAL }.map { it.name }.toSet()
        for (variant in mappings.filter { it.kind == MappingKind.VARIANT }) {
            assertTrue(variant.canonicalName in canonical, variant.name)
        }
        val categories = mappings.map { it.category }.toSet()
        for (needed in listOf(
            "color", "animal", "plant", "body", "clothing", "household",
            "job", "finance", "social", "game", "sport", "music", "hobby",
            "culture", "country", "fruit", "vegetable", "adverb", "religion",
            "emergency",
        )) {
            assertTrue(needed in categories, "missing category $needed")
        }
        assertTrue(Phase6Mappings.all.size in 1500..8000, "got ${Phase6Mappings.all.size}")
        assertTrue(mappings.size in 1600..8000, "got ${mappings.size}")
    }

    @Test
    fun lookupStaysDeterministic() {
        val sample = listOf(
            "sone", "yaykhethada", "thincha", "layhseik", "grusite",
            "mingalarpar", "mohinga", "computer", "behaachin", "gyapan",
        )
        val first = sample.associateWith { engine.suggest(it) }
        repeat(8) {
            for (input in sample) {
                assertEquals(first.getValue(input), engine.suggest(input), input)
            }
        }
    }
}
