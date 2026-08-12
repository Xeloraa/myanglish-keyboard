package com.myanglish.keyboard.ui

import android.content.Context
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.Typeface
import android.util.AttributeSet
import android.util.TypedValue
import android.view.MotionEvent
import android.view.View
import androidx.core.content.ContextCompat
import com.myanglish.keyboard.R
import kotlin.math.min

/**
 * Custom QWERTY keyboard view (does not use deprecated KeyboardView).
 */
class QwertyKeyboardView @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : View(context, attrs, defStyleAttr) {

    interface Listener {
        fun onKeyboardAction(action: KeyboardAction)
    }

    var listener: Listener? = null

    private enum class KeyType {
        CHAR, SHIFT, BACKSPACE, SPACE, ENTER, MODE, COMMA, PERIOD
    }

    private data class KeySpec(
        val type: KeyType,
        val label: String,
        val code: Char? = null,
        val weight: Float = 1f
    )

    private data class KeyHit(
        val spec: KeySpec,
        val bounds: RectF
    )

    private val rows: List<List<KeySpec>> = listOf(
        listOf("Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P").map {
            KeySpec(KeyType.CHAR, it, it[0])
        },
        listOf("A", "S", "D", "F", "G", "H", "J", "K", "L").map {
            KeySpec(KeyType.CHAR, it, it[0])
        },
        listOf(
            KeySpec(KeyType.SHIFT, "⇧", weight = 1.4f)
        ) + listOf("Z", "X", "C", "V", "B", "N", "M").map {
            KeySpec(KeyType.CHAR, it, it[0])
        } + listOf(
            KeySpec(KeyType.BACKSPACE, "⌫", weight = 1.4f)
        ),
        listOf(
            KeySpec(KeyType.MODE, "EN", weight = 1.4f),
            KeySpec(KeyType.COMMA, ",", ',', weight = 1f),
            KeySpec(KeyType.SPACE, "space", weight = 4.5f),
            KeySpec(KeyType.PERIOD, ".", '.', weight = 1f),
            KeySpec(KeyType.ENTER, "↵", weight = 1.6f)
        )
    )

    private val keyHits = mutableListOf<KeyHit>()
    private val keyRect = RectF()

    private val keyPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.FILL }
    private val textPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        textAlign = Paint.Align.CENTER
        typeface = Typeface.create(Typeface.DEFAULT, Typeface.NORMAL)
    }

    private val colorKey = ContextCompat.getColor(context, R.color.key_background)
    private val colorKeyPressed = ContextCompat.getColor(context, R.color.key_background_pressed)
    private val colorSpecial = ContextCompat.getColor(context, R.color.key_special_background)
    private val colorSpecialPressed = ContextCompat.getColor(context, R.color.key_special_pressed)
    private val colorText = ContextCompat.getColor(context, R.color.key_text)

    private val horizontalPadding = dp(4f)
    private val verticalPadding = dp(4f)
    private val keyGap = dp(5f)
    private val keyRadius = dp(8f)

    private var shiftOn = false
    private var capsLock = false
    private var pressedKey: KeySpec? = null

    fun resetShiftState() {
        shiftOn = false
        capsLock = false
        invalidate()
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        keyHits.clear()

        val contentWidth = width - horizontalPadding * 2
        val contentHeight = height - verticalPadding * 2
        val rowCount = rows.size
        val rowHeight = (contentHeight - keyGap * (rowCount - 1)) / rowCount

        textPaint.color = colorText
        textPaint.textSize = min(rowHeight * 0.42f, dp(22f))

        var top = verticalPadding
        for (row in rows) {
            val totalWeight = row.sumOf { it.weight.toDouble() }.toFloat()
            var left = horizontalPadding
            for (spec in row) {
                val keyWidth = (contentWidth - keyGap * (row.size - 1)) * (spec.weight / totalWeight)
                keyRect.set(left, top, left + keyWidth, top + rowHeight)
                keyHits += KeyHit(spec, RectF(keyRect))
                drawKey(canvas, spec, keyRect)
                left += keyWidth + keyGap
            }
            top += rowHeight + keyGap
        }
    }

    private fun drawKey(canvas: Canvas, spec: KeySpec, bounds: RectF) {
        val isSpecial = spec.type != KeyType.CHAR &&
            spec.type != KeyType.COMMA &&
            spec.type != KeyType.PERIOD
        val pressed = pressedKey === spec
        keyPaint.color = when {
            pressed && isSpecial -> colorSpecialPressed
            pressed -> colorKeyPressed
            isSpecial -> colorSpecial
            else -> colorKey
        }
        canvas.drawRoundRect(bounds, keyRadius, keyRadius, keyPaint)

        val label = when (spec.type) {
            KeyType.CHAR -> {
                val c = spec.code ?: return
                if (isUppercase()) c.uppercaseChar().toString() else c.lowercaseChar().toString()
            }
            KeyType.SHIFT -> if (capsLock) "⇪" else "⇧"
            else -> spec.label
        }

        val textY = bounds.centerY() - (textPaint.descent() + textPaint.ascent()) / 2f
        // Slight emphasis when shift is active.
        textPaint.isFakeBoldText = (spec.type == KeyType.SHIFT && (shiftOn || capsLock)) ||
            spec.type == KeyType.MODE
        canvas.drawText(label, bounds.centerX(), textY, textPaint)
        textPaint.isFakeBoldText = false
    }

    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN, MotionEvent.ACTION_MOVE -> {
                val hit = findKey(event.x, event.y)
                val newPressed = hit?.spec
                if (newPressed !== pressedKey) {
                    pressedKey = newPressed
                    invalidate()
                }
                return true
            }
            MotionEvent.ACTION_UP -> {
                val hit = findKey(event.x, event.y)
                pressedKey = null
                invalidate()
                if (hit != null) {
                    handleKey(hit.spec)
                    performClick()
                }
                return true
            }
            MotionEvent.ACTION_CANCEL -> {
                pressedKey = null
                invalidate()
                return true
            }
        }
        return super.onTouchEvent(event)
    }

    override fun performClick(): Boolean {
        super.performClick()
        return true
    }

    private fun handleKey(spec: KeySpec) {
        when (spec.type) {
            KeyType.CHAR -> {
                val c = spec.code ?: return
                val out = if (isUppercase()) c.uppercaseChar() else c.lowercaseChar()
                listener?.onKeyboardAction(KeyboardAction.CommitText(out.toString()))
                if (shiftOn && !capsLock) {
                    shiftOn = false
                    invalidate()
                }
            }
            KeyType.COMMA, KeyType.PERIOD -> {
                listener?.onKeyboardAction(KeyboardAction.CommitText(spec.label))
                if (shiftOn && !capsLock) {
                    shiftOn = false
                    invalidate()
                }
            }
            KeyType.SPACE -> {
                listener?.onKeyboardAction(KeyboardAction.CommitText(" "))
            }
            KeyType.BACKSPACE -> {
                listener?.onKeyboardAction(KeyboardAction.Backspace)
            }
            KeyType.ENTER -> {
                listener?.onKeyboardAction(KeyboardAction.Enter)
            }
            KeyType.MODE -> {
                listener?.onKeyboardAction(KeyboardAction.Mode)
            }
            KeyType.SHIFT -> {
                when {
                    capsLock -> {
                        capsLock = false
                        shiftOn = false
                    }
                    shiftOn -> {
                        // Second tap while shifted → caps lock.
                        capsLock = true
                        shiftOn = true
                    }
                    else -> {
                        shiftOn = true
                    }
                }
                invalidate()
            }
        }
    }

    private fun isUppercase(): Boolean = shiftOn || capsLock

    private fun findKey(x: Float, y: Float): KeyHit? =
        keyHits.firstOrNull { it.bounds.contains(x, y) }

    private fun dp(value: Float): Float =
        TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, value, resources.displayMetrics)
}
