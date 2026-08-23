package com.myanglish.keyboard.engine

import com.myanglish.keyboard.engine.data.MappingConfidence
import com.myanglish.keyboard.engine.data.MappingKind
import com.myanglish.keyboard.engine.data.RomanMapping
import kotlin.math.max

/**
 * Deterministic rank keys. Not probabilities and not linguistic confidence.
 *
 * Assembly score:
 * - base 0.90 if every piece is canonical, else 0.80
 * - minus 0.01 for each variant after the first
 * - minus 0.005 for each syllable beyond two
 * - minus 0.02 for each NORMAL-confidence piece (e.g. chat `tl`)
 *
 * Exact whole-word hits stay at 1.0 (see [MyanglishEngine.exactMatchScore]).
 * Same Myanmar text keeps the higher key. Ties break on UTF-16 text order.
 */
internal object Ranker {

    fun scoreAssembly(syllables: List<RomanMapping>): Double {
        val variantCount = syllables.count { it.kind == MappingKind.VARIANT }
        val weakCount = syllables.count { it.confidence == MappingConfidence.NORMAL }
        val base = if (variantCount == 0) {
            MyanglishEngine.SCORE_CANONICAL_SEGMENTS
        } else {
            MyanglishEngine.SCORE_VARIANT_SEGMENTS
        }
        val extraVariants = max(0, variantCount - if (variantCount > 0) 1 else 0)
        val extraSyllables = max(0, syllables.size - 2)
        return base - 0.01 * extraVariants - 0.005 * extraSyllables - 0.02 * weakCount
    }
}
