# Engage Watch — broadcast receiver detail

Detail for `references/android/guide/playcore/engage/watch.md`. Open when
implementing the publish-request `BroadcastReceiver`. Kotlin shown; Java
mirrors it with `new IntentFilter(...)` and the fully qualified
`com.google.android.engage.service.Intents` constants.

A receiver is required in addition to the periodic/event publish job. The
intents exist for app reactivation and forced data sync, are not sent
frequently, and fire when the Engage service judges content stale (e.g. a
week old), so content stays fresh even if the app has not run for a long
time. Register the receiver **both** ways:

1. **Dynamically** with `Context.registerReceiver()` — reaches apps still
   live in memory.
2. **Statically** with a `<receiver>` tag in `AndroidManifest.xml` —
   reaches the app when it is not running.

Actions and the publish call each should trigger:

- `com.google.android.engage.action.PUBLISH_RECOMMENDATION` →
  `publishRecommendationClusters`
- `com.google.android.engage.action.PUBLISH_FEATURED` →
  `publishFeaturedCluster`
- `com.google.android.engage.action.PUBLISH_CONTINUATION` →
  `publishContinuationCluster`

## Dynamic registration

```kotlin
class AppEngageBroadcastReceiver : BroadcastReceiver(){
  // Trigger recommendation cluster publish when PUBLISH_RECOMMENDATION broadcast
  // is received
  // Trigger featured cluster publish when PUBLISH_FEATURED broadcast is received
  // Trigger continuation cluster publish when PUBLISH_CONTINUATION broadcast
  // is received
}

fun registerBroadcastReceivers(context: Context){
  val context = context.applicationContext

// Register Recommendation Cluster Publish Intent
  context.registerReceiver(AppEngageBroadcastReceiver(),
                           IntentFilter(Intents.ACTION_PUBLISH_RECOMMENDATION),
                           com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION,
                           /*scheduler=*/null)

// Register Featured Cluster Publish Intent
  context.registerReceiver(AppEngageBroadcastReceiver(),
                           IntentFilter(Intents.ACTION_PUBLISH_FEATURED),
                           com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION,
                           /*scheduler=*/null)

// Register Continuation Cluster Publish Intent
  context.registerReceiver(AppEngageBroadcastReceiver(),
                           IntentFilter(Intents.ACTION_PUBLISH_CONTINUATION),
                           com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION,
                           /*scheduler=*/null)
}
```

## Static registration (AndroidManifest.xml)

```xml
<application>
   <receiver
      android:name=".AppEngageBroadcastReceiver"
      android:permission="com.google.android.engage.REQUEST_ENGAGE_DATA"
      android:exported="true"
      android:enabled="true">
      <intent-filter>
         <action android:name="com.google.android.engage.action.PUBLISH_RECOMMENDATION" />
      </intent-filter>
      <intent-filter>
         <action android:name="com.google.android.engage.action.PUBLISH_FEATURED" />
      </intent-filter>
      <intent-filter>
         <action android:name="com.google.android.engage.action.PUBLISH_CONTINUATION" />
      </intent-filter>
   </receiver>
</application>
```
