# `<application>` element

Reference for the Android manifest `<application>` element (introduced in API level 1; canonical page: https://developer.android.com/guide/topics/manifest/application-element). The backup/restore attributes are covered in detail first, followed by a one-line index of the other 39 attributes. The complete text for all 50 attributes lives in the detail files at the end — open the relevant one before relying on a caveat, default, or API-level note not shown here.

## Structure

- Contained in: `<manifest>`.
- Can contain: `<activity>`, `<activity-alias>`, `<meta-data>`, `<service>`, `<receiver>`, `<profileable>`, `<provider>`, `<uses-library>`, `<uses-native-library>`, `<property>`.
- The element declares the application: its subelements declare each component, and its attributes can affect all components.
- Some attributes set defaults that components can override — for example `icon`, `label`, `permission`, `process`, `taskAffinity`, and `allowTaskReparenting`. Others set app-wide values components do not override — for example `debuggable`, `enabled`, `description`, and `allowClearUserData`.
- See also: `<activity>`, `<service>`, `<receiver>`, `<provider>`.

## Backup and restore attributes

These decide whether app data is backed up, transferred, and restored, and which agent and rules govern it.

- `android:allowBackup` (boolean, default `"true"`): whether the app participates in backup and restore. `"false"` means no backup or restore is ever performed, disabling all cloud backups and device-to-device (D2D) transfers, even a full-system `adb` backup. For sensitive data, keep it `"true"` and use `android:dataExtractionRules` to exclude sensitive keys or temporary caches while preserving preferences and continuity. Caveat: for apps targeting Android 12 (API 31) or higher, some manufacturers do not let you disable D2D migration of app files, but setting `"false"` still disables cloud-based backup and restore.
- `android:backupAgent` (string, no default — must be specified): class implementing the app's backup agent, a `BackupAgent` subclass, as a fully qualified name such as `"com.example.project.MyBackupAgent"`; a leading period (`".MyBackupAgent"`) is appended to the `<manifest>` package name.
- `android:backupInForeground` (boolean, default `"false"`): Auto Backup may run even in a foreground-equivalent state. The system shuts the app down during auto backup, so `"true"` can affect a running app (for example a music app in `startForeground()` state); the default avoids backing up a foreground app.
- `android:dataExtractionRules` (XML resource): rules determining which files and directories can be copied from the device during backup or transfer operations.
- `android:fullBackupContent` (string, optional): XML file with full-backup rules for Auto Backup deciding what gets backed up. Unspecified, Auto Backup includes most of the app's files by default.
- `android:fullBackupOnly` (boolean, default `"false"`): `"true"` uses Auto Backup on Android 6.0 (API 23) and higher; on older devices the attribute is ignored and key/value backup is used.
- `android:killAfterRestore` (boolean, default `"true"`): the app terminates after its settings are restored in a full-system restore (typically only at first phone setup). Single-package restores never shut it down; third-party apps normally do not need this.
- `android:restoreAnyVersion` (boolean, default `"false"`): `"true"` lets the Backup Manager attempt restoring a data set backed up by a newer app version than the one installed, despite the version mismatch suggesting incompatibility. Use with caution.
- `android:hasFragileUserData` (boolean, default `"false"`): prompt the user to keep the app's data when uninstalling.
- `android:allowClearUserData` (boolean, default `"true"`): whether the app may reset user data (flags such as seen tooltips, user settings and preferences). Only system-image apps may declare it; third-party apps cannot include it.
- `android:requestLegacyExternalStorage` (boolean): opt out of scoped storage; the system might not honor the opt-out depending on policy or compatibility changes.

## Attribute index

One line per attribute: value type, default where the reference states one, and what it controls. The 11 backup, restore, and user-data attributes are covered in the section above. Full text, enum value tables, and links are in the detail files.

### Identity, UI, and presentation
- `appCategory` — `accessibility|audio|game|image|maps|news|productivity|social|video`; clusters apps for battery/network/disk summaries; set only if the app fits a category well.
- `banner` — drawable resource, no default; Android TV home-screen banner, only for `CATEGORY_LEANBACK_LAUNCHER` apps; per-activity override possible.
- `description` — string resource only (not a raw string), no default; longer user-readable text than the label.
- `enableOnBackInvokedCallback` — boolean; `false` turns off predictive back animations app-wide and makes the system ignore `OnBackInvokedCallback` calls.
- `icon` — drawable resource, no default; app icon and default component icon.
- `isGame` — boolean, default `false`; system may group or display games separately.
- `isMonitoringTool` — `parental_control|enterprise_management|other`, no default, must specify if used; app monitors other individuals, Google Play Stalkerware policy applies.
- `label` — string resource (raw string allowed while developing); app label and default component label.
- `localeConfig` — XML resource; supported locales for per-app language preferences.
- `logo` — drawable resource, no default; app logo and default activity logo.
- `manageSpaceActivity` — string; fully qualified `Activity` the system launches to manage the app's memory, also declared with `<activity>`.
- `name` — string; fully qualified `Application` subclass instantiated before any component; optional, base `Application` otherwise.
- `resizeableActivity` — boolean, default `true` when targeting API 24+; multi-window support, settable on `<activity>` or `<application>`; API 31+ large/small-screen rules and Android 16 (API 36) ignoring it on large screens are in the detail file. Added in API 24.
- `supportsRtl` — boolean, default `false`; `true` with `targetSdkVersion` 17+ activates RTL APIs, otherwise layouts are always left-to-right. Added in API 17.
- `theme` — resource or theme; default theme for all activities, overridable per activity.
- `uiOptions` — `none` (default) or `splitActionBarWhenNarrow`; splits the app bar to the bottom when horizontal space is constrained. Added in API 14.

### Runtime, security, and components
- `allowCrossUidActivitySwitchFromBelow` — boolean, default `true`; `false` blocks other apps' activities in the same task from replacing this app in the user's view.
- `allowNativeHeapPointerTagging` — boolean, default `true`; heap pointer tagging; disabling does not fix the underlying code-health issue and future hardware might not support the tag.
- `allowTaskReparenting` — boolean, default `false`; activities may move to the task they have affinity for; `<activity>` can override.
- `debuggable` — boolean, default `false`; debuggable even on a user-mode device.
- `enabled` — boolean, default `true`; whether the system can instantiate components; `false` disables all components regardless of their own `enabled` values.
- `extractNativeLibs` — boolean, default depends on `minSdkVersion` and AGP version; `false` stores native libraries uncompressed in the APK (larger APK, faster load directly from APK); usually leave unset.
- `forceQueryable` — boolean, default `false`; visible to all other apps regardless of their `<queries>` declarations.
- `gwpAsanMode` — `always|never`, default `never`; GWP-ASan native allocator for use-after-free and heap-buffer-overflow bugs.
- `hasCode` — boolean, default `true`; whether the app contains DEX (Kotlin/Java) code, including from AAR/JAR dependencies; `false` for native-only or DEX-less feature modules, `true` with no DEX may fail to load.
- `hardwareAccelerated` — boolean, default `true` if `minSdkVersion` or `targetSdkVersion` is 14+, else `false`; hardware-accelerated rendering for all activities and views; not all OpenGL 2D operations are accelerated, so test.
- `intentMatchingFlags` — `none|enforceIntentFilter|allowNullAction`, combinable with `|`, component value overrides application value; stricter or relaxed intent-to-component matching (Android 16 / API 36 Safer Intents).
- `largeHeap` — boolean; processes created with a large Dalvik heap; most apps should reduce memory instead, and no fixed increase is guaranteed; query with `getMemoryClass()` / `getLargeMemoryClass()`.
- `networkSecurityConfig` — XML resource; network security configuration file. Added in API 24.
- `pageSizeCompat` — boolean; overrides user/platform 16 KB page-size compatibility mode on or off.
- `permission` — string; permission clients need to interact with the app, applying to all components unless a component sets its own.
- `persistent` — boolean, default `false`; app remains running at all times; intended only for certain system applications.
- `process` — string; process all components run in, overridable per component; default process name is the package name; a leading `:` creates a private process, a lowercase start creates a shareable global process (sharing also needs a shared user ID and same certificate).
- `requiredAccountType` — string, default null (no account needed), e.g. `"com.google"`; makes the app unavailable in restricted profiles unless `restrictedAccountType` matches — leave that null if account data may reveal personal information. Added in API 18.
- `restrictedAccountType` — string, default null; restricted profiles may use the owner's accounts of this type — do not use if that could reveal personal details. Added in API 18.
- `taskAffinity` — string; affinity for all activities unless they set their own; default affinity name is the package name.
- `testOnly` — boolean; testing-only app, installs only through `adb`, cannot be published to Google Play; Android Studio adds it on Run.
- `usesCleartextTraffic` — boolean, default `true` targeting API 27 or lower, `false` targeting API 28+; cleartext (e.g. HTTP) traffic intent; deprecated and ignored for targets API 38+, use a Network Security Configuration instead (API 24+; API 23 and below need both); ignored on API 24+ when a Network Security Config is present. Added in API 23.
- `vmSafeMode` — boolean, default `false`; VM safe mode — `true` disabled the Dalvik JIT (API 8) and later the ART AOT compiler (API 22).

## Detail Files

- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element-backup-restore.md` — full text for the 11 backup, restore, and user-data attributes, including the Android 12 D2D caveat and Auto Backup links; open with `muse.read` when configuring backup, transfer, or restore behaviour.
- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element-identity-ui.md` — full text for the 16 identity, UI, and presentation attributes, including the `appCategory` and `isMonitoringTool` value tables and the `resizeableActivity` API 31/36 rules; open with `muse.read` when setting label, icon, theme, category, locale, RTL, or multi-window behaviour.
- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element-runtime-security.md` — full text for the 23 runtime, security, and component attributes, including `intentMatchingFlags`, `usesCleartextTraffic`, account-type cautions, and process sharing rules; open with `muse.read` when configuring processes, permissions, accounts, intent matching, native code, or network security.
