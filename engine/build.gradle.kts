plugins {
    id("org.jetbrains.kotlin.jvm")
}

kotlin {
    jvmToolchain(17)
}

// Pure Kotlin engine module — no Android dependencies.
// Day 1: structure only. Normalizer, SyllableSplitter, DictionaryTrie,
// Ranker, and MyanmarSyllableAssembler will live here.
