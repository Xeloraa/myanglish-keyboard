package com.myanglish.keyboard.engine.data

/**
 * Compact Phase 6 table rows.
 *
 * Columns, tab-separated:
 *   pattern, myanmar, category, S|N, C|V, note, [canonicalName for V]
 *
 * S = standalone, N = not standalone, C = canonical, V = variant.
 * This is data, not `if (input == …)` logic.
 */
internal object Phase6Format {

    fun parse(table: String): List<RomanMapping> {
        return table.lineSequence().mapNotNull { raw ->
            val line = raw.trim()
            if (line.isEmpty() || line.startsWith("#")) return@mapNotNull null
            val parts = line.split('\t')
            require(parts.size >= 6) { "Phase 6 row needs 6+ columns: $line" }
            val pattern = parts[0].lowercase()
            val myanmar = parts[1]
            val category = parts[2]
            val standalone = parts[3] == "S"
            val kind = parts[4]
            val note = parts[5]
            require(pattern.all { it in 'a'..'z' }) { "pattern must be a-z: $pattern" }
            require(myanmar.any { it.code in 0x1000..0x109F }) { "myanmar missing Myanmar script: $pattern" }
            require(category.isNotBlank() && note.isNotBlank()) { "category/note required: $pattern" }
            when (kind) {
                "C" -> canonicalMapping(pattern, pattern, myanmar, note, standalone, category)
                "V" -> {
                    val canonicalName = parts.getOrNull(6)?.takeIf { it.isNotBlank() }
                        ?: error("variant $pattern needs canonicalName column")
                    variantMapping(pattern, pattern, canonicalName, myanmar, note, category, standalone)
                }
                else -> error("kind must be C or V: $line")
            }
        }.toList()
    }
}
