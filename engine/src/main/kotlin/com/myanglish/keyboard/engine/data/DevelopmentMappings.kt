package com.myanglish.keyboard.engine.data

import com.myanglish.keyboard.engine.data.mow.MowMappings

/**
 * Hand-curated development vocabulary.
 *
 * This is **not** Myanglish-as-standard and **not** copied from an official
 * romanization. Each row is an explicit, testable mapping we chose because
 * it is commonly typed, or because it is a small justified spelling variant.
 *
 * Uncertain spellings are omitted rather than guessed.
 * Everyday Phase 5B rows live in [VocabMappings]; this file keeps the
 * original Phase 3 core so those examples stay stable.
 * Third-party MOW rows are appended last and never replace these lists.
 */
internal object DevelopmentMappings {

    private val core: List<RomanMapping> = listOf(
        // --- Greetings / well-being ---
        canonicalMapping("mingalar", "mingalar", DevLexicon.MINGALAR, "greeting stem", true, MappingCategory.GREETING),
        canonicalMapping("nay", "nay", DevLexicon.NAY, "stay / sun / day", true, MappingCategory.GREETING),
        canonicalMapping("kaung", "kaung", DevLexicon.KAUNG, "good", true, MappingCategory.ADJECTIVE),
        canonicalMapping("lar", "lar", DevLexicon.LAR, "question particle", false, MappingCategory.PARTICLE),

        // --- Politeness ---
        canonicalMapping("par", "par", DevLexicon.PAR, "polite particle", false, MappingCategory.PARTICLE),
        canonicalMapping("kyay", "kyay", DevLexicon.KYAY, "thanks stem; incomplete alone", false, MappingCategory.PARTICLE),
        canonicalMapping("zu", "zu", DevLexicon.ZU, "thanks coda; incomplete alone", false, MappingCategory.PARTICLE),

        // --- Country name pieces (also a whole-word mapping) ---
        canonicalMapping("myan", "myan", DevLexicon.MYAN, "first half of myanmar", false, MappingCategory.PLACE),
        canonicalMapping("mar", "mar", DevLexicon.MAR, "second half of myanmar", false, MappingCategory.PLACE),
        canonicalMapping("myanmar", "myanmar", DevLexicon.MYANMAR, "whole-word country name", true, MappingCategory.PLACE),

        // --- Everyday verbs ---
        canonicalMapping("sar", "sar", DevLexicon.SAR, "eat", true, MappingCategory.VERB),
        canonicalMapping("thwa", "thwa", DevLexicon.THWA, "go", true, MappingCategory.VERB),
        canonicalMapping("pyaw", "pyaw", DevLexicon.PYAW, "speak", true, MappingCategory.VERB),

        // --- Pronouns / address ---
        canonicalMapping("nga", "nga", DevLexicon.NGA, "I / me (informal)", true, MappingCategory.PRONOUN),
        canonicalMapping("khin", "khin", DevLexicon.KHIN, "khin of khinbyar", true, MappingCategory.PRONOUN),
        canonicalMapping("byar", "byar", DevLexicon.BYAR, "polite address particle", false, MappingCategory.PRONOUN),
        canonicalMapping("khinbyar", "khinbyar", DevLexicon.KHINBYAR, "you (polite)", true, MappingCategory.PRONOUN),
        canonicalMapping("shin", "shin", DevLexicon.SHIN, "you (polite, often feminine)", true, MappingCategory.PRONOUN),

        // --- Informal realis / copula ---
        canonicalMapping("tal", "tal", DevLexicon.TAL, "spoken တယ်", true, MappingCategory.PARTICLE),

        // --- Variants (each has a documented typing reason) ---
        variantMapping("kyae", "kyae", "kyay", DevLexicon.KYAY, "ay/ae vowel spelling of kyay", MappingCategory.PARTICLE),
        variantMapping("chey", "chey", "kyay", DevLexicon.KYAY, "ky/ch onset spelling of kyay", MappingCategory.PARTICLE),
        variantMapping("bar", "bar", "par", DevLexicon.PAR, "p/b spelling of polite particle", MappingCategory.PARTICLE),
        variantMapping("mingala", "mingala", "mingalar", DevLexicon.MINGALAR, "dropped-r greeting stem", MappingCategory.GREETING, standalone = true),
        variantMapping("thwar", "thwar", "thwa", DevLexicon.THWA, "optional final r on thwa", MappingCategory.VERB, standalone = true),
        variantMapping("lae", "lae", "lar", DevLexicon.LAR, "ay/ae spelling of question particle", MappingCategory.PARTICLE),
        variantMapping(
            name = "tl",
            pattern = "tl",
            canonicalName = "tal",
            myanmar = DevLexicon.TAL,
            note = "chat abbreviation of တယ်",
            category = MappingCategory.PARTICLE,
            standalone = true,
            confidence = MappingConfidence.NORMAL,
        ),
    )

    val all: List<RomanMapping> =
        core + VocabMappings.all + Phase6Mappings.all + MowMappings.rows
}
