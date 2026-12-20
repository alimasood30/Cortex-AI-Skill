# Engage SDK — Other verticals: publishing, deletes, errors, broadcasts in full

Detail file for `otherverticals.md` in this directory. Open it for exact
`AppEngagePublishClient` call shapes in Kotlin and Java, `ClusterType` values,
publish-status codes, error codes, and broadcast registration code. The main
guide holds the rules that govern these calls (upsert semantics, when to
delete, availability checking, launch steps).

Run the publish job in the background (for example with WorkManager),
scheduled regularly or on events such as the user opening the app or adding
something to their cart.

## `isServiceAvailable`

Checks whether the service is available and content can be presented on the
device.

### SDK v1.6.0 and higher (recommended)

Pass a `ServiceAvailabilityRequest` naming every cluster type you intend to
publish; the result is a map from cluster type to availability. A failed task
means the IPC call itself failed — handle the error, for example by retrying.

| Cluster type | Constant | Value |
|---|---|---|
| Unknown | `TYPE_UNKNOWN` | 0 |
| Recommendation | `TYPE_RECOMMENDATION` | 1 |
| Featured | `TYPE_FEATURED` | 2 |
| Continuation | `TYPE_CONTINUATION` | 3 |
| Shopping Cart | `TYPE_SHOPPING_CART` | 4 |
| Food Reorder | `TYPE_FOOD_REORDER` | 5 |
| Food Shopping Cart | `TYPE_FOOD_SHOPPING_CART` | 6 |
| Food Shopping List | `TYPE_FOOD_SHOPPING_LIST` | 7 |
| User Management | `TYPE_ENGAGEMENT` | 8 |
| Shopping List | `TYPE_SHOPPING_LIST` | 9 |
| Shopping Reorder | `TYPE_SHOPPING_REORDER` | 10 |
| Shopping Order Tracking | `TYPE_SHOPPING_ORDER_TRACKING` | 11 |
| Subscription | `TYPE_SUBSCRIPTION` | 12 |
| Continue Search | `TYPE_CONTINUE_SEARCH` | 13 |
| Reservation | `TYPE_RESERVATION` | 14 |

Kotlin:

```kotlin
val request = ServiceAvailabilityRequest.Builder()
    .addIntendedClusterType(ClusterType.TYPE_CONTINUATION)
    .addIntendedClusterType(ClusterType.TYPE_RECOMMENDATION)
    .build()

client.isServiceAvailable(request).addOnCompleteListener { task ->
    if (task.isSuccessful) {
        val availabilityMap = task.result
        if (availabilityMap[ClusterType.TYPE_CONTINUATION] == true) {
            // Proceed with publishing continuation content
        }
        if (availabilityMap[ClusterType.TYPE_RECOMMENDATION] == true) {
            // Proceed with publishing recommendation content
        }
    } else {
        // The IPC call itself fails, proceed with error handling logic here,
        // such as retry.
    }
}
```

Java:

```java
ServiceAvailabilityRequest request =
    new ServiceAvailabilityRequest.Builder()
        .addIntendedClusterType(ClusterType.TYPE_CONTINUATION)
        .addIntendedClusterType(ClusterType.TYPE_RECOMMENDATION)
        .build();

client.isServiceAvailable(request).addOnCompleteListener(task -> {
    if (task.isSuccessful()) {
        Map<Integer, Boolean> availabilityMap = task.getResult();
        if (Boolean.TRUE.equals(availabilityMap.get(ClusterType.TYPE_CONTINUATION))) {
            // Proceed with publishing continuation content
        }
        if (Boolean.TRUE.equals(availabilityMap.get(ClusterType.TYPE_RECOMMENDATION))) {
            // Proceed with publishing recommendation content
        }
    } else {
        // The IPC call itself fails, proceed with error handling logic here,
        // such as retry.
    }
});
```

Conditional availability: some apps request a configuration that enables and
disables the Engage service intermittently to reduce serving costs, but stale
content then is not presented and some surfaces are not served. From v1.6.0,
availability can be checked per cluster type. Under intermittent ingestion,
Continuation clusters (Continue Reading, Reservations) stay enabled by
default on all supported devices, while other cluster types (such as
Recommendations) are enabled and disabled intermittently. If that default
does not suit the app, contact engage-developers@google.com.

To automate the migration with an AI coding tool, the suggested prompt is:
"Use the engage-sdk-integration skill to use Engage SDK 1.6.0 and refactor
isServiceAvailable to pass ServiceAvailabilityRequest for publishing all
cluster types."

### Before v1.6.0 (deprecated)

The no-argument form returns a single boolean. Keep a periodic job checking
availability either way: it can change with Android version upgrades, app
upgrades, installs, and uninstalls, and data can be published once the
service becomes available.

Kotlin:

```kotlin
client.isServiceAvailable.addOnCompleteListener { task ->
    if (task.isSuccessful) {
        if (task.result) {
            // Service is available on the device, proceed with content publish calls.
        } else {
            // Service is not available, no further action is needed.
        }
    } else {
        // The IPC call itself fails, proceed with error handling logic here,
        // such as retry.
    }
}
```

Java:

```java
client.isServiceAvailable().addOnCompleteListener(task -> {
    if (task.isSuccessful()) {
        if (task.getResult()) {
            // Service is available on the device, proceed with content publish calls.
        } else {
            // Service is not available, no further action is needed.
        }
    } else {
        // The IPC call itself fails, proceed with error handling logic here,
        // such as retry.
    }
});
```

## Publish calls

Every publish API is an upsert: in one transaction the partner's existing
data for that cluster is removed and the request data is parsed and stored.
On error the entire request is rejected and the existing state is maintained.
Never call delete then publish to replace content.

### `publishRecommendationClusters`

Kotlin:

```kotlin
client.publishRecommendationClusters(
    PublishRecommendationClustersRequest.Builder()
        .addRecommendationCluster(
            RecommendationCluster.Builder()
                .addEntity(entity1)
                .addEntity(entity2)
                .setTitle("Top Picks For You")
                .build()
        )
        .build()
)
```

Java:

```java
client.publishRecommendationClusters(
    new PublishRecommendationClustersRequest.Builder()
        .addRecommendationCluster(
            new RecommendationCluster.Builder()
                .addEntity(entity1)
                .addEntity(entity2)
                .setTitle("Top Picks For You")
                .build())
        .build());
```

### `publishFeaturedCluster`

Kotlin:

```kotlin
client.publishFeaturedCluster(
    PublishFeaturedClusterRequest.Builder()
        .setFeaturedCluster(
            FeaturedCluster.Builder()
                .addEntity(entity1)
                .addEntity(entity2)
                .build())
        .build())
```

Java:

```java
client.publishFeaturedCluster(
    new PublishFeaturedClusterRequest.Builder()
        .setFeaturedCluster(
            new FeaturedCluster.Builder()
                .addEntity(entity1)
                .addEntity(entity2)
                .build())
        .build());
```

### `publishContinuationCluster`

Kotlin:

```kotlin
client.publishContinuationCluster(
    PublishContinuationClusterRequest.Builder()
        .setContinuationCluster(
            ContinuationCluster.Builder()
                .addEntity(entity1)
                .addEntity(entity2)
                .build())
        .build())
```

Java:

```java
client.publishContinuationCluster(
    new PublishContinuationClusterRequest.Builder()
        .setContinuationCluster(
            new ContinuationCluster.Builder()
                .addEntity(entity1)
                .addEntity(entity2)
                .build())
        .build());
```

### `publishUserAccountManagementRequest` (Sign In card)

Publishes a Sign In card directing the user to the app's sign-in page so the
app can publish content, or more personalized content.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | Deep link to the sign-in page |
| Image | Optional | If not provided, title must be provided; 16:9, 1264x712 |
| Title | Optional | If not provided, image must be provided |
| Action text | Optional | CTA text, e.g. "Sign in" |
| Subtitle | Optional | |

Kotlin:

```kotlin
val SIGN_IN_CARD_ENTITY =
    SignInCardEntity.Builder()
        .addPosterImage(
            Image.Builder()
                .setImageUri(Uri.parse("http://www.x.com/image.png"))
                .setImageHeightInPixel(500)
                .setImageWidthInPixel(500)
                .build())
        .setActionText("Sign In")
        .setActionUri(Uri.parse("http://xx.com/signin"))
        .build()

client.publishUserAccountManagementRequest(
    PublishUserAccountManagementRequest.Builder()
        .setSignInCardEntity(SIGN_IN_CARD_ENTITY)
        .build())
```

Java:

```java
SignInCardEntity SIGN_IN_CARD_ENTITY =
    new SignInCardEntity.Builder()
        .addPosterImage(
            new Image.Builder()
                .setImageUri(Uri.parse("http://www.x.com/image.png"))
                .setImageHeightInPixel(500)
                .setImageWidthInPixel(500)
                .build())
        .setActionText("Sign In")
        .setActionUri(Uri.parse("http://xx.com/signin"))
        .build();

client.publishUserAccountManagementRequest(
    new PublishUserAccountManagementRequest.Builder()
        .setSignInCardEntity(SIGN_IN_CARD_ENTITY)
        .build());
```

## `updatePublishStatus`

Strongly recommended in all scenarios, including when content is published
(`PUBLISHED`): dashboards use the explicit status for integration health and
metrics, a `NOT_PUBLISHED` status confirms an expected situation so Google
avoids false app-health alerts, it shows when data is published versus not,
and Google may use the codes to nudge the user to act in the app. If content
is unpublished because the user is not signed in, publish the Sign In card;
if that is not possible, report `NOT_PUBLISHED_REQUIRES_SIGN_IN`.

All codes are `AppEngagePublishStatusCode` values:

| Code | Meaning |
|---|---|
| `PUBLISHED` | Content is published |
| `NOT_PUBLISHED_REQUIRES_SIGN_IN` | User is not signed in |
| `NOT_PUBLISHED_REQUIRES_SUBSCRIPTION` | User is not subscribed |
| `NOT_PUBLISHED_INELIGIBLE_LOCATION` | User location is ineligible |
| `NOT_PUBLISHED_NO_ELIGIBLE_CONTENT` | No eligible content |
| `NOT_PUBLISHED_FEATURE_DISABLED_BY_CLIENT` | Feature disabled by the client (v1.3.1+) |
| `NOT_PUBLISHED_CLIENT_ERROR` | Client error (v1.3.1+) |
| `NOT_PUBLISHED_SERVICE_ERROR` | Service error (v1.3.1+) |
| `NOT_PUBLISHED_OTHER` | Other reason — reach out to engage-developers@google.com before using |

Kotlin:

```kotlin
client.updatePublishStatus(
    PublishStatusRequest.Builder()
        .setStatusCode(AppEngagePublishStatusCode.NOT_PUBLISHED_REQUIRES_SIGN_IN)
        .build())
```

Java:

```java
client.updatePublishStatus(
    new PublishStatusRequest.Builder()
        .setStatusCode(AppEngagePublishStatusCode.NOT_PUBLISHED_REQUIRES_SIGN_IN)
        .build());
```

## Delete calls

Call delete APIs only when there is no content to publish, never as a step
before publishing, and contact engage-developers@google.com before using
them. The four single-cluster deletes are available from v1.1.0. On error the
request is rejected and existing state is maintained.

- `deleteRecommendationsClusters()` — removes Recommendation cluster data.
- `deleteFeaturedCluster()` — removes Featured cluster data.
- `deleteContinuationCluster()` — removes Continuation cluster data.
- `deleteUserManagementCluster()` — removes UserAccountManagement cluster data.

Each is a no-argument call in Kotlin and Java (Java adds the semicolon).

`deleteClusters` deletes one or many cluster types at once:

Kotlin:

```kotlin
client.deleteClusters(
    DeleteClustersRequest.Builder()
        .addClusterType(ClusterType.TYPE_CONTINUATION)
        .addClusterType(ClusterType.TYPE_FEATURED)
        .addClusterType(ClusterType.TYPE_RECOMMENDATION)
        .build())
```

Java:

```java
client.deleteClusters(
    new DeleteClustersRequest.Builder()
        .addClusterType(ClusterType.TYPE_CONTINUATION)
        .addClusterType(ClusterType.TYPE_FEATURED)
        .addClusterType(ClusterType.TYPE_RECOMMENDATION)
        .build());
```

## Error handling

Listen to the publish task result so a failed task can be recovered and
resubmitted. Errors arrive as `AppEngageException` carrying an
`@AppEngageErrorCode`.

Kotlin:

```kotlin
client.publishRecommendationClusters(
        PublishRecommendationClustersRequest.Builder()
            .addRecommendationCluster(..)
            .build())
    .addOnCompleteListener { task ->
        if (task.isSuccessful) {
            // do something
        } else {
            val exception = task.exception
            if (exception is AppEngageException) {
                @AppEngageErrorCode val errorCode = exception.errorCode
                if (errorCode == AppEngageErrorCode.SERVICE_NOT_FOUND) {
                    // do something
                }
            }
        }
    }
```

Java:

```java
client.publishRecommendationClusters(
        new PublishRecommendationClustersRequest.Builder()
            .addRecommendationCluster(...)
            .build())
    .addOnCompleteListener(
        task -> {
            if (task.isSuccessful()) {
                // do something
            } else {
                Exception exception = task.getException();
                if (exception instanceof AppEngageException) {
                    @AppEngageErrorCode
                    int errorCode = ((AppEngageException) exception).getErrorCode();
                    if (errorCode == AppEngageErrorCode.SERVICE_NOT_FOUND) {
                        // do something
                    }
                }
            }
        });
```

| Code | Name | Note |
|---|---|---|
| 1 | `SERVICE_NOT_FOUND` | Service not available on the device |
| 2 | `SERVICE_NOT_AVAILABLE` | Service on device but unavailable at call time, e.g. explicitly disabled |
| 3 | `SERVICE_CALL_EXECUTION_FAILURE` | Threading failure; can be retried |
| 4 | `SERVICE_CALL_PERMISSION_DENIED` | Caller not allowed to make the call |
| 5 | `SERVICE_CALL_INVALID_ARGUMENT` | Invalid data, e.g. more than the allowed number of clusters |
| 6 | `SERVICE_CALL_INTERNAL` | Service-side error |
| 7 | `SERVICE_CALL_RESOURCE_EXHAUSTED` | Calls made too frequently |

## Broadcast intents

Besides the publish job, a [`BroadcastReceiver`](https://developer.android.com/reference/android/content/BroadcastReceiver) is required. Broadcasts serve
app reactivation and forced data sync; they are infrequent, sent when the
Engage service judges content may be stale (for example a week old), so users
get fresh content even if the app has not run for a long time. Register the
receiver both ways:

- Dynamically with `Context.registerReceiver()`, for apps still live in memory.
- Statically with a `<receiver>` tag in `AndroidManifest.xml`, so the app
  receives broadcasts and can publish when it is not running.

| Intent | Recommended response |
|---|---|
| `com.google.android.engage.action.PUBLISH_RECOMMENDATION` | `publishRecommendationClusters` |
| `com.google.android.engage.action.PUBLISH_FEATURED` | `publishFeaturedCluster` |
| `com.google.android.engage.action.PUBLISH_CONTINUATION` | `publishContinuationCluster` |

Dynamic registration, Kotlin:

```kotlin
class AppEngageBroadcastReceiver : BroadcastReceiver() {
    // Trigger recommendation cluster publish when PUBLISH_RECOMMENDATION is received
    // Trigger featured cluster publish when PUBLISH_FEATURED is received
    // Trigger continuation cluster publish when PUBLISH_CONTINUATION is received
}

fun registerBroadcastReceivers(context: Context) {
    val appContext = context.applicationContext

    appContext.registerReceiver(AppEngageBroadcastReceiver(),
        IntentFilter(Intents.ACTION_PUBLISH_RECOMMENDATION),
        com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION,
        /*scheduler=*/null)

    appContext.registerReceiver(AppEngageBroadcastReceiver(),
        IntentFilter(Intents.ACTION_PUBLISH_FEATURED),
        com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION,
        /*scheduler=*/null)

    appContext.registerReceiver(AppEngageBroadcastReceiver(),
        IntentFilter(Intents.ACTION_PUBLISH_CONTINUATION),
        com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION,
        /*scheduler=*/null)
}
```

Dynamic registration, Java:

```java
class AppEngageBroadcastReceiver extends BroadcastReceiver {
    // Trigger recommendation cluster publish when PUBLISH_RECOMMENDATION is received
    // Trigger featured cluster publish when PUBLISH_FEATURED is received
    // Trigger continuation cluster publish when PUBLISH_CONTINUATION is received
}

public static void registerBroadcastReceivers(Context context) {
    context = context.getApplicationContext();

    context.registerReceiver(new AppEngageBroadcastReceiver(),
        new IntentFilter(com.google.android.engage.service.Intents.ACTION_PUBLISH_RECOMMENDATION),
        com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION,
        /*scheduler=*/null);

    context.registerReceiver(new AppEngageBroadcastReceiver(),
        new IntentFilter(com.google.android.engage.service.Intents.ACTION_PUBLISH_FEATURED),
        com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION,
        /*scheduler=*/null);

    context.registerReceiver(new AppEngageBroadcastReceiver(),
        new IntentFilter(com.google.android.engage.service.Intents.ACTION_PUBLISH_CONTINUATION),
        com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION,
        /*scheduler=*/null);
}
```

Static registration, `AndroidManifest.xml`:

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
