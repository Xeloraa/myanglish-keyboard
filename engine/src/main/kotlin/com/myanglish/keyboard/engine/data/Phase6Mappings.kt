package com.myanglish.keyboard.engine.data

import com.myanglish.keyboard.engine.data.phase6.Phase6BatchA
import com.myanglish.keyboard.engine.data.phase6.Phase6BatchB
import com.myanglish.keyboard.engine.data.phase6.Phase6BatchC
import com.myanglish.keyboard.engine.data.phase6.Phase6BatchD
import com.myanglish.keyboard.engine.data.phase6.Phase6BatchE
import com.myanglish.keyboard.engine.data.phase6.Phase6BatchF

/**
 * Phase 6 / 6B everyday lexicon batches.
 *
 * Rows stay data. Algorithm code does not hard-code these words.
 */
internal object Phase6Mappings {
    val all: List<RomanMapping> =
        Phase6BatchA.rows + Phase6BatchB.rows + Phase6BatchC.rows +
            Phase6BatchD.rows + Phase6BatchE.rows + Phase6BatchF.rows
}
