# `<application>` — backup, restore, and user data

Full attribute reference for the backup/restore-related `<application>` attributes. Open when configuring Auto Backup, data extraction rules, a `BackupAgent`, or restore behaviour.

## `android:allowBackup`

Whether to let the application participate in the backup
and restore infrastructure. If this attribute is set to `"false"`, no
backup or restore of the application is ever performed, disabling all cloud backups
and device-to-device (D2D) transfers, even by a full-system backup that otherwise
causes all application data to save using `adb`. The default value of this
attribute is `"true"`. If your app processes sensitive data, you can keep
this attribute set to `"true"` and configure
[`android:dataExtractionRules`](https://developer.android.com/guide/topics/manifest/application-element#dataExtractionRules) to safely
exclude sensitive keys or temporary caches while preserving user preferences and
continuity.

**Note:** For apps targeting Android 12 (API level 31) or higher, this behavior
varies. On devices from some device manufacturers, you can't disable device-to-device migration
of your app's files.

However, you can disable cloud-based backup and restore of your app's files by setting
this attribute to `"false"`, even if your app targets Android 12 (API level 31) or
higher.

For more information, see the
[backup and restore](https://developer.android.com/about/versions/12/behavior-changes-12#backup-restore) section
of the page that describes behavior changes for apps targeting Android 12 (API level 31) or
higher.

## `android:allowClearUserData`

Whether to let the application reset user data. This data includes
flags, such as whether the user has seen introductory tooltips, as
well as user-customizable settings and preferences. The default value of this
attribute is `"true"`.

**Note:** Only apps that are part of the system image can
declare this attribute explicitly. Third-party apps can't include this
attribute in their manifest files.

For more information, see [Data backup overview](https://developer.android.com/guide/topics/data/backup).

## `android:backupAgent`

The name of the class that implements the application's backup agent,
a subclass of `BackupAgent`. The attribute value is
a fully qualified class name, such as `"com.example.project.MyBackupAgent"`.
However, as a shorthand, if the first character of the name is a period,
for example, `".MyBackupAgent"`, it is appended to the
package name specified in the
`<manifest>`
element.

There is no default. The name must be specific.

## `android:backupInForeground`

Indicates that
[Auto Backup](https://developer.android.com/guide/topics/data/autobackup) operations
can be performed on this app even if the app is in a foreground-equivalent
state. The system shuts down an app during auto backup operation,
so use this attribute with caution. Setting this flag to `"true"` can impact app
behavior while the app is active.

The default value is `"false"`, which means that the OS avoids
backing up the app while it's running in the foreground, such as a music app
that is actively playing music using a service in the
`startForeground()` state.

## `android:dataExtractionRules`

Applications can set this attribute to an XML resource where they specify the
rules determining which files and directories can be copied from the device as part of backup or
transfer operations.

For information about the format of the XML file, see [Backup and restore](https://developer.android.com/about/versions/12/behavior-changes-12#backup-restore).

## `android:fullBackupContent`

This attribute points to an XML file that contains full backup rules for
[Auto Backup](https://developer.android.com/guide/topics/data/autobackup).
These rules determine what files get backed up. For more information, see the
[XML config syntax](https://developer.android.com/guide/topics/data/autobackup#XMLSyntax)
for Auto Backup.

This attribute is optional. If it is not specified, by default, Auto Backup
includes most of your app's files. For more information, see
[Files that are backed up](https://developer.android.com/guide/topics/data/autobackup#Files).

## `android:fullBackupOnly`

This attribute indicates whether to use
[Auto Backup](https://developer.android.com/guide/topics/data/autobackup) on devices
where it is available. If set to `"true"`, then your app performs
Auto Backup when installed on a device running Android 6.0 (API level 23) or
higher. On older devices, your app ignores this attribute and performs
[key/value backups](https://developer.android.com/guide/topics/data/keyvaluebackup).

The default value is `"false"`.

## `android:hasFragileUserData`

Whether to show the user a prompt to
keep the app's data when the user uninstalls the app. The default value is `"false"`.

## `android:killAfterRestore`

Whether the application terminates after its
settings have been restored during a full-system restore operation.
Single-package restore operations never cause the application to
shut down. Full-system restore operations typically only occur once,
when the phone is first set up. Third-party applications don't normally
need to use this attribute.

The default is `"true"`, which means that after the application
finishes processing its data during a full-system restore, it terminates.

## `android:requestLegacyExternalStorage`

Whether the application wants to opt out of
[scoped storage](https://developer.android.com/training/data-storage/files/external-scoped).

**Note:** Depending on changes related to policy or app
compatibility, the system might not honor this opt-out request.

## `android:restoreAnyVersion`

Indicates that the application is prepared to attempt a restore of any
backed-up data set, even if the backup was stored by a newer version
of the application than is currently installed on the device. Setting
this attribute to `"true"` lets the Backup Manager
attempt a restore even when a version mismatch suggests that the data is incompatible. *Use with caution!*

The default value of this attribute is `"false"`.

## Detail Files

- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element.md` — element structure, backup/restore summary, and index of the other 39 attributes; open with `muse.read` first for any `<application>` question.
- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element-identity-ui.md` — full text for the 16 identity, UI, and presentation attributes; open with `muse.read` when setting label, icon, theme, category, locale, RTL, or multi-window behaviour.
- `~/workspace/custom-skills/restore-credentials/references/android/guide/topics/manifest/application-element-runtime-security.md` — full text for the 23 runtime, security, and component attributes; open with `muse.read` when configuring processes, permissions, accounts, intent matching, native code, or network security.
