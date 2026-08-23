package com.myanglish.keyboard.engine

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class VocabularyCompositionTest {

    private val engine = MyanglishEngine()

    @Test
    fun everydayStandaloneWords() {
        assertEquals(DevLexicon.SAR, engine.suggest("sar").first().text)
        assertEquals(DevLexicon.THWA, engine.suggest("thwa").first().text)
        assertEquals(DevLexicon.PYAW, engine.suggest("pyaw").first().text)
        assertEquals(DevLexicon.NGA, engine.suggest("nga").first().text)
        assertEquals(DevLexicon.SHIN, engine.suggest("shin").first().text)
        assertEquals(DevLexicon.TAL, engine.suggest("tal").first().text)
    }

    @Test
    fun composedPhrasesAreNotWholeWordFixtures() {
        assertTrue("sartal" !in FixtureDictionary.entries)
        assertTrue("thwatl" !in FixtureDictionary.entries)
        assertTrue("naykaungtl" !in FixtureDictionary.entries)
        assertTrue("ngasar" !in FixtureDictionary.entries)

        assertEquals(DevLexicon.SARTAL, engine.suggest("sartal").first().text)
        assertEquals(DevLexicon.SARTAL, engine.suggest("sar tal").first().text)
        assertEquals(DevLexicon.THWATAL, engine.suggest("thwa tal").first().text)
        assertEquals(DevLexicon.NAYKAUNGTAL, engine.suggest("nay kaung tal").first().text)
        assertEquals(DevLexicon.NGASAR, engine.suggest("nga sar").first().text)
        assertEquals(DevLexicon.PYAWTAL, engine.suggest("pyawtal").first().text)
        assertEquals(DevLexicon.SARPAR, engine.suggest("sar par").first().text)
    }

    @Test
    fun spacingDoesNotChangeIntendedBurmese() {
        assertEquals(
            engine.suggest("kyayzu").first().text,
            engine.suggest("kyay zu").first().text,
        )
        assertEquals(
            engine.suggest("mingalarpar").first().text,
            engine.suggest("mingalar par").first().text,
        )
        assertEquals(
            engine.suggest("naykaunglar").first().text,
            engine.suggest("nay kaung lar").first().text,
        )
        assertEquals(
            engine.suggest("myanmar").first().text,
            engine.suggest("myan mar").first().text,
        )
        assertEquals(
            engine.suggest("khinbyar").first().text,
            engine.suggest("khin byar").first().text,
        )
    }

    @Test
    fun exactWordOutranksSpacedComposition() {
        val exact = engine.suggest("kyayzu").first()
        val spaced = engine.suggest("kyay zu").first()
        assertEquals(exact.text, spaced.text)
        assertEquals(1.0, exact.score)
        assertEquals(MyanglishEngine.SCORE_CANONICAL_SEGMENTS, spaced.score)
    }

    @Test
    fun khinbyarExactAndCompositionAgree() {
        assertEquals(DevLexicon.KHINBYAR, engine.suggest("khinbyar").first().text)
        assertEquals(1.0, engine.suggest("khinbyar").first().score)
        assertEquals(DevLexicon.KHINBYAR, engine.suggest("khin byar").first().text)
    }

    @Test
    fun thwarVariant() {
        assertTrue("thwar" !in FixtureDictionary.entries)
        assertEquals(DevLexicon.THWA, engine.suggest("thwar").first().text)
        assertEquals(DevLexicon.THWATAL, engine.suggest("thwar tl").first().text)
    }

    @Test
    fun mingalaDroppedRVariant() {
        assertTrue("mingalapar" !in FixtureDictionary.entries)
        assertEquals(DevLexicon.MINGALARPAR, engine.suggest("mingala par").first().text)
        assertEquals(DevLexicon.MINGALARPAR, engine.suggest("mingalapar").first().text)
    }

    @Test
    fun laeQuestionVariant() {
        assertEquals(DevLexicon.NAYKAUNGLAR, engine.suggest("nay kaung lae").first().text)
        assertEquals(DevLexicon.NAYKAUNGLAR, engine.suggest("naykaunglae").first().text)
    }

    @Test
    fun tlChatAbbreviation() {
        assertEquals(DevLexicon.TAL, engine.suggest("tl").first().text)
        assertEquals(DevLexicon.SARTAL, engine.suggest("sar tl").first().text)
        assertEquals(DevLexicon.NAYKAUNGTAL, engine.suggest("naykaungtl").first().text)
    }

    @Test
    fun phase2VariantsStillWork() {
        assertEquals(DevLexicon.KYAYZU, engine.suggest("kyaezu").first().text)
        assertEquals(DevLexicon.KYAYZU, engine.suggest("cheyzu").first().text)
        assertEquals(DevLexicon.KYAYZUBAR, engine.suggest("kyayzupar").first().text)
        assertEquals(DevLexicon.MINGALARPAR, engine.suggest("mingalarbar").first().text)
    }
}
