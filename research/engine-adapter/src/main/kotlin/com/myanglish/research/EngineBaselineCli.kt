package com.myanglish.research

import com.myanglish.keyboard.engine.MyanglishEngine
import java.io.File
import kotlin.system.exitProcess

/**
 * Thin instrumentation over the current [MyanglishEngine].
 *
 * Does not change ranking, scoring, or lexicon rows. Reads TSV
 * `id\tmyanglish` and writes prediction JSONL for the Python metrics.
 */
fun main(args: Array<String>) {
    if (args.size < 2) {
        System.err.println("usage: EngineBaselineCli <input.tsv> <output.jsonl>")
        exitProcess(2)
    }
    val input = File(args[0])
    val output = File(args[1])
    if (!input.isFile) {
        System.err.println("input TSV not found: ${input.path}")
        exitProcess(2)
    }
    output.parentFile?.mkdirs()

    val engine = MyanglishEngine()
    val lines = input.readLines(Charsets.UTF_8)
    if (lines.isEmpty()) {
        System.err.println("empty input TSV")
        exitProcess(2)
    }

    output.bufferedWriter(Charsets.UTF_8).use { writer ->
        lines.drop(1).forEach { raw ->
            if (raw.isBlank()) return@forEach
            val parts = raw.split("\t", limit = 2)
            if (parts.size < 2) {
                System.err.println("skipping malformed TSV row: $raw")
                return@forEach
            }
            val id = parts[0]
            val myanglish = parts[1]
            val started = System.nanoTime()
            val candidates = engine.suggest(myanglish, MyanglishEngine.DEFAULT_MAX_CANDIDATES)
            val latencyMs = (System.nanoTime() - started) / 1_000_000.0
            val candJson = candidates.mapIndexed { index, cand ->
                """{"text":${jsonString(cand.text)},"score":${cand.score},"rank":${index + 1}}"""
            }.joinToString(",")
            writer.appendLine(
                """{"id":${jsonString(id)},"myanglish":${jsonString(myanglish)},"candidates":[$candJson],"latency_ms":$latencyMs}""",
            )
        }
    }
}

internal fun jsonString(value: String): String {
    val escaped = buildString(value.length + 8) {
        value.forEach { ch ->
            when (ch) {
                '\\' -> append("\\\\")
                '"' -> append("\\\"")
                '\n' -> append("\\n")
                '\r' -> append("\\r")
                '\t' -> append("\\t")
                else -> append(ch)
            }
        }
    }
    return "\"$escaped\""
}
