package com.myanglish.keyboard.engine

/**
 * Conservative Myanmar-script detection for pass-through.
 * Phase 3 does not attempt mixed-script conversion.
 */
internal object MyanmarScript {

    fun containsMyanmar(text: String): Boolean = text.any { it.isMyanmar() }

    private fun Char.isMyanmar(): Boolean {
        val code = this.code
        return code in 0x1000..0x109F || // Myanmar
            code in 0xAA60..0xAA7F || // Myanmar Extended-A
            code in 0xA9E0..0xA9FF // Myanmar Extended-B
    }
}
