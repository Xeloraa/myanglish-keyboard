package com.myanglish.keyboard.engine

import com.myanglish.keyboard.engine.data.DevelopmentMappings
import com.myanglish.keyboard.engine.data.MappingKind
import com.myanglish.keyboard.engine.data.MappingSource
import com.myanglish.keyboard.engine.data.mow.MowMappings
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class ThirdPartyMowTest {

    private val engine = MyanglishEngine()
    private val project = DevelopmentMappings.all.filter { it.source == MappingSource.PROJECT }
    private val imported = DevelopmentMappings.all.filter { it.source == MappingSource.MOW }

    @Test
    fun existingProjectRowsRemainExactly2146AndUnchanged() {
        assertEquals(2146, project.size, "project-authored rows must stay intact")
        assertEquals(project.size, project.map { it.pattern }.distinct().size)
        assertTrue(project.all { it.source == MappingSource.PROJECT })
        assertEquals("မင်္ဂလာပါ", engine.suggest("mingalarpar").first().text)
        assertEquals("မုန့်ဟင်းခါး", engine.suggest("mohinga").first().text)
        assertEquals("ကွန်ပျူတာ", engine.suggest("computer").first().text)
        assertEquals("ဖုန်း", engine.suggest("phone").first().text)
    }

    @Test
    fun importedLayerIsSeparateAndDocumented() {
        assertEquals(MowMappings.rows.size, imported.size)
        assertTrue(imported.isNotEmpty())
        assertTrue(imported.size < 80, "MOW import must stay a reviewed subset, got ${imported.size}")
        assertTrue(imported.all { it.source == MappingSource.MOW })
        assertTrue(imported.all { it.note.contains("MOW 0.1.3") })
        assertTrue(imported.all { it.kind == MappingKind.CANONICAL })
        assertTrue(imported.all { it.myanmar.any { ch -> ch.code in 0x1000..0x109F } })
        assertEquals(
            imported.size,
            imported.map { it.pattern }.distinct().size,
        )
    }

    @Test
    fun importedPatternsDoNotOverwriteProjectPatterns() {
        val projectPatterns = project.map { it.pattern }.toSet()
        for (row in imported) {
            assertTrue(row.pattern !in projectPatterns, row.pattern)
        }
    }

    @Test
    fun representativeImportedCompoundsResolve() {
        val cases = listOf(
            "hnakhoung" to "နှာခေါင်း",
            "lettchaung" to "လက်ချောင်း",
            "myaypelay" to "မြေပဲ",
            "narywat" to "နားရွက်",
            "twetchet" to "တွက်ချက်",
            "yaynwayohh" to "ရေနွေးအိုး",
        )
        for ((input, expected) in cases) {
            val result = engine.suggest(input)
            assertTrue(result.isNotEmpty(), input)
            assertEquals(expected, result.first().text, input)
        }
    }

    @Test
    fun englishAndAmbiguousTokensStayEmpty() {
        for (input in listOf(
            "hello", "this", "that", "where", "what", "when", "why",
            "school", "china", "japan", "singapore", "github", "google",
            "youtube", "windows", "android", "apple",
            "ma", "ba", "beh", "ko", "la", "son", "wut",
        )) {
            assertTrue(engine.suggest(input).isEmpty(), input)
        }
    }

    @Test
    fun importedLookupIsDeterministicAndOffline() {
        val first = engine.suggest("hnakhoung")
        repeat(8) {
            assertEquals(first, engine.suggest("hnakhoung"))
        }
        assertTrue(first.isNotEmpty())
    }
}
