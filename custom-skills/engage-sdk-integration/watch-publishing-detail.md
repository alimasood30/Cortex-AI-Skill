# Engage Watch publishing — API detail and code

Detail for `references/android/guide/playcore/engage/watch.md`. Open when
implementing `AppEngagePublishClient` calls. Kotlin shown throughout; Java
mirrors the same builders with `new` and semicolons.

Publish rules that apply to every publish API: publishing is an upsert that
replaces existing content in one transaction — never call delete then
publish to replace content. On error the whole request is rejected and the
existing state is kept. Run publishing in the background (e.g. WorkManager),
on a regular schedule or on events (app open, item added to cart).

`AppEngagePublishClient` APIs: `isServiceAvailable`,
`publishRecommendationClusters`, `publishFeaturedCluster`,
`publishContinuationCluster`, `publishUserAccountManagementRequest`,
`updatePublishStatus`, `deleteRecommendationsClusters`,
`deleteFeaturedCluster`, `deleteContinuationCluster`,
`deleteUserManagementCluster`, `deleteClusters`.

## `isServiceAvailable` (v1.6.0+, recommended)

Check availability per cluster type you intend to publish, via a
`ServiceAvailabilityRequest`; the result is a map from cluster type to
boolean. An unsuccessful task means the IPC call itself failed (retry /
error handling), which is different from a type being unavailable.

| Cluster type | Constant | Value |
|---|---|---|
| Unknown | `TYPE_UNKNOWN` | 0 |
| Recommendation | `TYPE_RECOMMENDATION` | 1 |
| Featured | `TYPE_FEATURED` | 2 |
| Continuation | `TYPE_CONTINUATION` | 3 |
| User Management | `TYPE_ENGAGEMENT` | 8 |
| Subscription | `TYPE_SUBSCRIPTION` | 12 |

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
        // IPC call failed; error handling / retry
    }
}
```

To automate the 1.6.0 migration with an AI coding tool, the guide suggests
prompting: "Use the engage-sdk-integration skill to use Engage SDK 1.6.0 and
refactor isServiceAvailable to pass ServiceAvailabilityRequest for
publishing all cluster types."

### Conditional availability

Some apps use intermittent ingestion (service enabled/disabled to reduce
serving costs), which hurts UX: stale content is not presented and some
surfaces are not served. From v1.6.0, availability can be checked per
cluster type. Under intermittent ingestion, Continuation clusters (Continue
Watching) stay enabled by default on all supported devices while other
types (e.g. Recommendations) toggle intermittently. If that default does
not fit, contact engage-developers@google.com.

### Pre-1.6.0 form (deprecated)

`client.isServiceAvailable` with no request returned a single boolean:
true = publish, false = take no further action, unsuccessful task = IPC
failure.

Either way, keep a periodic job rechecking availability: it can change with
Android version upgrades, app upgrades, installs, and uninstalls, and data
should publish once the service becomes available.

## Publish calls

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

client.publishFeaturedCluster(
    PublishFeaturedClusterRequest.Builder()
      .setFeaturedCluster(
        FeaturedCluster.Builder()
          .addEntity(entity1)
          .addEntity(entity2)
          .build())
      .build())

client.publishContinuationCluster(
    PublishContinuationClusterRequest.Builder()
      .setContinuationCluster(
        ContinuationCluster.Builder()
          .addEntity(entity1)
          .addEntity(entity2)
          .build())
      .build())
```

## `publishUserAccountManagementRequest` (Sign In card)

Publishes a Sign In card whose action directs users to the app's sign-in
page so the app can publish (or personalize) content.

| Attribute | Requirement | Notes |
|---|---|---|
| Action URI | Required | Deep link to sign-in page |
| Image | Optional; required if no title | 16:9, 1264x712 |
| Title | Optional; required if no image | Card title |
| Action text | Optional | CTA text, e.g. "Sign in" |
| Subtitle | Optional | |

```kotlin
var SIGN_IN_CARD_ENTITY =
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

## `updatePublishStatus`

Strongly recommended whenever no cluster is published for an internal
business reason — and report `PUBLISHED` when content is published too.
Explicit status populates integration-health dashboards, stops Google
alerting on expected non-publishing, shows when data is/isn't published, and
may let Google nudge users to act so content can appear.

Status codes (`AppEngagePublishStatusCode`):

- `PUBLISHED` — content is published.
- `NOT_PUBLISHED_REQUIRES_SIGN_IN` — user not signed in.
- `NOT_PUBLISHED_REQUIRES_SUBSCRIPTION` — user not subscribed.
- `NOT_PUBLISHED_INELIGIBLE_LOCATION` — user location ineligible.
- `NOT_PUBLISHED_NO_ELIGIBLE_CONTENT` — no eligible content.
- `NOT_PUBLISHED_FEATURE_DISABLED_BY_CLIENT` — v1.3.1+.
- `NOT_PUBLISHED_CLIENT_ERROR` — v1.3.1+.
- `NOT_PUBLISHED_SERVICE_ERROR` — v1.3.1+.
- `NOT_PUBLISHED_OTHER` — contact engage-developers@google.com before using.

If content is unpublished because the user is not logged in, publish the
Sign In card; if that is not possible, report
`NOT_PUBLISHED_REQUIRES_SIGN_IN`.

```kotlin
client.updatePublishStatus(
   PublishStatusRequest.Builder()
     .setStatusCode(AppEngagePublishStatusCode.NOT_PUBLISHED_REQUIRES_SIGN_IN)
     .build())
```

## Delete calls

Delete only when there is no content to publish, and contact
engage-developers@google.com before using delete APIs. The single-cluster
deletes (`deleteRecommendationsClusters`, `deleteFeaturedCluster`,
`deleteContinuationCluster`, `deleteUserManagementCluster`) are available
from v1.1.0; each removes that cluster's data. `deleteClusters` deletes one
or many cluster types at once. On any delete error the request is rejected
and existing state is kept:

```kotlin
client.deleteRecommendationsClusters() // likewise Featured / Continuation / UserManagement

client.deleteClusters(
    DeleteClustersRequest.Builder()
      .addClusterType(ClusterType.TYPE_CONTINUATION)
      .addClusterType(ClusterType.TYPE_FEATURED)
      .addClusterType(ClusterType.TYPE_RECOMMENDATION)
      .build())
```

## Error handling

Listen to the publish task result so failures can be recovered and
resubmitted. Errors arrive as `AppEngageException` with an
`AppEngageErrorCode`:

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

| Code | Name | Meaning |
|---|---|---|
| 1 | `SERVICE_NOT_FOUND` | Service not available on this device |
| 2 | `SERVICE_NOT_AVAILABLE` | On device but unavailable now (e.g. explicitly disabled) |
| 3 | `SERVICE_CALL_EXECUTION_FAILURE` | Threading failure; can be retried |
| 4 | `SERVICE_CALL_PERMISSION_DENIED` | Caller not allowed to make the call |
| 5 | `SERVICE_CALL_INVALID_ARGUMENT` | Invalid data (e.g. too many clusters) |
| 6 | `SERVICE_CALL_INTERNAL` | Service-side error |
| 7 | `SERVICE_CALL_RESOURCE_EXHAUSTED` | Calls made too frequently |
