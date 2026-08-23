package com.myanglish.keyboard.engine

/**
 * One suggestion produced by [SuggestionEngine].
 *
 * [score] is a deterministic rank key only (see [Ranker] and exact
 * whole-word hits at 1.0). It is not a probability or confidence.
 */
data class Candidate(
    val text: String,
    val score: Double,
)
