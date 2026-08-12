# Myanglish

A cross-platform keyboard designed for natural Burmese Myanglish input.

## Current status

Day 1 — Android IME prototype

## Completed

- Android IME shell
- Custom QWERTY keyboard
- English typing
- Shift
- Backspace
- Space
- Enter
- Setup screen
- Non-functional EN mode key
- No INTERNET permission

## Planned

- Myanglish → Myanmar Unicode
- Candidate suggestions
- Mixed English/Myanglish typing
- Burmese Unicode keyboard
- Offline language engine
- Android release
- iOS
- macOS
- Windows

## Project layout

```
engine/     Pure Kotlin language engine (placeholder; no Android imports)
android/    Android IME app, keyboard UI, setup screen
```

## Build (Android debug APK)

Requires JDK 17+ and the Android SDK.

```powershell
cd "Myanglish Keyboard"
.\gradlew.bat :android:assembleDebug --max-workers=2
```

Debug APK output:

`android/build/outputs/apk/debug/android-debug.apk`

## Install and enable

1. Install the APK on a device (`adb install -r …` or open the file on the phone).
2. Open **Myanglish Keyboard**.
3. Tap **Enable Keyboard**, turn the IME on, and accept the system warning.
4. Tap **Switch Keyboard** (or use the system input picker) and select **Myanglish Keyboard**.
5. Type in another app (Messages, Notes, etc.) to verify English input.
