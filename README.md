# Myanglish

An experimental keyboard for typing Burmese using Latin characters. The current implementation targets Android; the language engine is independent of Android.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/keyboard-dark.svg">
  <img alt="Schematic of Latin keyboard input and the offline engine producing ranked Burmese Unicode candidates." src="docs/figures/keyboard-light.svg" width="760">
</picture>

<sub>Keyboard and engine schematic, not a device screenshot · Full-size: <a href="docs/figures/keyboard-light.svg">light</a> / <a href="docs/figures/keyboard-dark.svg">dark</a> · <a href="docs/figures/draw_keyboard.cjs">source</a></sub>

Latin input → normalise → dictionary lookup and token search → rank Burmese Unicode candidates.

`mingalarpar` → မင်္ဂလာပါ

[Language engine](engine/README.md) · [MyanglishNorm research](research/README.md) · [Build and test](#build)


## Current status

Keyboard UI: Phase 5A — keyboard usability (letters + symbols, light/dark colors).

The [engine documentation](engine/README.md) separately records Phase 6/6B vocabulary development. The [research infrastructure](research/README.md) has no collected human participant data yet.

The engine is still a small development model. Physical-device testing has **not** been done.

## Completed

- Android IME shell and custom Canvas QWERTY keyboard
- Letters layout and a basic Numbers/Symbols layout (`123` / `ABC`)
- Offline `:engine` + composing buffer + candidate bar
- Safe composing when numbers or punctuation are typed
- Shift / caps lock on the letters layout
- Light and dark keyboard colors
- No INTERNET permission

## Planned

- Full Burmese Unicode keyboard
- Haptics / key sound
- Real Myanglish datasets (not selected yet)
- Mixed English/Myanglish policy
- Android release, then iOS / macOS / Windows

## Project layout

```
engine/     Pure Kotlin/JVM language engine (no Android imports)
android/    Android IME, layouts, candidate bar, setup screen
research/   MyanglishNorm research infrastructure (no official dataset yet)
```

See [engine/README.md](engine/README.md) for the linguistic model.

See [research/README.md](research/README.md) for MyanglishNorm (schema, splits, metrics). There is no official human dataset yet.

## Keyboard modes

Two layouts only:

**Letters** (mode key `123`)

```
Q W E R T Y U I O P
A S D F G H J K L
⇧ Z X C V B N M ⌫
123  ,  space  .  ↵
```

**Symbols** (mode key `ABC`)

```
1 2 3 4 5 6 7 8 9 0
! @ # $ % & * ( ) ?
- _ + = / \ : ; ' "
ABC  ,  <  space  >  .  ⌫  ↵
```

`123` and `ABC` switch layouts. They do not insert text and do not clear composing.

## Composing

```
letter keys → composing buffer → setComposingText(Latin)
            → MyanglishEngine.suggest(buffer)
            → candidate bar
```

| Key | While composing | Otherwise |
|-----|-----------------|-----------|
| Letters | Append to buffer, update candidates | — |
| Candidate tap | Commit that Burmese, clear buffer | — |
| Space | Top candidate if any, else typed Latin, then a space | Insert space |
| Enter | Same commit as Space (no extra space), then editor action / newline | Existing Enter |
| Number or punctuation | Same commit as Space (no extra space), then that character | Insert the character |
| Backspace | Delete last Latin code point; refresh candidates | Delete selection or one UTF-16 unit |
| `123` / `ABC` | Switch layout only | Switch layout only |
| Field / app switch | `finishComposingText()` keeps typed Latin; reset to Letters | — |

Shift on Letters: off → one-shot → caps lock → off. Symbols do not use Shift.

The IME never invents Burmese when the engine returns no candidates (`hello`, `github`).

## Limitations

- Not production-ready
- No Burmese Unicode key page
- No extra symbol pages, haptics, or key sounds
- Landscape uses a shorter keyboard (`180dp`); many screen sizes are untested
- Some editors may desync the composing span
- Device behavior is unverified

## Build

Requires JDK 17+ and the Android SDK.

```powershell
cd "Myanglish Keyboard"
.\gradlew.bat :engine:test
.\gradlew.bat :android:testDebugUnitTest
.\gradlew.bat :android:assembleDebug --max-workers=2
```

Debug APK: `android/build/outputs/apk/debug/android-debug.apk`

## Install and enable

1. Install the APK (`adb install -r …` or open the file on the phone).
2. Open **Myanglish Keyboard**.
3. Tap **Enable Keyboard**, turn the IME on, accept the system warning.
4. Tap **Switch Keyboard** and select **Myanglish Keyboard**.
5. Type in another app.

## Manual device checklist

**DEVICE TESTING REQUIRED.** None of these have been run on a phone in this workspace.

1. Switch between Letters (`123`) and Symbols (`ABC`).
2. Type numbers.
3. Type punctuation.
4. Return to Letters with `ABC`.
5. Test Shift (one-shot uppercase).
6. Test Caps Lock (second Shift tap).
7. Test Backspace.
8. Test Enter.
9. Type Myanglish (`mingalarpar`) then punctuation — candidate or Latin should commit, then the mark.
10. Test dark mode (keyboard keys and candidate bar readable).
11. Test switching applications mid-compose.
