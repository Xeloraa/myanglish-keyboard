package com.myanglish.keyboard.engine

import com.myanglish.keyboard.engine.data.RomanMapping
import com.myanglish.keyboard.engine.data.TransliterationTable

/**
 * Turns a fully Latin normalized string into zero or more assemblies.
 *
 * Spaces split tokens; each token must segment completely. Token paths
 * are combined with a bounded cartesian product. A path is accepted
 * only when it has two or more pieces, or a single [RomanMapping.standalone]
 * word. Particles such as `par` / `zu` therefore stay silent alone.
 */
internal class Transliterator(
    table: TransliterationTable,
) {
    private val segmenter = SyllableSegmenter(table)

    fun transliterate(normalizedLatin: String): List<AssembledCandidate> {
        val tokens = normalizedLatin.split(' ').filter { it.isNotEmpty() }
        if (tokens.isEmpty() || tokens.size > MAX_TOKENS) return emptyList()

        val perToken = tokens.map { token -> segmenter.segmentAll(token) }
        if (perToken.any { it.isEmpty() }) return emptyList()

        return combine(perToken).mapNotNull { syllables ->
            if (!isAcceptable(syllables)) return@mapNotNull null
            AssembledCandidate(
                text = syllables.joinToString("") { it.myanmar },
                score = Ranker.scoreAssembly(syllables),
            )
        }
    }

    private fun combine(
        perToken: List<List<List<RomanMapping>>>,
    ): List<List<RomanMapping>> {
        var acc = listOf(emptyList<RomanMapping>())
        for (options in perToken) {
            if (acc.isEmpty()) return emptyList()
            val next = ArrayList<List<RomanMapping>>(minOf(MAX_COMBOS, acc.size * options.size))
            for (prefix in acc) {
                for (option in options) {
                    if (next.size >= MAX_COMBOS) return next
                    next += prefix + option
                }
            }
            acc = next
        }
        return acc
    }

    private fun isAcceptable(syllables: List<RomanMapping>): Boolean {
        if (syllables.isEmpty()) return false
        if (syllables.size >= 2) return true
        return syllables.single().standalone
    }

    private companion object {
        const val MAX_TOKENS = 8
        const val MAX_COMBOS = 32
    }
}

internal data class AssembledCandidate(
    val text: String,
    val score: Double,
)
