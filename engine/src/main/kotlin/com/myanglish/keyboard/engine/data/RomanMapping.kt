package com.myanglish.keyboard.engine.data

internal enum class MappingKind {
    CANONICAL,
    VARIANT,
}

/**
 * How strongly we treat a development mapping when ranking.
 * This is a rank input, not a probability.
 */
internal enum class MappingConfidence {
    HIGH,
    NORMAL,
}

/**
 * One data-driven Myanglish pattern → Myanmar token.
 *
 * Add rows in [DevelopmentMappings]; do not add `if (input == …)` branches.
 */
internal data class RomanMapping(
    val name: String,
    val pattern: String,
    val myanmar: String,
    val kind: MappingKind,
    val canonicalName: String,
    val standalone: Boolean,
    val confidence: MappingConfidence,
    val note: String,
    val category: String = "",
    val source: String = SOURCE_PROJECT,
)

internal object MappingSource {
    const val PROJECT = "project"
    const val MOW = "mow"
}

/** Compatibility alias used in default arguments. */
internal const val SOURCE_PROJECT = MappingSource.PROJECT

internal object MappingCategory {
    const val GREETING = "greeting"
    const val PRONOUN = "pronoun"
    const val FAMILY = "family"
    const val QUESTION = "question"
    const val VERB = "verb"
    const val ADJECTIVE = "adjective"
    const val NOUN = "noun"
    const val FOOD = "food"
    const val DRINK = "drink"
    const val SCHOOL = "school"
    const val WORK = "work"
    const val TECH = "tech"
    const val TRAVEL = "travel"
    const val PLACE = "place"
    const val SHOPPING = "shopping"
    const val TIME = "time"
    const val NUMBER = "number"
    const val WEATHER = "weather"
    const val EMOTION = "emotion"
    const val HEALTH = "health"
    const val PARTICLE = "particle"
    const val CHAT = "chat"
    const val PHRASE = "phrase"
    const val ADVERB = "adverb"
    const val COLOR = "color"
    const val ANIMAL = "animal"
    const val PLANT = "plant"
    const val SPORT = "sport"
    const val MUSIC = "music"
    const val HOBBY = "hobby"
    const val FINANCE = "finance"
    const val RELIGION = "religion"
    const val EMERGENCY = "emergency"
    const val COUNTRY = "country"
    const val FRUIT = "fruit"
    const val VEGETABLE = "vegetable"
    const val CLOTHING = "clothing"
    const val BODY = "body"
    const val GAME = "game"
    const val SOCIAL = "social"
    const val JOB = "job"
    const val CULTURE = "culture"
    const val HOUSEHOLD = "household"
}

internal fun canonicalMapping(
    name: String,
    pattern: String,
    myanmar: String,
    note: String,
    standalone: Boolean,
    category: String,
    confidence: MappingConfidence = MappingConfidence.HIGH,
    source: String = SOURCE_PROJECT,
) = RomanMapping(
    name = name,
    pattern = pattern,
    myanmar = myanmar,
    kind = MappingKind.CANONICAL,
    canonicalName = name,
    standalone = standalone,
    confidence = confidence,
    note = note,
    category = category,
    source = source,
)

internal fun variantMapping(
    name: String,
    pattern: String,
    canonicalName: String,
    myanmar: String,
    note: String,
    category: String,
    standalone: Boolean = false,
    confidence: MappingConfidence = MappingConfidence.HIGH,
    source: String = SOURCE_PROJECT,
) = RomanMapping(
    name = name,
    pattern = pattern,
    myanmar = myanmar,
    kind = MappingKind.VARIANT,
    canonicalName = canonicalName,
    standalone = standalone,
    confidence = confidence,
    note = note,
    category = category,
    source = source,
)
