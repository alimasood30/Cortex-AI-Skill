# Car app quality — driving and other non-parked category criteria

Detail for `references/android/docs/quality-guidelines/car-app-quality/index.md`.
Open this when auditing a media, messaging, calling, navigation, point of
interest (POI), internet of things (IOT), or weather app — i.e. any category
other than the parked Video, Games, and Browsers categories covered in the
main document. Source: https://developer.android.com/docs/quality-guidelines/car-app-quality

Driving categories must meet all applicable Tier 2 (Car optimized) criteria,
on top of Tier 3, to be accepted on Google Play. Tier 1 (Car differentiated)
criteria are listed at the end.

## Tier 2 — Car optimized

- `PE-1` Media, Navigation, POI, IOT, Weather — **Android Automotive OS
  only:** except setup, settings, and sign-in flows while parked, the app
  must not provide functionality through its own activities.
- `SA-1` Media, Messaging, Calling, Navigation, POI, IOT, Weather — no
  animated elements (animated graphics or video). Exception: canvas
  animations while parked, if relevant to the driving task.
- `AD-1` Media, Messaging, Calling, Navigation, POI, IOT, Weather — no
  text-based advertising other than the advertiser's or product's name.
- `IU-1` Media, Messaging, Calling, Navigation, POI, IOT, Weather — no
  images on screen, except: a single static image for content context in the
  background of the consumption screen (e.g. album art, advertiser logo);
  icons in the content navigation drawer; images/photographs aiding driving
  decision-making; lane-guidance or junction-guidance images in navigation.
- `VI-1` Media, Messaging (templated), Calling, Navigation, POI, IOT,
  Weather — **Android Auto only:** if the user must go to the phone screen
  (e.g. for a permission request), display a message to look at the phone
  only when safe. See
  [Handle general errors](https://developer.android.com/training/cars/media/errors)
  for media and
  [Handle user input](https://developer.android.com/training/cars/apps#handle-user-input)
  for navigation, POI, IOT, and weather.
- `AC-1` (labelled "App Doesn't Crash") Messaging (templated), Calling,
  Navigation, POI, IOT, Weather — users must be able to complete tasks in
  five screens or fewer (see
  [Template restrictions](https://developer.android.com/training/cars/apps#template-restrictions)).
- `ST-1` Media, Messaging, Calling, Navigation, POI, IOT, Weather — no
  automatically scrolling text.
- `VC-1` Media, Navigation (the May 2026 change note also lists Media
  (templated)) — support Gemini and Google Assistant voice commands. See
  [Support voice actions](https://developer.android.com/training/cars/media/voice-actions)
  and
  [Support navigation intents](https://developer.android.com/training/cars/apps/navigation#support-navigation-intents).
- `DR-1` Media, Messaging (templated), Calling, Navigation, POI, IOT,
  Weather — app-specific buttons respond within two seconds.
- `DR-2` same categories — app launches in no more than 10 seconds.
- `DR-3` same categories — content loads in no more than 10 seconds.
- `VD-1` Media, Messaging, Calling, Navigation, POI, IOT, Weather — icons
  and colors meet Android Auto
  [contrast requirements](https://developers.google.com/cars/design/android-auto/design-system/color#contrast).
- `VD-2` Media — provide white icon sets the system colorizes for automatic
  contrast compensation.
- `VD-3` Media — provide colors the system can optimize for in-vehicle
  readability.
- `TH-1` Messaging (templated), Navigation, POI, IOT, Weather (the May 2026
  change note also lists Media (templated)) — apps adding custom theming to
  Car App Library components with version 1.9 or higher must support light
  and dark theme.
- `GB-1` Media — intentionally disabled interactive elements must be
  nonfunctional.
- `DD-1` Navigation — the navigation audio channel may be used only by
  navigation apps and only for navigation instructions.
- `PA-1` Navigation, POI, IOT, Weather — purchase flows must be simple, using
  shortcuts such as recent or favorite purchases. Not allowed: setting up
  payment methods, selecting multiple items for purchase, or committing to
  recurring payments such as subscriptions.
- `NA-1` Media, Messaging, Calling, Navigation, POI, IOT, Weather — no
  advertisements through notifications.
- `IN-1` Media, Messaging, Calling, Navigation, POI, IOT, Weather —
  notifications only when relevant to the driver's needs (good: new message
  arrived; bad: new album release; for weather, anything not an imminent
  alert for current location, route, or destination).
- `MA-1` Media — no autoplay on startup or without a user-initiated action
  selecting the app or its media.
- `MF-1` Messaging — receive incoming messages.
- `MF-2` Messaging — messages properly grouped and in correct order.
- `MF-3` Messaging — user can reply to a message.
- `MF-4` Messaging — short-form messaging patterns only; long-form apps such
  as email are not permitted.
- `MF-5` Messaging — peer-to-peer messaging service only, not notification
  services such as weather, stocks, or sport scores.
- `NF-1` Navigation — provide turn-by-turn navigation directions.
- `NF-2` Navigation — draw only map content on navigation template surfaces;
  text turn-by-turn directions, lane guidance, and estimated arrival time go
  on the template's components; extra drive information (speed limit, road
  obstructions) may be drawn on the safe area of the map.
- `NF-3` Navigation — text turn-by-turn directions must also trigger
  navigation notifications.
- `NF-4` Navigation — text turn-by-turn directions must send next-turn
  information to the vehicle cluster display.
- `NF-5` Navigation — no turn-by-turn notifications, voice guidance, or
  cluster information while another navigation app is providing directions.
- `NF-6` Navigation — handle navigation requests from other apps.
- `NF-7` Navigation — provide a "test drive" mode simulating driving.
- `PF-1` POI — provide meaningful functionality relevant to driving.
- `IT-1` IOT — while driving, may allow: viewing device state (garage door
  open/closed, light on/off, security armed/disarmed, washer running/done);
  simple one-touch on/off control (lights, thermostat, garage door, curtain,
  pre-programmed scene/routine); notifications about home events (routine,
  security alert, door state change). Must not allow while driving: setup of
  any kind (selecting devices, systems, locations); creation, modification,
  or reordering (e.g. scenes/routines); fine-grained control (thermostat
  temperature, light luminescence level).
- `WE-1` Weather — weather content relevant to the user's current or a
  user-specified location.
- `WE-2` Weather — map-tile weather readable, no complex legends; maximum
  three legends; multiple legends allow at most three colors, a single
  legend may use more.
- `WE-3` Weather — forecast icons and symbols easily readable.
- `WE-4` Weather — forecast-interval customization must not be possible
  through templates.
- `WE-5` Weather — no more than five unique weather map annotations in one
  view (e.g. temperature, wind, humidity, radar, lightning, road conditions
  together).
- `MR-1` Navigation, POI, Weather — apps that draw maps must by default draw
  a light- or dark-themed map when instructed; users may choose to always use
  light or dark.
- `MFT-1` Media (templated) — user can navigate to `MediaPlaybackTemplate`
  from media browsing views, or the app supports the minimized control panel
  (Car App Library 1.9 or higher).
- `MFT-3` Media (templated) — handle the
  `androidx.car.app.media.action.SHOW_MEDIA_PLAYBACK` intent, directing the
  user to `MediaPlaybackTemplate`.

## Tier 1 — Car differentiated (non-parked)

- `NF-9` Navigation — support rendering on cluster displays, map tiles only.
  Navigation apps with weather functionality must not put weather information
  on the cluster display.
- `TMF-1` Messaging (templated) — conversations displayed as in
  [Display conversations](https://developer.android.com/training/cars/communication/templated-messaging#display-conversations):
  each conversation's self property accurate, a send button per conversation,
  conversations refreshed as messages are sent and received.
- `CF-1` Calling — initiate, accept, decline, and leave calls.
- `CF-2` Calling — during a call: call name and icon; for meetings/group
  calls, participant count and active speaker; mute self.
- `CF-3` Calling — calls started while Android Auto is not connected continue
  and are displayed when the user connects.
- `DL-2` Media, Navigation, POI, IOT, Weather — **Android Automotive OS
  only:** support deep links; see the
  [media](https://developer.android.com/training/cars/media/automotive-os#support-deep-links)
  and
  [templated-app](https://developer.android.com/training/cars/apps/automotive-os#support-deep-links)
  guidance.
- `MFT-2` Media (templated) — differentiated templated experience beyond
  basic browsing and playback, e.g. expanded playback controls or
  driving-relevant settings; consider a car version of a mobile-only feature.
