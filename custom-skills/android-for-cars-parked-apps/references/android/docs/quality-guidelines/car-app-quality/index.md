# Car app quality guidelines

Quality requirements for apps on Android Auto and Android Automotive OS,
organized by app category and quality tier. Filter by your app's category:
many requirements apply only to specific categories, and the tiers define
which guidelines an app must meet to be accepted on Google Play. This
document covers the parked categories (Video, Games, Browsers) in full;
criteria for the driving categories are in the detail file below.
Source: https://developer.android.com/docs/quality-guidelines/car-app-quality

September 2026: the Games app category is generally available and can
publish to all Google Play track types.

## Test your app

Test against the applicable criteria before submitting to Google Play, in
both ways users can access the app where applicable:

- **Android Automotive OS** — validate each item in the
  [Android Emulator](https://developer.android.com/studio/run/emulator); see
  [Test using the Android Automotive OS emulator](https://developer.android.com/training/cars/testing/emulator).
- **Android Auto** — validate each item with the Desktop Head Unit (DHU);
  see [Test using the Desktop Head Unit](https://developer.android.com/training/cars/testing/dhu).

## App categories

| Category | Android Auto | Android Automotive OS |
|---|---|---|
| Media | ✔ | ✔ |
| Media (templated) labs | ✔ | ✔ |
| Communication - messaging notifications | ✔ | |
| Communication - templated messaging labs | ✔ | |
| Communication - calling labs | ✔ | |
| Navigation | ✔ | ✔ |
| Point of Interest (POI) | ✔ | ✔ |
| Internet of Things (IOT) | ✔ | ✔ |
| Weather | ✔ | ✔ |
| Video | | ✔ |
| Games | ✔ | ✔ |
| Browsers labs | | ✔ |

## Car quality tiers

Tiers are cumulative: a *Car optimized* app must also meet all applicable
*Car ready* requirements. Each tier also carries associated
[Adaptive app quality guidelines](https://developer.android.com/docs/quality-guidelines/large-screen-app-quality)
for the activities the app implements; the car-specific notes on those are
listed under each tier below.

- **Tier 3 - Car ready.** Large-screen compatible and usable while parked;
  may have no car-optimized features, but users get the same experience as on
  any large-screen Android device. Parked categories must meet all Tier 3
  requirements to be accepted on Google Play. Through the
  [Car ready mobile apps program](https://developer.android.com/training/cars/car-ready-mobile-apps),
  qualifying mobile apps can be made downloadable on Android Automotive OS
  vehicles with Google built-in.
- **Tier 2 - Car optimized.** A great experience on the center stack display,
  with car-specific capabilities across driving or parked modes depending on
  category. Categories built for use while driving must meet all applicable
  Tier 2 requirements to be accepted on Google Play.
- **Tier 1 - Car differentiated.** Built for the variety of car hardware,
  adapting across driving and parked modes and across screens: center
  console, instrument cluster, and additional screens such as panoramic
  displays.

## Tier 3 - Car ready criteria

- `PC-1` All — no features outside the app types intended for cars. See
  [Supported app categories](https://developer.android.com/training/cars#supported-app-categories).
- `EP-1` All — the app works as expected or as described in its Google Play
  listing.
- `EP-2` Media, Messaging (templated), Calling, Navigation, POI, IOT,
  Weather, Video, Games, Browsers — relaunched from the home screen, the app
  restores its previous state as closely as possible.
- `EP-3` Games — responsive to input; no freezing or stuttering during
  gameplay.
- `EP-4` Media, Messaging (templated), Calling, Navigation, POI, IOT,
  Weather — **Android Automotive OS only:** the Play listing must include
  Android Automotive OS screenshots. For parked categories screenshots are
  optional, but recommended if the app has car-unique features or differs
  significantly from mobile/tablet. See
  [Provide Android Automotive OS screenshots](https://developer.android.com/training/cars/distribute#opt-in-aaos).
- `DO-1` Video, Games, Browsers — **Android Automotive OS only:** the app can
  be distributed to devices with fixed screen orientations. See
  [Required Android Automotive OS features](https://developer.android.com/training/cars/parked/automotive-os#required-features).
- `DO-2` Games — **Android Auto only:** not significantly pillarboxed on
  landscape displays. See
  [Support common Android Auto screen sizes](https://developer.android.com/training/cars/parked/auto#support-screen-sizes).
- `AR-1` All Android Automotive OS categories — interactive UI elements must
  not be obstructed by system bars or display cutouts. See
  [Work with window insets and display cutouts](https://developer.android.com/training/cars/parked/automotive-os#insets-and-cutouts).
- `DD-3` Video, Games, Browsers — must not be launchable or usable while
  driving and must not play any audio; an app that plays audio must meet
  `DD-2`. See
  [Meet driver distraction requirements](https://developer.android.com/training/cars/parked/automotive-os#driver-distraction).
- `IN-2` Video, Games, Browsers — no heads-up notifications.
- `AN-1` Video, Games, Browsers — users can navigate the whole app without
  dead ends.
- `SD-1` Browsers — must not save or allow access to passwords or payment
  information unless the user can
  [block access with a profile lock](https://developer.android.com/training/cars/parked/browser#block-sensitive).
- `SD-2` Browsers — before syncing passwords or payment data to the car:
  prompt the user to authenticate, and notify them on the car screen that
  their data will be synchronized to the car.

Associated large-screen guidelines (Tier 3 requirements only for parked
apps): `LS-C1` — configuration changes in cars are primarily caused by moving
an app between displays, such as to or from a distant display. `LS-C2` — no
additional car guidance.

## Tier 2 - Car optimized criteria (parked categories)

The remaining Tier 2 criteria apply to the driving categories (media,
messaging, calling, navigation, POI, IOT, weather) and are in
`driving-category-criteria.md` below.

- `DD-2` Video, Games, Browsers — while driving, the app must not be
  launchable and its UI must not be visible; audio must stop when driving
  starts and cannot be unpaused while driving. Exception: video apps
  supporting audio while driving may continue playback on supported devices
  (`DD-4`).
- `MC-1` Video — integrate with a media session; support play/pause or stop
  commands depending on content, and provide title and thumbnail metadata
  for every media item. See
  [Control and advertise playback using a MediaSession](https://developer.android.com/media/media3/session/control-playback).
- `DL-1` Video, Games, Browsers — **Android Automotive OS only:** support
  deep links. See
  [Handling Android App Links](https://developer.android.com/training/app-links).

Associated large-screen guidelines (Tier 2 requirements only for parked
apps): `LS-M2` — an activity on a distant display loses top-resumed position
when the user interacts with the main display. `LS-U1`/`LS-U2` — some cars
have much wider aspect ratios than other large-screen devices; test with the
Automotive Ultrawide hardware profile. `LS-U3` — touch-target sizes must be
met for Car optimized; Car differentiated requires `UX-1` instead.

## Tier 1 - Car differentiated criteria (parked categories)

- `DD-4` Video — support audio while driving on capable devices. On devices
  without that support, `DD-2` must still be met. See
  [Support audio while driving](https://developer.android.com/training/cars/parked/video#audio-while-driving).
- `AR-2` Video, Games, Browsers — render into display cutouts to use the full
  screen while keeping all UI elements interactable. See
  [Adapt to irregularly shaped displays](https://developer.android.com/training/cars/parked/automotive-os#irregular-displays).
- `UX-1` Video, Games, Browsers — touch targets at least 64dp.
- `UX-2` Video, Games, Browsers — touch targets at least 24dp apart and 24dp
  from screen edges.
- `UX-3` Video, Games, Browsers — font sizes at least 24sp.

Associated large-screen guidelines (Tier 1 requirements only for parked
apps): `LS-U4` and `LS-I3` — keyboards are uncommon in cars, but rotary input
devices rely on the same APIs as keyboard tab navigation, so both must be
met for rotary input to work.

Tier 1 criteria for navigation, templated messaging, calling, and templated
media (`NF-9`, `TMF-1`, `CF-1`–`CF-3`, `DL-2`, `MFT-2`) are in
`driving-category-criteria.md`.

## Submission and review

- Car apps get an additional manual review beyond normal Play review, tested
  against the applicable criteria. See
  [Distribute to cars](https://developer.android.com/training/cars/distribute).
- If the app does not meet the requirements, the Play Store team contacts
  you through the email on the Google Play Console account.
- Policy violations and appeals are handled through the
  [Google Play policy center](https://support.google.com/googleplay/android-developer/answer/9899142).
- If the app also targets other devices and fails the car requirements, new
  or updated versions are not distributed to those devices either until the
  app is approved. Consider a separate release for non-car updates, and do
  not use the production APK to prototype Android Auto support.

## Detail Files

- `~/workspace/custom-skills/android-for-cars-parked-apps/driving-category-criteria.md`
  — Tier 2 and Tier 1 criteria for media, messaging, calling, navigation,
  POI, IOT, and weather (`PE-1`, `SA-1`, `AD-1`, `IU-1`, `VI-1`, `AC-1`,
  `ST-1`, `VC-1`, `DR-1`–`DR-3`, `VD-1`–`VD-3`, `TH-1`, `GB-1`, `DD-1`,
  `PA-1`, `NA-1`, `IN-1`, `MA-1`, `MF-1`–`MF-5`, `NF-1`–`NF-7`, `PF-1`,
  `IT-1`, `WE-1`–`WE-5`, `MR-1`, `MFT-1`, `MFT-3`, `NF-9`, `TMF-1`,
  `CF-1`–`CF-3`, `DL-2`, `MFT-2`); open with `muse.read` when auditing any
  non-parked category.
- `~/workspace/custom-skills/android-for-cars-parked-apps/car-app-quality-change-notes.md`
  — dated history of these guidelines from November 2021 to September 2026,
  including removed criteria (`CP-1`, `NF-8`, `SF-1`, `AF-1`); open with
  `muse.read` when you need to know when a criterion appeared, changed, or
  was removed.
