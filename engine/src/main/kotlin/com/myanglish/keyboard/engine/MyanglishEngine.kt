package com.myanglish.keyboard.engine

import com.myanglish.keyboard.engine.data.TransliterationTable

/**
 * Offline, Android-independent suggestion API.
 *
 * [suggest] returns only defensible Myanmar candidates: exact whole-word
 * hits and fully segmented development transliterations.
 * An empty list means the caller should keep the typed text.
 */
interface SuggestionEngine {
    fun suggest(
        input: String,
        maxCandidates: Int = MyanglishEngine.DEFAULT_MAX_CANDIDATES,
    ): List<Candidate>
}

/**
 * Phase 3 pipeline:
 * normalize → safety checks → exact whole-word lookup → bounded
 * syllable search → assemble → merge/rank → [Candidate] list.
 */
class MyanglishEngine(
    private val dictionary: Map<String, List<String>> = FixtureDictionary.entries,
) : SuggestionEngine {

    private val transliterator = Transliterator(TransliterationTable.Development)

    override fun suggest(
        input: String,
        maxCandidates: Int,
    ): List<Candidate> {
        if (maxCandidates <= 0) return emptyList()

        val normalized = Normalizer.normalize(input)
        if (normalized.isEmpty()) return emptyList()

        if (MyanmarScript.containsMyanmar(normalized)) return emptyList()

        val byText = LinkedHashMap<String, Double>()

        dictionary[normalized]?.forEachIndexed { index, text ->
            remember(byText, text, exactMatchScore(index))
        }

        if (isLatinInput(normalized)) {
            for (assembled in transliterator.transliterate(normalized)) {
                remember(byText, assembled.text, assembled.score)
            }
        }

        return byText.entries
            .map { (text, score) -> Candidate(text = text, score = score) }
            .sortedWith(CANDIDATE_ORDER)
            .take(maxCandidates)
    }

    companion object {
        const val DEFAULT_MAX_CANDIDATES: Int = 5

        /** Rank key for canonical assemblies. Not a confidence. */
        const val SCORE_CANONICAL_SEGMENTS: Double = 0.90

        /** Rank key when at least one documented variant is used. */
        const val SCORE_VARIANT_SEGMENTS: Double = 0.80

        /**
         * Exact whole-word hits start at 1.0. Extra meanings for the same
         * key step down so sort order is stable. Not linguistic confidence.
         */
        internal fun exactMatchScore(index: Int): Double = 1.0 - index * SCORE_STEP

        private const val SCORE_STEP = 0.001

        private val CANDIDATE_ORDER: Comparator<Candidate> =
            compareByDescending<Candidate> { it.score }.thenBy { it.text }

        private fun remember(
            into: MutableMap<String, Double>,
            text: String,
            score: Double,
        ) {
            val previous = into[text]
            if (previous == null || score > previous) {
                into[text] = score
            }
        }

        internal fun isLatinInput(normalized: String): Boolean {
            var sawLetter = false
            for (char in normalized) {
                when (char) {
                    ' ' -> Unit
                    in 'a'..'z' -> sawLetter = true
                    else -> return false
                }
            }
            return sawLetter
        }
    }
}
