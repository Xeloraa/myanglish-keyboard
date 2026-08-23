package com.myanglish.keyboard.engine

import com.myanglish.keyboard.engine.data.DevelopmentMappings
import com.myanglish.keyboard.engine.data.MappingKind
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertNotEquals
import kotlin.test.assertTrue

class Phase5bVocabularyTest {

    private val engine = MyanglishEngine()

    @Test
    fun existingPhase3ExamplesAreUnchanged() {
        assertEquals(DevLexicon.MINGALARPAR, engine.suggest("mingalarpar").first().text)
        assertEquals(DevLexicon.MINGALARPAR, engine.suggest("mingalar par").first().text)
        assertEquals(DevLexicon.KYAYZU, engine.suggest("kyayzu").first().text)
        assertEquals(DevLexicon.KYAYZU, engine.suggest("kyay zu").first().text)
        assertEquals(DevLexicon.KYAYZU, engine.suggest("kyaezu").first().text)
        assertEquals(DevLexicon.KYAYZU, engine.suggest("cheyzu").first().text)
        assertEquals(DevLexicon.KYAYZUBAR, engine.suggest("kyayzubar").first().text)
        assertEquals(DevLexicon.MYANMAR, engine.suggest("myanmar").first().text)
        assertEquals(DevLexicon.MYANMAR, engine.suggest("myan mar").first().text)
        assertEquals(DevLexicon.SAR, engine.suggest("sar").first().text)
        assertEquals(DevLexicon.SARTAL, engine.suggest("sar tal").first().text)
        assertEquals(DevLexicon.SARTAL, engine.suggest("sartal").first().text)
        assertEquals(DevLexicon.THWA, engine.suggest("thwa").first().text)
        assertEquals(DevLexicon.THWATAL, engine.suggest("thwa tal").first().text)
        assertEquals(DevLexicon.PYAWTAL, engine.suggest("pyawtal").first().text)
        assertEquals(DevLexicon.NGASAR, engine.suggest("nga sar").first().text)
        assertEquals(DevLexicon.KHINBYAR, engine.suggest("khinbyar").first().text)
        assertEquals(DevLexicon.KHINBYAR, engine.suggest("khin byar").first().text)
        assertEquals(DevLexicon.SHIN, engine.suggest("shin").first().text)
        assertEquals(DevLexicon.SARPAR, engine.suggest("sar par").first().text)
        assertEquals(1.0, engine.suggest("mingalarpar").first().score)
        assertEquals(1.0, engine.suggest("kyayzu").first().score)
        assertEquals(MyanglishEngine.SCORE_CANONICAL_SEGMENTS, engine.suggest("kyay zu").first().score)
        assertEquals(MyanglishEngine.SCORE_VARIANT_SEGMENTS, engine.suggest("kyaezu").first().score)
        assertEquals(MyanglishEngine.SCORE_CANONICAL_SEGMENTS, engine.suggest("myan mar").first().score)
    }

    @Test
    fun greetingsResolveToExpectedUnicode() {
        assertEquals(DevLexicon.HOTE, engine.suggest("hote").first().text)
        assertEquals(DevLexicon.HOTEKE, engine.suggest("hoteke").first().text)
        assertEquals(1.0, engine.suggest("hoteke").first().score)
        assertEquals(DevLexicon.HOTEKE, engine.suggest("hote ke").first().text)
        assertEquals(DevLexicon.MAHOTE, engine.suggest("mahote").first().text)
        assertEquals(DevLexicon.MASHI, engine.suggest("mashi").first().text)
        assertEquals(0x101F, DevLexicon.HOTE[0].code)
        assertEquals(0x102F, DevLexicon.HOTE[1].code)
        assertEquals(0x1010, DevLexicon.HOTE[2].code)
        assertEquals(0x103A, DevLexicon.HOTE[3].code)
    }

    @Test
    fun pronounsAndPeopleResolve() {
        assertEquals(DevLexicon.THU, engine.suggest("thu").first().text)
        assertEquals(DevLexicon.THUDOH, engine.suggest("thudoh").first().text)
        assertEquals(DevLexicon.THUDOH, engine.suggest("thu doh").first().text)
        assertEquals(DevLexicon.NGADOH, engine.suggest("ngadoh").first().text)
        assertEquals(DevLexicon.NGADOH, engine.suggest("nga doh").first().text)
        assertEquals(DevLexicon.MIN, engine.suggest("min").first().text)
        assertEquals(DevLexicon.LU, engine.suggest("lu").first().text)
        assertEquals(DevLexicon.KALE, engine.suggest("kale").first().text)
        assertEquals(DevLexicon.APHAY, engine.suggest("aphay").first().text)
        assertEquals(DevLexicon.AMAY, engine.suggest("amay").first().text)
        assertEquals(DevLexicon.MEINMA, engine.suggest("meinma").first().text)
        assertTrue(engine.suggest("doh").isEmpty())
    }

    @Test
    fun questionsResolveAsWholePhrases() {
        assertEquals(DevLexicon.BEHMAR, engine.suggest("behmar").first().text)
        assertEquals(DevLexicon.BEHLO, engine.suggest("behlo").first().text)
        assertEquals(DevLexicon.BELAUK, engine.suggest("belauk").first().text)
        assertEquals(DevLexicon.BALE, engine.suggest("bale").first().text)
        assertEquals(1.0, engine.suggest("behmar").first().score)
        assertEquals(DevLexicon.BEH + DevLexicon.HMA, engine.suggest("behmar").first().text)
        assertTrue(engine.suggest("beh").isEmpty())
        assertTrue(engine.suggest("beh mar").isEmpty())
    }

    @Test
    fun verbsAndComposedPhrasesResolve() {
        for ((input, expected) in listOf(
            "lote" to DevLexicon.LOTE,
            "thi" to DevLexicon.THI,
            "tway" to DevLexicon.TWAY,
            "nain" to DevLexicon.NAIN,
            "pyay" to DevLexicon.PYAY,
            "win" to DevLexicon.WIN,
            "htwat" to DevLexicon.HTWAT,
            "chin" to DevLexicon.CHIN,
            "pay" to DevLexicon.PAY,
            "khaw" to DevLexicon.KHAW,
            "pyit" to DevLexicon.PYIT,
            "aung" to DevLexicon.AUNG,
        )) {
            assertEquals(expected, engine.suggest(input).first().text, input)
        }
        assertEquals(DevLexicon.SARCHIN, engine.suggest("sarchin").first().text)
        assertEquals(DevLexicon.SARCHIN, engine.suggest("sar chin").first().text)
        assertEquals(DevLexicon.SARMAL, engine.suggest("sarmal").first().text)
        assertEquals(DevLexicon.THWAMAL, engine.suggest("thwa mal").first().text)
        assertEquals(DevLexicon.LOTEPAR, engine.suggest("lotepar").first().text)
        assertEquals(DevLexicon.SARPI, engine.suggest("sar pi").first().text)
        assertTrue("sarmal" !in FixtureDictionary.entries)
        assertTrue("lotepar" !in FixtureDictionary.entries)
    }

    @Test
    fun adjectivesAndNounsResolve() {
        for ((input, expected) in listOf(
            "sote" to DevLexicon.SOTE,
            "gyi" to DevLexicon.GYI,
            "hla" to DevLexicon.HLA,
            "aye" to DevLexicon.AYE,
            "taw" to DevLexicon.TAW,
            "ein" to DevLexicon.EIN,
            "karr" to DevLexicon.KARR,
            "phone" to DevLexicon.PHONE,
            "yay" to DevLexicon.YAY,
            "zay" to DevLexicon.ZAY,
            "alote" to DevLexicon.ALOTE,
            "pwe" to DevLexicon.PWE,
            "saroke" to DevLexicon.SAROKE,
            "pan" to DevLexicon.PAN,
            "kyaung" to DevLexicon.KYAUNG,
            "hsay" to DevLexicon.HSAY,
            "myo" to DevLexicon.MYO,
        )) {
            assertEquals(expected, engine.suggest(input).first().text, input)
        }
        assertEquals(0x1008, engine.suggest("zay").first().text[0].code)
        assertTrue(engine.suggest("sar oke").isEmpty())
        assertTrue(engine.suggest("a lote").isEmpty())
        assertTrue(engine.suggest("myan").isEmpty())
    }

    @Test
    fun foodAndPlacesResolve() {
        for ((input, expected) in listOf(
            "htamin" to DevLexicon.HTAMIN,
            "athar" to DevLexicon.ATHAR,
            "laphet" to DevLexicon.LAPHET,
            "noh" to DevLexicon.NOH,
            "athi" to DevLexicon.ATHI,
            "kyat" to DevLexicon.KYAT,
            "tharr" to DevLexicon.THARR,
            "yangon" to DevLexicon.YANGON,
            "mandalay" to DevLexicon.MANDALAY,
            "bamar" to DevLexicon.BAMAR,
            "ashae" to DevLexicon.ASHAE,
            "auk" to DevLexicon.AUK,
            "nauk" to DevLexicon.NAUK,
            "athet" to DevLexicon.ATHET,
            "htae" to DevLexicon.HTAE,
            "lan" to DevLexicon.LAN,
            "pyi" to DevLexicon.PYI,
        )) {
            assertEquals(expected, engine.suggest(input).first().text, input)
        }
        assertEquals(DevLexicon.KYATTHARR, engine.suggest("kyattharr").first().text)
        assertEquals(DevLexicon.KYATTHARR, engine.suggest("kyat tharr").first().text)
        assertEquals(0x1039, DevLexicon.MANDALAY[2].code)
        assertEquals(1.0, engine.suggest("yangon").first().score)
    }

    @Test
    fun timeNumbersAndParticlesResolve() {
        for ((input, expected) in listOf(
            "akhu" to DevLexicon.AKHU,
            "nayi" to DevLexicon.NAYI,
            "minit" to DevLexicon.MINIT,
            "manay" to DevLexicon.MANAY,
            "manayka" to DevLexicon.MANAYKA,
            "manek" to DevLexicon.MANEK,
            "manekphyat" to DevLexicon.MANEKPHYAT,
            "pyan" to DevLexicon.PYAN,
            "tit" to DevLexicon.TIT,
            "hnit" to DevLexicon.HNIT,
            "thone" to DevLexicon.THONE,
            "lay" to DevLexicon.LAY,
            "ngarr" to DevLexicon.NGARR,
            "chauk" to DevLexicon.CHAUK,
            "kuhnit" to DevLexicon.KUHNIT,
            "shite" to DevLexicon.SHITE,
            "koe" to DevLexicon.KOE,
            "naw" to DevLexicon.NAW,
        )) {
            assertEquals(expected, engine.suggest(input).first().text, input)
        }
        assertEquals(DevLexicon.MANAYKA, engine.suggest("manay ka").first().text)
        assertEquals(DevLexicon.NGA, engine.suggest("nga").first().text)
        assertNotEquals(DevLexicon.NGA, engine.suggest("ngarr").first().text)
        assertTrue(engine.suggest("ka").isEmpty())
        assertTrue(engine.suggest("mal").isEmpty())
        assertTrue(engine.suggest("pi").isEmpty())
        assertTrue(engine.suggest("ke").isEmpty())
        assertTrue(engine.suggest("ko").isEmpty())
        assertTrue(engine.suggest("shit").isEmpty())
    }

    @Test
    fun documentedVariantsMatchCanonicalMyanmarAndRankLower() {
        for ((canonical, variant) in listOf(
            "sar" to "sarr",
            "nga" to "ngar",
            "min" to "minn",
            "htamin" to "tamin",
            "karr" to "kar",
            "athar" to "atharr",
            "akhu" to "aku",
            "behlo" to "balo",
            "bale" to "ballae",
            "kyaung" to "kyoung",
        )) {
            val clean = engine.suggest(canonical).first()
            val weak = engine.suggest(variant).first()
            assertEquals(clean.text, weak.text, "$canonical vs $variant")
            assertTrue(weak.score < clean.score, "$variant should rank below $canonical")
            assertEquals(MyanglishEngine.SCORE_VARIANT_SEGMENTS, weak.score, variant)
        }
    }

    @Test
    fun unknownAndUnsafeInputsStayEmpty() {
        for (input in listOf(
            "hello",
            "github",
            "asdfghjkl",
            "this",
            "windows",
            "payment",
            "china",
            "naykaungla",
            "ma hote",
            "a lote",
            "sar oke",
            "qwerty",
            "hellofoobarxyz",
        )) {
            assertTrue(engine.suggest(input).isEmpty(), "expected no candidates for '$input'")
        }
    }

    @Test
    fun mappingTableStaysDataDrivenAndDocumented() {
        val mappings = DevelopmentMappings.all
        assertTrue(mappings.size in 1000..8000, "expected a curated 1000+ row table, got ${mappings.size}")
        assertEquals(mappings.size, mappings.map { it.pattern }.toSet().size)
        assertTrue(mappings.all { it.category.isNotBlank() })
        assertTrue(mappings.all { it.note.isNotBlank() })
        assertTrue(mappings.none { it.pattern.isBlank() })

        val canonicalNames = mappings.filter { it.kind == MappingKind.CANONICAL }.map { it.name }.toSet()
        for (variant in mappings.filter { it.kind == MappingKind.VARIANT }) {
            assertTrue(
                variant.canonicalName in canonicalNames,
                "variant ${variant.name} must point at a canonical row",
            )
        }
    }

    @Test
    fun composedPhrasesAreDeterministic() {
        val first = engine.suggest("sar chin")
        repeat(6) {
            assertEquals(first, engine.suggest("sar chin"))
        }
        assertEquals(listOf(DevLexicon.SARCHIN), first.map { it.text })
    }
}
