package com.myanglish.keyboard.ime

import android.inputmethodservice.InputMethodService
import android.view.View
import android.view.inputmethod.EditorInfo
import android.view.inputmethod.InputConnection
import com.myanglish.keyboard.R
import com.myanglish.keyboard.ui.KeyboardAction
import com.myanglish.keyboard.ui.QwertyKeyboardView

/**
 * Day 1 Latin QWERTY IME. Commits characters through [InputConnection] only.
 * Myanglish / Burmese / dictionary come in later days.
 */
class MyanglishImeService : InputMethodService(), QwertyKeyboardView.Listener {

    private var keyboardView: QwertyKeyboardView? = null

    override fun onCreateInputView(): View {
        val root = layoutInflater.inflate(R.layout.input_view, null)
        keyboardView = root.findViewById<QwertyKeyboardView>(R.id.keyboard_view).also {
            it.listener = this
        }
        return root
    }

    override fun onStartInputView(info: EditorInfo?, restarting: Boolean) {
        super.onStartInputView(info, restarting)
        keyboardView?.resetShiftState()
    }

    override fun onKeyboardAction(action: KeyboardAction) {
        val ic: InputConnection = currentInputConnection ?: return
        when (action) {
            is KeyboardAction.CommitText -> {
                ic.commitText(action.text, 1)
            }
            KeyboardAction.Backspace -> {
                // deleteSurroundingText handles both selection and single-char delete.
                val selected = ic.getSelectedText(0)
                if (!selected.isNullOrEmpty()) {
                    ic.commitText("", 1)
                } else {
                    ic.deleteSurroundingText(1, 0)
                }
            }
            KeyboardAction.Enter -> {
                val editorInfo = currentInputEditorInfo
                val actionId = editorInfo?.imeOptions?.and(EditorInfo.IME_MASK_ACTION)
                    ?: EditorInfo.IME_ACTION_NONE
                val noEnterAction =
                    (editorInfo?.imeOptions?.and(EditorInfo.IME_FLAG_NO_ENTER_ACTION)) != 0

                if (!noEnterAction &&
                    actionId != EditorInfo.IME_ACTION_NONE &&
                    actionId != EditorInfo.IME_ACTION_UNSPECIFIED
                ) {
                    ic.performEditorAction(actionId)
                } else {
                    ic.commitText("\n", 1)
                }
            }
            KeyboardAction.Mode -> {
                // Non-functional on Day 1 — visible "EN" indicator only.
            }
        }
    }
}
