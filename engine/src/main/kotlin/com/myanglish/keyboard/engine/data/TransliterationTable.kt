package com.myanglish.keyboard.engine.data

/**
 * Lookup table over [DevelopmentMappings].
 * Algorithm code reads this; it does not hard-code words.
 */
internal data class TransliterationTable(
    val mappings: List<RomanMapping>,
) {
    companion object {
        val Development: TransliterationTable = TransliterationTable(DevelopmentMappings.all)
    }
}
