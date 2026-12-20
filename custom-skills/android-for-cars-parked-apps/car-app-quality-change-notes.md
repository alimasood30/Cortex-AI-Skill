# Car app quality guidelines — change notes

Detail for `references/android/docs/quality-guidelines/car-app-quality/index.md`.
Open this when you need to know when a criterion appeared, changed, or was
removed — for example before re-adding a removed requirement. Current wording
of every live criterion is in the main document (parked categories) or in
`driving-category-criteria.md`; this file records only the history.
Source: https://developer.android.com/docs/quality-guidelines/car-app-quality

- **September 2026** — Games parked category graduated from beta to general
  availability; games can publish to all Google Play track types.
- **August 2026** — `EP-4` added (Media, Messaging (templated), Calling,
  Navigation, POI, IOT, Weather): Android Automotive OS screenshots required
  in the Play listing; optional for parked categories, recommended when the
  car experience differs significantly.
- **May 2026** — `VC-1` updated to require Gemini as well as Google Assistant
  (Media, Media (templated), Navigation). `TH-1` added: custom Car App
  Library 1.9+ theming must support light and dark. `MFT-1` updated to allow
  the minimized control panel (Car App Library 1.9+) as an alternative to
  navigating to `MediaPlaybackTemplate`. `MFT-3` added (`SHOW_MEDIA_PLAYBACK`
  intent handling).
- **May 2025** — "Communication - messaging notifications" replaced the
  "Messaging" category name; "Communication - templated messaging" and
  "Communication - calling" added, with the `TMF-1` and `CF-1`–`CF-3`
  criteria. `EP-3` added (Games responsiveness). `DO-1` clarified as Android
  Automotive OS only. `DO-2` added (Games on Android Auto, pillarboxing).
  `DL-1` (Video, Games, Browsers) and `DL-2` (Media, Navigation, POI, IOT,
  Weather) added. `CP-1` (x86_64 + ARM CPU support, Video/Games/Browsers)
  removed. `DD-4` added (Video audio while driving).
- **December 2024** — Weather category added with `WE-1`–`WE-5`. `MR-1`
  added (Navigation, POI, Weather map theming), replacing removed `NF-8`.
  `NF-9` updated: no weather information on the cluster display. `SA-1`
  updated: parked canvas animations relevant to the driving task allowed.
- **May 2024** — Car quality tiers (Car ready / Car optimized / Car
  differentiated) introduced. Added `DD-3` (Browsers, Games, Video), `AR-1`
  (all Android Automotive OS categories), `AR-2`, `MC-1` (Video), `UX-1`,
  `UX-2`, `UX-3` (Browsers, Games, Video), `PE-1` (Media, Navigation, POI,
  IOT), and `NF-9` (Navigation cluster rendering). `DR-1`, `DR-2`, `DR-3`
  removed for the Video category.
- **July 2023** — Browsers category added, with `SD-1` and `SD-2` sensitive
  data criteria.
- **April 2023** — Games category added. `IN-2` added (Games, Video: no
  heads-up notifications). `SF-1` (proceed to home page after sign-in, Video)
  and `AF-1` (no distraction-optimized activities, Video) removed.
- **December 2022** — `IT-1` IOT allowed/forbidden while-driving tasks added.
- **May 2022** — "Parking & Charging" replaced by "Point of Interest".
  `SA-1` no longer mentions progress bars. `IU-1` image exception broadened
  from navigation/parking/charging apps to all apps aiding driving decisions.
  `PC-1` reworded to drop the explicit games mention. `NF-2` extra drive
  information moved from "right side of the map" to the map's safe area.
  `PF-1` reworded; the parking/charging place-list restrictions were removed.
- **April 2022** — Original Video criteria: orientation support, driver
  distraction, settings flow, automotive functionality, CPU architectures,
  app navigability. The settings-flow, automotive-functionality, and CPU
  criteria were later removed (`SF-1`, `AF-1`, `CP-1` above); the rest
  survive as `DO-1`, `DD-2`/`DD-3`, and `AN-1`.
- **November 2021** — `VI-1` narrowed to the instruction to look at the phone
  only when safe (the earlier ban on activating the phone screen was dropped).
  `PA-1` gained the recent/favorite shortcut wording and the prohibitions on
  payment-method setup, multi-item purchase, and recurring payments.
