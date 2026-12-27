# CSW branded navigation

- After successful CSW key validation, the app opens the branded CASAWA navigation instead of the original WQ tabs.
- The menu includes game selection (Free Fire MAX, Free Fire, Otro), category selection (Aimbot, Hologramas, Otro), and the Aimbot-only SIN ANTENA / CON ANTENA choices.
- The CSW iOS wordmark, CASAWA logo, and CASAWA banner are bundled under `ModAssets/`.
- `Panel web` opens the existing CASAWA web panel.

Important: this change is the visual/navigation layer only. It does not inject or overwrite files inside Free Fire or Free Fire MAX, modify another app's private container, or bypass game protections. The final screens currently open the web panel / provide navigation; a safe downloadable file catalogue can be added to save files inside CASAWA's own Documents folder.
- Build and run `bash tests/run_all_tests.sh` and `./build.sh` on macOS with Xcode. The regression suite and IPA build cannot be run in a Linux environment without Apple's `xcrun` and iOS SDK.
