package com.myanglish.keyboard.engine

import java.util.Locale

/**
 * Deterministic Phase 1 input cleanup. Not a linguistic normalizer.
 *
 * Current rules:
 * - trim leading and trailing whitespace
 * - collapse any internal whitespace run to a single ASCII space
 * - lowercase with [Locale.ROOT] (Latin case only; Myanmar has no case)
 *
 * What this does **not** do:
 * - strip or rewrite punctuation
 * - remove spaces inside a token (`mingalar par` stays two tokens)
 * - apply Myanglish spelling variants or syllable rules
 * - alter Myanmar code points (they are not case-mapped)
 */
object Normalizer {

    private val whitespace = Regex("\\s+")

    fun normalize(input: String): String {
        val collapsed = input.trim().replace(whitespace, " ")
        if (collapsed.isEmpty()) return ""
        return collapsed.lowercase(Locale.ROOT)
    }
}
