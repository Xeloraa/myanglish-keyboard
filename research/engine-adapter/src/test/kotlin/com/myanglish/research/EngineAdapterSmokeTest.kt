package com.myanglish.research

import com.myanglish.keyboard.engine.MyanglishEngine
import kotlin.test.Test
import kotlin.test.assertTrue

class EngineAdapterSmokeTest {
    @Test
    fun suggestApiIsCallable() {
        val engine = MyanglishEngine()
        val result = engine.suggest("mingalarpar", 5)
        assertTrue(result.size <= 5)
    }

    @Test
    fun jsonStringEscapesQuotes() {
        assertTrue(jsonString("a\"b").contains("\\\""))
    }
}
