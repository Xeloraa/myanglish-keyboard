package com.myanglish.keyboard.engine

import com.myanglish.keyboard.engine.data.DevLexicon

/**
 * Exact whole-word / whole-phrase lookups.
 *
 * High-rank path only. Composable syllable assembly lives in
 * [com.myanglish.keyboard.engine.data.DevelopmentMappings] and does not
 * replace these entries.
 *
 * Keys are [Normalizer] form. This is development data, not an official
 * orthography and not an external dataset.
 */
object FixtureDictionary {

    val entries: Map<String, List<String>> = mapOf(
        "mingalarpar" to listOf(DevLexicon.MINGALARPAR),
        "kyayzu" to listOf(DevLexicon.KYAYZU),
        "naykaunglar" to listOf(DevLexicon.NAYKAUNGLAR),
        "myanmar" to listOf(DevLexicon.MYANMAR),
        "kyayzubar" to listOf(DevLexicon.KYAYZUBAR),
        "khinbyar" to listOf(DevLexicon.KHINBYAR),
        "hoteke" to listOf(DevLexicon.HOTEKE),
        "mahote" to listOf(DevLexicon.MAHOTE),
        "mashi" to listOf(DevLexicon.MASHI),
        "behmar" to listOf(DevLexicon.BEHMAR),
        "behlo" to listOf(DevLexicon.BEHLO),
        "belauk" to listOf(DevLexicon.BELAUK),
        "bale" to listOf(DevLexicon.BALE),
        "htamin" to listOf(DevLexicon.HTAMIN),
        "yangon" to listOf(DevLexicon.YANGON),
        "mandalay" to listOf(DevLexicon.MANDALAY),
        "kyaung" to listOf(DevLexicon.KYAUNG),
        "alote" to listOf(DevLexicon.ALOTE),
        "laphet" to listOf(DevLexicon.LAPHET),
        "manekphyat" to listOf(DevLexicon.MANEKPHYAT),
        "manayka" to listOf(DevLexicon.MANAYKA),
    )
}
