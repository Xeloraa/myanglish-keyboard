package com.myanglish.keyboard.engine.data

/**
 * Phase 5B everyday development vocabulary.
 *
 * Hand-curated rows only. Uncertain spellings are omitted, not guessed.
 * Short tokens that would let unknown English segment (`ma`, `la`, `a`,
 * `beh`, `ba`, `ko`) are intentionally absent.
 */
internal object VocabMappings {

    val all: List<RomanMapping> = listOf(
        // --- Greetings / replies ---
        canonicalMapping("hote", "hote", DevLexicon.HOTE, "yes / that's right", true, MappingCategory.GREETING),
        canonicalMapping("hoteke", "hoteke", DevLexicon.HOTEKE, "yes (polite)", true, MappingCategory.GREETING),
        canonicalMapping("mahote", "mahote", DevLexicon.MAHOTE, "no / not so; whole word (ma is not a token)", true, MappingCategory.GREETING),
        canonicalMapping("mashi", "mashi", DevLexicon.MASHI, "not present / don't have; whole word", true, MappingCategory.GREETING),

        // --- Pronouns / people ---
        canonicalMapping("thu", "thu", DevLexicon.THU, "he / she / person", true, MappingCategory.PRONOUN),
        canonicalMapping("doh", "doh", DevLexicon.DOH, "plural marker; incomplete alone", false, MappingCategory.PRONOUN),
        canonicalMapping("thudoh", "thudoh", DevLexicon.THUDOH, "they", true, MappingCategory.PRONOUN),
        canonicalMapping("ngadoh", "ngadoh", DevLexicon.NGADOH, "we (informal)", true, MappingCategory.PRONOUN),
        canonicalMapping("min", "min", DevLexicon.MIN, "you (informal)", true, MappingCategory.PRONOUN),
        canonicalMapping("lu", "lu", DevLexicon.LU, "person", true, MappingCategory.PRONOUN),
        canonicalMapping("kale", "kale", DevLexicon.KALE, "child; whole word", true, MappingCategory.PRONOUN),
        canonicalMapping("aphay", "aphay", DevLexicon.APHAY, "father", true, MappingCategory.PRONOUN),
        canonicalMapping("amay", "amay", DevLexicon.AMAY, "mother", true, MappingCategory.PRONOUN),
        canonicalMapping("meinma", "meinma", DevLexicon.MEINMA, "woman", true, MappingCategory.PRONOUN),

        // --- Common questions (whole phrases; beh/ba omitted so beh+mar cannot become ဘယ်မာ) ---
        canonicalMapping("behmar", "behmar", DevLexicon.BEHMAR, "where", true, MappingCategory.QUESTION),
        canonicalMapping("behlo", "behlo", DevLexicon.BEHLO, "how", true, MappingCategory.QUESTION),
        canonicalMapping("belauk", "belauk", DevLexicon.BELAUK, "how much / how many", true, MappingCategory.QUESTION),
        canonicalMapping("bale", "bale", DevLexicon.BALE, "what (spoken)", true, MappingCategory.QUESTION),

        // --- Common verbs ---
        canonicalMapping("lote", "lote", DevLexicon.LOTE, "do", true, MappingCategory.VERB),
        canonicalMapping("thi", "thi", DevLexicon.THI, "know", true, MappingCategory.VERB),
        canonicalMapping("tway", "tway", DevLexicon.TWAY, "meet / see", true, MappingCategory.VERB),
        canonicalMapping("nain", "nain", DevLexicon.NAIN, "can / be able", true, MappingCategory.VERB),
        canonicalMapping("pyay", "pyay", DevLexicon.PYAY, "run", true, MappingCategory.VERB),
        canonicalMapping("win", "win", DevLexicon.WIN, "enter", true, MappingCategory.VERB),
        canonicalMapping("htwat", "htwat", DevLexicon.HTWAT, "exit / leave", true, MappingCategory.VERB),
        canonicalMapping("chin", "chin", DevLexicon.CHIN, "want to", true, MappingCategory.VERB),
        canonicalMapping("pay", "pay", DevLexicon.PAY, "give", true, MappingCategory.VERB),
        canonicalMapping("khaw", "khaw", DevLexicon.KHAW, "call", true, MappingCategory.VERB),
        canonicalMapping("pyit", "pyit", DevLexicon.PYIT, "happen / be", true, MappingCategory.VERB),
        canonicalMapping("aung", "aung", DevLexicon.AUNG, "succeed / so that", true, MappingCategory.VERB),

        // --- Common adjectives ---
        canonicalMapping("sote", "sote", DevLexicon.SOTE, "bad", true, MappingCategory.ADJECTIVE),
        canonicalMapping("gyi", "gyi", DevLexicon.GYI, "big", true, MappingCategory.ADJECTIVE),
        canonicalMapping("hla", "hla", DevLexicon.HLA, "beautiful", true, MappingCategory.ADJECTIVE),
        canonicalMapping("aye", "aye", DevLexicon.AYE, "cool / cold", true, MappingCategory.ADJECTIVE),
        canonicalMapping("taw", "taw", DevLexicon.TAW, "capable / decent", true, MappingCategory.ADJECTIVE),

        // --- Everyday nouns ---
        canonicalMapping("ein", "ein", DevLexicon.EIN, "house / home", true, MappingCategory.NOUN),
        canonicalMapping("karr", "karr", DevLexicon.KARR, "car", true, MappingCategory.NOUN),
        canonicalMapping("phone", "phone", DevLexicon.PHONE, "phone", true, MappingCategory.NOUN),
        canonicalMapping("yay", "yay", DevLexicon.YAY, "water", true, MappingCategory.NOUN),
        canonicalMapping("zay", "zay", DevLexicon.ZAY, "market (U+1008 ဈ)", true, MappingCategory.NOUN),
        canonicalMapping("alote", "alote", DevLexicon.ALOTE, "work / job; whole word (a is not a token)", true, MappingCategory.NOUN),
        canonicalMapping("pwe", "pwe", DevLexicon.PWE, "event / gathering", true, MappingCategory.NOUN),
        canonicalMapping("saroke", "saroke", DevLexicon.SAROKE, "book; whole word (not sar+oke)", true, MappingCategory.NOUN),
        canonicalMapping("pan", "pan", DevLexicon.PAN, "flower", true, MappingCategory.NOUN),
        canonicalMapping("kyaung", "kyaung", DevLexicon.KYAUNG, "school", true, MappingCategory.NOUN),
        canonicalMapping("hsay", "hsay", DevLexicon.HSAY, "medicine", true, MappingCategory.NOUN),
        canonicalMapping("myo", "myo", DevLexicon.MYO, "town / city", true, MappingCategory.NOUN),

        // --- Food / drinks ---
        canonicalMapping("htamin", "htamin", DevLexicon.HTAMIN, "rice / meal", true, MappingCategory.FOOD),
        canonicalMapping("athar", "athar", DevLexicon.ATHAR, "meat", true, MappingCategory.FOOD),
        canonicalMapping("laphet", "laphet", DevLexicon.LAPHET, "tea leaf", true, MappingCategory.FOOD),
        canonicalMapping("noh", "noh", DevLexicon.NOH, "milk", true, MappingCategory.FOOD),
        canonicalMapping("athi", "athi", DevLexicon.ATHI, "fruit", true, MappingCategory.FOOD),
        canonicalMapping("kyat", "kyat", DevLexicon.KYAT, "chicken", true, MappingCategory.FOOD),
        canonicalMapping("tharr", "tharr", DevLexicon.THARR, "son / flesh (also ကြက်သား piece)", true, MappingCategory.FOOD),

        // --- Places / directions ---
        canonicalMapping("yangon", "yangon", DevLexicon.YANGON, "Yangon", true, MappingCategory.PLACE),
        canonicalMapping("mandalay", "mandalay", DevLexicon.MANDALAY, "Mandalay (virama stack)", true, MappingCategory.PLACE),
        canonicalMapping("bamar", "bamar", DevLexicon.BAMAR, "Bamar / Burmese", true, MappingCategory.PLACE),
        canonicalMapping("ashae", "ashae", DevLexicon.ASHAE, "east / front", true, MappingCategory.PLACE),
        canonicalMapping("auk", "auk", DevLexicon.AUK, "below / down", true, MappingCategory.PLACE),
        canonicalMapping("nauk", "nauk", DevLexicon.NAUK, "behind / after", true, MappingCategory.PLACE),
        canonicalMapping("athet", "athet", DevLexicon.ATHET, "above", true, MappingCategory.PLACE),
        canonicalMapping("htae", "htae", DevLexicon.HTAE, "inside", true, MappingCategory.PLACE),
        canonicalMapping("lan", "lan", DevLexicon.LAN, "road", true, MappingCategory.PLACE),
        canonicalMapping("pyi", "pyi", DevLexicon.PYI, "country", true, MappingCategory.PLACE),

        // --- Time / basic numbers ---
        canonicalMapping("akhu", "akhu", DevLexicon.AKHU, "now", true, MappingCategory.TIME),
        canonicalMapping("nayi", "nayi", DevLexicon.NAYI, "hour", true, MappingCategory.TIME),
        canonicalMapping("minit", "minit", DevLexicon.MINIT, "minute", true, MappingCategory.TIME),
        canonicalMapping("manay", "manay", DevLexicon.MANAY, "yesterday (day stem)", true, MappingCategory.TIME),
        canonicalMapping("ka", "ka", DevLexicon.KA, "time particle in မနေ့က; incomplete alone", false, MappingCategory.TIME),
        canonicalMapping("manayka", "manayka", DevLexicon.MANAYKA, "yesterday", true, MappingCategory.TIME),
        canonicalMapping("manek", "manek", DevLexicon.MANEK, "morning", true, MappingCategory.TIME),
        canonicalMapping("manekphyat", "manekphyat", DevLexicon.MANEKPHYAT, "tomorrow", true, MappingCategory.TIME),
        canonicalMapping("pyan", "pyan", DevLexicon.PYAN, "return / again", true, MappingCategory.TIME),
        canonicalMapping("tit", "tit", DevLexicon.TIT, "one", true, MappingCategory.TIME),
        canonicalMapping("hnit", "hnit", DevLexicon.HNIT, "two / year", true, MappingCategory.TIME),
        canonicalMapping("thone", "thone", DevLexicon.THONE, "three", true, MappingCategory.TIME),
        canonicalMapping("lay", "lay", DevLexicon.LAY, "four", true, MappingCategory.TIME),
        canonicalMapping("ngarr", "ngarr", DevLexicon.NGARR, "five (not informal ငါ)", true, MappingCategory.TIME),
        canonicalMapping("chauk", "chauk", DevLexicon.CHAUK, "six", true, MappingCategory.TIME),
        canonicalMapping("kuhnit", "kuhnit", DevLexicon.KUHNIT, "seven; whole word", true, MappingCategory.TIME),
        canonicalMapping("shite", "shite", DevLexicon.SHITE, "eight (not the English slur)", true, MappingCategory.TIME),
        canonicalMapping("koe", "koe", DevLexicon.KOE, "nine (ko omitted: conflicts with ကို)", true, MappingCategory.TIME),

        // --- Politeness / spoken particles ---
        canonicalMapping("naw", "naw", DevLexicon.NAW, "softener / right?", true, MappingCategory.PARTICLE),
        canonicalMapping("mal", "mal", DevLexicon.MAL, "irrealis မယ်; incomplete alone", false, MappingCategory.PARTICLE),
        canonicalMapping("pi", "pi", DevLexicon.PI, "perfective ပြီ; incomplete alone", false, MappingCategory.PARTICLE),
        canonicalMapping("ke", "ke", DevLexicon.KE, "polite coda in ဟုတ်ကဲ့; incomplete alone", false, MappingCategory.PARTICLE),

        // --- Documented spelling variants (weaker rank than canonical) ---
        variantMapping("sarr", "sarr", "sar", DevLexicon.SAR, "doubled final r on eat", MappingCategory.VERB, standalone = true),
        variantMapping("ngar", "ngar", "nga", DevLexicon.NGA, "optional final r on informal I", MappingCategory.PRONOUN, standalone = true),
        variantMapping("minn", "minn", "min", DevLexicon.MIN, "doubled n on informal you", MappingCategory.PRONOUN, standalone = true),
        variantMapping("tamin", "tamin", "htamin", DevLexicon.HTAMIN, "dropped initial h on rice", MappingCategory.FOOD, standalone = true),
        variantMapping("kar", "kar", "karr", DevLexicon.KARR, "dropped final r on car", MappingCategory.NOUN, standalone = true),
        variantMapping("atharr", "atharr", "athar", DevLexicon.ATHAR, "doubled final r on meat", MappingCategory.FOOD, standalone = true),
        variantMapping("aku", "aku", "akhu", DevLexicon.AKHU, "dropped h on now", MappingCategory.TIME, standalone = true),
        variantMapping("balo", "balo", "behlo", DevLexicon.BEHLO, "reduced vowel spelling of how", MappingCategory.QUESTION, standalone = true),
        variantMapping("ballae", "ballae", "bale", DevLexicon.BALE, "ae spelling of spoken what", MappingCategory.QUESTION, standalone = true),
        variantMapping("kyoung", "kyoung", "kyaung", DevLexicon.KYAUNG, "ou/au vowel spelling of school", MappingCategory.NOUN, standalone = true),
    )
}
