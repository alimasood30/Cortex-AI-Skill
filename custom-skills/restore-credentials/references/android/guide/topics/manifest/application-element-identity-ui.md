# `<application>` — identity, UI, and presentation

Full attribute reference for identity, labelling, theming, and display-related `<application>` attributes. Open when setting the app label/icon/theme, category, locale, RTL, multi-window, or predictive-back behaviour.

## `android:appCategory`

Declares the category of this app. Categories are used to cluster multiple apps
together into meaningful groups, such as when summarizing battery, network, or
disk usage. Only define this value for apps that fit well into one of
the specific categories.

Must be one of the following constant values.

| Value | Description |
|---|---|
| `accessibility` | Apps that are primarily accessibility apps, such as screen-readers. |
| `audio` | Apps that primarily work with audio or music, such as music players. |
| `game` | Apps that are primarily games. |
| `image` | Apps that primarily work with images or photos, such as camera or gallery apps. |
| `maps` | Apps that are primarily map apps, such as navigation apps. |
| `news` | Apps that are primarily news apps, such as newspapers, magazines, or sports apps. |
| `productivity` | Apps that are primarily productivity apps, such as cloud storage or workplace apps. |
| `social` | Apps that are primarily social apps, such as messaging, communication, email, or social network apps. |
| `video` | Apps that primarily work with video or movies, such as streaming video apps. |

## `android:banner`

A [drawable resource](https://developer.android.com/guide/topics/resources/drawable-resource)
providing an extended graphical banner for its associated item. Use with the
`<application>` tag to supply a default banner for all application activities or with the
[`<activity>`](https://developer.android.com/guide/topics/manifest/activity-element)
tag to supply a banner for a specific activity.

The system uses the banner to represent an app in
the Android TV home screen. Therefore, only specify this for applications with an activity that handles the
`CATEGORY_LEANBACK_LAUNCHER` intent.

This attribute is set as a reference to a drawable resource containing
the image, for example `"@drawable/banner"`. There is no default banner.

For more information, see [Provide a home screen banner](https://developer.android.com/training/tv/start/start#banner).

## `android:description`

User-readable text about the application, which is longer and more descriptive than the application label.
The value is set as a reference to a string resource. Unlike the label, it can't be a raw string.
There is no default value.

## `android:enableOnBackInvokedCallback`

This flag lets you opt out of predictive system animations at the app level.

Set `android:enableOnBackInvokedCallback=false` to turn off predictive back animations at the app level
and instruct the system to ignore calls to the `OnBackInvokedCallback` platform API.

## `android:icon`

An icon for the application as whole and the default icon for
each of the application's components. See the individual
`icon` attributes for the
`<activity>`,
`<activity-alias>`,
`<service>`,
`<receiver>`, and
`<provider>` elements.

This attribute is set as a reference to a drawable resource containing
the image, such as `"@drawable/icon"`. There is no default icon.

## `android:isGame`

Whether the application is a game. The system might group together applications classified
as games or display them separately from other applications. The default is `"false"`.

## `android:isMonitoringTool`

Indicates that this application is designed to monitor other individuals.

**Note:** If an app declares this attribute in its manifest, the developer must
follow the
[Stalkerware](https://support.google.com/googleplay/android-developer/answer/9888380#commercial-spyware)
policy to publish the app to Google Play.

There is no default value. The developer must specify one of the following values:

| Value | Description |
|---|---|
| `"parental_control"` | App caters to parental control and is specifically targeted at parents who want to keep their kids safe. |
| `"enterprise_management"` | App caters to enterprises that want to manage and track devices given to employees. |
| `"other"` | App caters to a use case not otherwise specified in this table. |

## `android:label`

A user-readable label for the application as a whole and a default
label for each of the application's components. See the individual
`label` attributes for the
`<activity>`,
`<activity-alias>`,
`<service>`,
`<receiver>`, and
`<provider>` elements.

The label is set as a reference to a string resource, so that
it can be localized like other strings in the user interface.
However, as a convenience while you're developing the application,
it can also be set as a raw string.

## `android:localeConfig`

A reference to an XML resource that specifies the list of locales
supported by the application. This is used by the system to support per-app
language preferences.

For more information, see the guide on
[per-app language preferences](https://developer.android.com/guide/topics/resources/app-languages).

## `android:logo`

A logo for the application as whole and the default logo for activities.
This attribute is set as a reference to a drawable resource containing
the image, such as `"@drawable/logo"`. There is no default logo.

## `android:manageSpaceActivity`

The fully qualified name of an `Activity` subclass that the system
launches to let users manage the memory occupied by the application
on the device. The activity is also declared with an
`<activity>` element.

## `android:name`

The fully qualified name of an `Application`
subclass implemented for the application. When the application process
is started, this class is instantiated before any of the application's
components.

The subclass is optional. Most applications don't need one.
In the absence of a subclass, Android uses an instance of the base
`Application` class.

## `android:resizeableActivity`

Specifies whether the app supports [multi-window mode](https://developer.android.com/guide/topics/ui/multi-window).

> [!WARNING]
> **Warning:** To improve the layout of apps on form factors with smallest width \>= 600dp, the system ignores this attribute for apps that target Android 16 (API level 36). Your app can opt out of the Android 16 behavior, but the opt out will be eliminated in a future release. See [Device compatibility mode](https://developer.android.com/guide/practices/device-compatibility-mode#android_16).

You can set this attribute in either the [`<activity>`](https://developer.android.com/guide/topics/manifest/activity-element)
or `<application>` element.

If you set this attribute to `"true"`, the user can launch the activity in
split-screen and free-form modes. If you set the attribute to `"false"`, the app
can't be tested or optimized for a multi-window environment. The system can
still put the activity in multi-window mode with compatibility mode applied.

Setting this attribute to `"true"` doesn't guarantee that there are no
other apps in multi-window mode visible on screen, such as picture-in-picture, or
on other displays. Therefore, setting this flag doesn't mean that your app
has exclusive resource access.

For apps targeting API level 24 or higher, the default is `"true"`.

If your app targets API level 31 or higher, this attribute works differently on small and large
screens:

- **Large screens (sw \>= 600dp):** all apps support multi-window mode. The attribute indicates whether an app can be resized, not whether the app supports multi-window mode. If `resizeableActivity="false"`, the app is put into compatibility mode when necessary to conform to display dimensions.
- **Small screens (sw \< 600dp):** if `resizeableActivity="true"` and the minimum width and minimum height of the main activity are within the multi-window requirements, the app supports multi-window mode. If `resizeableActivity="false"`, the app doesn't support multi-window mode regardless of the activity minimum width and height.

> [!NOTE]
> **Note:**
>
> - Device manufacturers can override the API level 31 behavior to improve the layout of apps.
> - On devices with Android 16 (API level 36) or higher installed, virtual device owners (select trusted and privileged apps) can configure devices they manage to override (ignore) this attribute to improve app layout. See also [Companion app
>   streaming](https://source.android.com/docs/core/permissions/app-streaming).
>
> See [Device compatibility mode](https://developer.android.com/guide/practices/device-compatibility-mode).

A task's root activity value is applied to all additional activities launched in the task. That is, if the root
activity of a task is resizable, then the system treats all other activities in the task as resizable. If the root
activity isn't resizable, the other activities in the task aren't resizable.

This attribute was added in API level 24.

## `android:supportsRtl`

Declares whether your application is willing to support right-to-left (RTL) layouts.

If this is set to `"true"` and
[`targetSdkVersion`](https://developer.android.com/guide/topics/manifest/uses-sdk-element#target)
is set to 17 or higher, various RTL APIs are
activated and used by the system so your app can display RTL layouts.
If this is set to `"false"` or if `targetSdkVersion` is set to 16 or lower, the RTL APIs are ignored
or have no effect, and your app behaves the same regardless of the layout
direction associated to the user's locale choice. That is, your layouts are always left-to-right.

The default value of this attribute is `"false"`.

This attribute was added in API level 17.

## `android:theme`

A reference to a style resource defining a default theme for all
activities in the application. Individual activities can override
the default by setting their own `theme`
attributes. For more information, see [Styles and themes](https://developer.android.com/guide/topics/ui/themes).

## `android:uiOptions`

Extra options for an activity's UI. Must be one of the following values:

| Value | Description |
|---|---|
| `"none"` | No extra UI options. This is the default. |
| `"splitActionBarWhenNarrow"` | Adds a bar at the bottom of the screen to display action items in the *app bar* , also known as the *action bar*, when constrained for horizontal space, such as when in portrait mode on a handset. Instead of a small number of action items appearing in the app bar at the top of the screen, the app bar splits into the top navigation section and the bottom bar for action items. This means a reasonable amount of space is available for the action items and for the navigation and title elements at the top. Menu items aren't split across the two bars. They always appear together. |

For more information about the app bar, see [Add the app bar](https://developer.android.com/training/appbar).

This attribute was added in API level 14.

## Detail Files

- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element.md` — element structure, backup/restore summary, and index of the other 39 attributes; open with `muse.read` first for any `<application>` question.
- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element-backup-restore.md` — full text for the 11 backup, restore, and user-data attributes; open with `muse.read` when configuring backup, transfer, or restore behaviour.
- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element-runtime-security.md` — full text for the 23 runtime, security, and component attributes; open with `muse.read` when configuring processes, permissions, accounts, intent matching, native code, or network security.
