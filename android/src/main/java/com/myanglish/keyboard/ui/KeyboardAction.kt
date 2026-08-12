package com.myanglish.keyboard.ui

sealed class KeyboardAction {
    data class CommitText(val text: String) : KeyboardAction()
    data object Backspace : KeyboardAction()
    data object Enter : KeyboardAction()
    data object Mode : KeyboardAction()
}
