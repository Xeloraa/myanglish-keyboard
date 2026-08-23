package com.myanglish.keyboard.engine

import com.myanglish.keyboard.engine.data.RomanMapping
import com.myanglish.keyboard.engine.data.TransliterationTable

/**
 * Bounded search for every way to consume a Latin token using the table.
 *
 * Deterministic: mappings are tried longest-first, then by name.
 * Caps: [MAX_TOKEN_LENGTH], [MAX_SEGMENTS], [MAX_PATHS_AT_INDEX].
 *
 * An empty result means the token cannot be fully consumed — the engine
 * must not fabricate Burmese from the leftover.
 */
internal class SyllableSegmenter(
    table: TransliterationTable,
) {
    private val byLongest: List<RomanMapping> = table.mappings
        .sortedWith(
            compareByDescending<RomanMapping> { it.pattern.length }
                .thenBy { it.name },
        )

    fun segmentAll(token: String): List<List<RomanMapping>> {
        if (token.isEmpty() || token.length > MAX_TOKEN_LENGTH) return emptyList()

        val pathsAt = Array(token.length + 1) { ArrayList<List<RomanMapping>>() }
        pathsAt[0].add(emptyList())

        for (index in 0 until token.length) {
            val incoming = pathsAt[index]
            if (incoming.isEmpty()) continue
            if (incoming.size > MAX_PATHS_AT_INDEX) {
                incoming.subList(MAX_PATHS_AT_INDEX, incoming.size).clear()
            }
            val rest = token.substring(index)
            for (mapping in byLongest) {
                if (mapping.pattern.isEmpty() || !rest.startsWith(mapping.pattern)) continue
                val next = index + mapping.pattern.length
                val bucket = pathsAt[next]
                for (path in incoming) {
                    if (path.size >= MAX_SEGMENTS) continue
                    if (bucket.size >= MAX_PATHS_AT_INDEX) break
                    bucket.add(path + mapping)
                }
            }
        }
        return pathsAt[token.length]
    }

    private companion object {
        const val MAX_TOKEN_LENGTH = 48
        const val MAX_SEGMENTS = 8
        const val MAX_PATHS_AT_INDEX = 8
    }
}
