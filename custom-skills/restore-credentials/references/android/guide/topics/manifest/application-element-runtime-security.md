# `<application>` — runtime, security, and components

Full attribute reference for runtime, process, permission, account, and network-security `<application>` attributes. Open when configuring processes, task affinity, cleartext traffic, account types, intent matching, native code, or heap/page-size behaviour.

## `android:allowTaskReparenting`

Whether activities that the application defines can move from
the task that started them to the task they have an affinity for when that task
is next brought to the front. It's `"true"` if they can move, and
`"false"` if they must remain with the task where they started.
The default value is `"false"`.

The
`<activity>`
element has its own
`allowTaskReparenting`
attribute that can override the value set here.

## `android:allowCrossUidActivitySwitchFromBelow`

Specifies whether activities from other applications in the same task
can be launched on top of this application. If set to `"false"`,
activity launches that would replace this application in the user's view
are blocked.

The default value is `"true"`.

For more information, see the guide to
[Secure Background Activity Launches](https://developer.android.com/guide/components/activities/secure-bal).

## `android:allowNativeHeapPointerTagging`

Whether the app enables the Heap pointer tagging feature. The default value of
this attribute is `"true"`.

**Note:** Disabling this feature **doesn't** address the
underlying code health issue. Future hardware devices might not support this manifest tag.

For more information, see [Tagged Pointers](https://source.android.com/devices/tech/debug/tagged-pointers).

## `android:debuggable`

Whether the application can be debugged, even when running
on a device in user mode. It's `"true"` if it can be and `"false"`
if not. The default value is `"false"`.

## `android:enabled`

Whether the Android system can instantiate components of
the application. It's `"true"` if it can and `"false"`
if not. If the value is `"true"`, each component's
`enabled` attribute determines whether that component is enabled.
If the value is `"false"`, it overrides the
component-specific values, and all components are disabled.

The default value is `"true"`.

## `android:extractNativeLibs`

This attribute indicates whether the package installer extracts native libraries from the
APK to the file system. If set to `"false"`, your native libraries are stored
uncompressed in the APK. Although your APK might be larger, your application loads faster
because the libraries load directly from the APK at runtime.

The default value of `extractNativeLibs` depends on `minSdkVersion` and the
version of AGP you're using. In most cases, the default behavior is probably what you want, and
you don't have to set this attribute explicitly.

## `android:forceQueryable`

Specifies whether this application is visible to all other applications
on the device, regardless of what those other applications declare in the
`<queries>` tags in their manifests.

The default value is `"false"`.

For more information, see the guide on
[automatic package visibility filtering](https://developer.android.com/training/package-visibility/automatic).

## `android:gwpAsanMode`

This attribute indicates whether to use
[GWP-ASan](https://developer.android.com/ndk/guides/gwp-asan), a native memory allocator feature that helps
find use-after-free and heap-buffer-overflow bugs.

The default value is `"never"`.

## `android:hasCode`

Whether the application contains any DEX code — that is, code using the
Kotlin or Java programming language.
It's `"true"` if it does and `"false"` if not. When the
value is `"false"`, the system doesn't try to load any application
code when launching components. The default value is `"true"`.

If the application includes native (C/C++) code, but no DEX code, this should
be set to `"false"`. If set to `"true"` when the APK
contains no DEX code, the app may fail to load.

**This property must account for code included in the application by
dependencies.** If the application depends on an AAR that uses
Java/Kotlin code, or directly on a JAR, `app:hasCode` must be
`"true"`, or omitted as that is the default.

For example, your app might support
[Play feature delivery](https://developer.android.com/platform/technology/app-bundle) and include feature
modules that don't generate any DEX files, which is bytecode optimized for the Android
platform. If so, you need to set this property to `"false"` in the module's manifest
file to avoid runtime errors.

## `android:hardwareAccelerated`

Whether hardware-accelerated rendering is enabled for all
activities and views in this application. It's `"true"` if it is
enabled and `"false"` if not. The default value is `"true"` if you set
either [`minSdkVersion`](https://developer.android.com/guide/topics/manifest/uses-sdk-element#min)
or [`targetSdkVersion`](https://developer.android.com/guide/topics/manifest/uses-sdk-element#target)
to `"14"` or higher. Otherwise, it's `"false"`.

Starting from Android 3.0 (API level 11), a hardware-accelerated OpenGL renderer is
available to applications to improve performance for many common 2D graphics
operations. When the hardware-accelerated renderer is enabled, most operations
in Canvas, Paint, Xfermode, ColorFilter, Shader, and Camera are accelerated.

This results in smoother animations, smoother scrolling, and improved
responsiveness overall, even for applications that don't explicitly make use
the framework's OpenGL libraries.

Not all of the OpenGL 2D operations are accelerated. If you enable
the hardware-accelerated renderer, test your application so that it can
make use of the renderer without errors.

For more information, read the
[Hardware acceleration](https://developer.android.com/guide/topics/graphics/hardware-accel)
guide.

## `android:intentMatchingFlags`

Use this attribute to fine-tune how the system matches incoming intents to app
components. By default, no special matching rules are applied.

This attribute can be specified on the `<application>` tag
as well as on component tags, including `<activity>`,
`<activity-alias>`, `<receiver>`,
`<service>`, and `<provider>`. The value
set on a component overrides the value set on the
`<application>` tag.

The value must be one or more of the following flags, separated by '`|`':

| Flag | Description |
|---|---|
| `none` | Disables all special matching rules for incoming intents. When specifying multiple flags, conflicting values are resolved by giving precedence to the `none` flag. |
| `enforceIntentFilter` | Enforces stricter matching for incoming intents: - Explicit intents must match the target component's intent filter. - Intents without an action don't match any intent filter. |
| `allowNullAction` | Relaxes the matching rules to allow intents without an action to match. This flag is used in conjunction with `enforceIntentFilter` to achieve the following behavior: - Explicit intents must match the target component's intent filter. - Intents without an action are allowed to match any intent filter. |

For more information, see the
[Safer Intents](https://developer.android.com/about/versions/16/behavior-changes-16#safer-intents)
section in the Android 16 (API level 36) behavior changes.

## `android:largeHeap`

Whether the application's processes are created with a large Dalvik heap. This applies to
all processes created for the application. It only applies to the first application loaded into a
process. If you're using a shared user ID to let multiple applications use a process, they all
must use this option consistently to avoid unpredictable results.

Most apps don't need this and instead focus on reducing their overall memory usage for
improved performance. Enabling this also doesn't guarantee a fixed increase in available memory,
because some devices are constrained by their total available memory.

To query the available memory size at runtime, use the methods `getMemoryClass()` or `getLargeMemoryClass()`.

## `android:networkSecurityConfig`

Specifies the name of the XML file that contains your application's
[Network security
configuration](https://developer.android.com/training/articles/security-config). The value is a reference to the XML resource file
containing the configuration.

This attribute was added in API level 24.

## `android:pageSizeCompat`

Overrides the user or platform compatibility settings for 16 KB page
sizes, which lets you force page-agnostic compatibility mode on or off for
this application.

For more information, see the guide on
[supporting 16 KB page sizes](https://developer.android.com/guide/practices/page-sizes).

## `android:permission`

The name of a permission that clients need in order to interact
with the application. This attribute is a convenient way to set a
permission that applies to all of the application's components. It is
overwritten by setting the `permission` attributes of individual
components.

For more information about permissions, see the
[Permissions](https://developer.android.com/guide/topics/manifest/manifest-intro#perms)
section in the app manifest overview and
[Security tips](https://developer.android.com/guide/topics/security/security).

## `android:persistent`

Whether the application remains running at all times. It's
`"true"` if it does and `"false"` if not. The default value
is `"false"`. Applications don't normally set this flag.
Persistence mode is intended only for certain system applications.

## `android:process`

The name of a process where all components of the application run.
Each component can override this default by setting its own `process`
attribute.

By default, Android creates a process for an application when the first
of its components needs to run. All components then run in that process.
The name of the default process matches the package name set by the
`<manifest>` element.

By setting this attribute to a process name that's shared with another
application, you can arrange for components of both applications to run in
the same process, but only if the two applications also share a
user ID and are signed with the same certificate.

If the name assigned to this attribute begins with a colon (`:`), a new
process, private to the application, is created when it's needed.
If the process name begins with a lowercase character, a global process
of that name is created. A global process can be shared with other
applications, reducing resource usage.

## `android:requiredAccountType`

Specifies the account type required by the application to function.
If your app requires an `Account`, the value for this attribute must
correspond to the account authenticator
type used by your app, as defined by `AuthenticatorDescription`,
such as `"com.google"`.

The default value is null and indicates that the application
can work *without* any accounts.

Because restricted profiles
can't add accounts, specifying this attribute makes your app
unavailable from a restricted profile unless you also declare
[`android:restrictedAccountType`](https://developer.android.com/guide/topics/manifest/application-element#restrictedAccountType) with
the same value.

**Caution:**
If the account data might reveal personally identifiable information, it's important
that you declare this attribute and leave [`android:restrictedAccountType`](https://developer.android.com/guide/topics/manifest/application-element#restrictedAccountType) null, so that restricted profiles cannot use
your app to access personal information that belongs to the owner user.

This attribute was added in API level 18.

## `android:restrictedAccountType`

Specifies the account type required by this application and indicates that restricted profiles
can access such accounts that belong to the owner user. If your app requires an
`Account` and restricted profiles *can*
access the primary user's accounts, the value for this attribute must
correspond to the account authenticator type used by your app, as
defined by `AuthenticatorDescription`, such as `"com.google"`.

The default value is null and indicates that the application can work *without* any
accounts.

**Caution:**
Specifying this attribute lets restricted profiles use your
app with accounts that belong to the owner user, which might reveal personally identifiable
information. If the account might reveal personal details, *don't*
use this attribute. Instead, declare the [`android:requiredAccountType`](https://developer.android.com/guide/topics/manifest/application-element#requiredAccountType) attribute
to make your app unavailable to restricted profiles.

This attribute was added in API level 18.

## `android:taskAffinity`

An affinity name that applies to all activities within the application,
except for those that set a different affinity with their own
`taskAffinity`
attributes. See that attribute for more information.

By default, all activities within an application share the same
affinity. The name of that affinity is the same as the package name
set by the
`<manifest>` element.

## `android:testOnly`

Indicates whether this application is only for testing purposes. For example,
it might expose functionality or data outside of itself that can cause a security
hole, but be useful for testing. This kind of APK only installs
through `adb`. You can't publish it to Google Play.

Android Studio automatically adds this attribute when you click **Run**.

## `android:usesCleartextTraffic`

Indicates whether the app intends to use cleartext network traffic, such as cleartext HTTP.
The default value for apps that target API level 27 or lower is `"true"`. Apps that
target API level 28 or higher default to `"false"`.

**Note:**
This attribute is getting deprecated and will be ignored for apps targeting API levels 38 and above.
Specify a [Network Security Configuration](https://developer.android.com/training/articles/security-config#CleartextTraffic) to control cleartext traffic for API levels 24 and above.
If your app targets API levels 23 and below, you must specify `android:usesCleartextTraffic` in addition to a Network Security Config.

When the attribute is set to `"false"`, platform components, for example, HTTP and FTP
stacks, `DownloadManager`, and
`MediaPlayer`, refuse the
app's requests to use cleartext traffic.

Third-party libraries are strongly encouraged to honor this
setting as well. The key reason for avoiding cleartext traffic is the lack of confidentiality,
authenticity, and protections against tampering. A network attacker can eavesdrop on transmitted
data and also modify it without being detected.

This flag is honored on a best-effort basis because it's impossible to prevent all cleartext
traffic from Android applications given the level of access provided to them. For example, there's
no expectation that the `Socket` API honors
this flag, because it can't determine whether its traffic is in cleartext.

However, most
network traffic from applications is handled by higher-level network stacks and components, which can
honor this flag by either reading it from
`ApplicationInfo.flags`
or
`NetworkSecurityPolicy.isCleartextTrafficPermitted()`.

**Note:**
`WebView` honors this attribute for
applications targeting API level 26 and higher.

During app development, StrictMode can be used to identify any cleartext traffic from the app.
For more information, see
`StrictMode.VmPolicy.Builder.detectCleartextNetwork()`.

This attribute was added in API level 23.

This flag is ignored on Android 7.0 (API level 24) and above if an Android Network Security
Config is present.

## `android:vmSafeMode`

Indicates whether the app wants the virtual machine (VM) to operate
in safe mode. The default value is `"false"`.

This attribute was added in API level 8, where a value of `"true"`
disabled the Dalvik just-in-time (JIT) compiler.

This attribute was adapted in API level 22, where a value of `"true"`
disabled the ART ahead-of-time (AOT) compiler.

## Detail Files

- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element.md` — element structure, backup/restore summary, and index of the other 39 attributes; open with `muse.read` first for any `<application>` question.
- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element-backup-restore.md` — full text for the 11 backup, restore, and user-data attributes; open with `muse.read` when configuring backup, transfer, or restore behaviour.
- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element-identity-ui.md` — full text for the 16 identity, UI, and presentation attributes; open with `muse.read` when setting label, icon, theme, category, locale, RTL, or multi-window behaviour.
