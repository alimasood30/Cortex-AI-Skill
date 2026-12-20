# Engage SDK for reading content

> **Important:** Engage SDK has superseded Media Home, which is now deprecated. Migrate an existing Media Home integration to Engage SDK to publish to more devices and form factors. Questions: [engage-developers@google.com](mailto:engage-developers@google.com).

Engage SDK delivers personalized recommendations and continuation content across on-device surfaces such as [Collections](https://android-developers.googleblog.com/2024/07/introducing-collections-powered-by-engage-sdk.html), [Entertainment Space](https://blog.google/products/android/entertainment-space/), and the Play Store. It adds less than 50 KB (compressed) to the average APK and takes most apps about a week of developer time. See the [business site](http://play.google.com/console/about/programs/EngageSDK).

This guide covers reading content: eBooks, audiobooks, comics/manga, blogs, news, and magazines.

## Category support and surfaces

Eligibility depends on the app's content category:

| Status | Content category or use case | Supported surfaces |
|---|---|---|
| **Supported** (all surfaces) | eBooks; comics & manga; audiobooks; UGC long-form reading services; blogs | Collections; Entertainment Space; Play Store Apps tab; Play Store You tab (personalized recommendations & continuation only); Play Store store listing page |
| **Partially supported** (some surfaces) | News & magazines | Collections; Entertainment Space |
| **Not supported** | eBook or PDF reader; book reviews; encyclopedia / dictionary; translator; religious text | — |

### News apps

Play Store eligibility aligns with [Play Premium Growth Tools](https://play.google.com/console/about/guides/premium-growth-tools/). News articles and video clips are ineligible for the Play Store but eligible for Collections and Entertainment Space; non-traditional news content such as podcasts and recipes may be eligible for the Play Store:

| Entity type | Collections | Entertainment Space | Play Store |
|---|---|---|---|
| News article | Yes (Read tab) | Yes (Read tab) | No |
| Video clip | Yes (Watch tab) | Yes (Watch tab) | No |
| Podcast | Yes (Listen tab) | Yes (Listen tab) | Yes |
| Recipe | Yes (Food tab) | No | Yes |

For content types not listed, contact [engage-developers@google.com](mailto:engage-developers@google.com) to clarify Play Store eligibility.

## Android skill

Use the Engage SDK [Android skill](https://developer.android.com/tools/agents/android-skills) ([GitHub](https://github.com/android/skills/tree/main/play/engage-sdk-integration)) to integrate, debug, and resolve implementation issues. Install it from the [Android CLI](https://developer.android.com/tools/agents/android-cli):

```
android skills add engage-sdk-integration
```

## Clusters and limits

Three cluster types:

- **Recommendation** — personalized suggestions from a single developer partner. A Recommendation Cluster is the UI grouping; an **entity** is one item in it (an ebook, audiobook, book series, etc.). [Figure 1: cluster](https://developer.android.com/static/images/guide/playcore/engage/read-term-1.png), [Figure 2: entity](https://developer.android.com/static/images/guide/playcore/engage/read-term-2.png).
- **Continuation** — unfinished books from multiple partners in one grouping; each partner may broadcast at most 10 entities. [Figure 3](https://developer.android.com/static/images/guide/playcore/engage/read-term-3.png).
- **Featured** — a selection from multiple partners in a single cluster near the top of the UI, above all Recommendation clusters; each partner may broadcast up to 10 entities. [Figure 4](https://developer.android.com/static/images/guide/playcore/engage/read-term-4.png).

| Cluster type | Cluster limits | Maximum entities in a cluster |
|---|---|---|
| Recommendation | At most 7 | At most 50 |
| Continuation | At most 1 | At most 20 |
| Featured | At most 1 | At most 20 |

The design is based on a [bound service](https://developer.android.com/guide/components/bound-services).

## Pre-work

Minimum API level: 19. Add the library (and make sure its repository is in the project's `build.gradle`):

```groovy
dependencies {
    implementation 'com.google.android.engage:engage-core:1.6.0'
}
```

## Step 1: Provide entity data

Supported Read entities: `EbookEntity`, `AudiobookEntity`, `BookSeriesEntity`.

Common to all three:

- **Required:** name; poster images (at least one); author (at least one name); action link URI — the deep link into the provider app (deep links can be used for attribution; see the [FAQ](https://developer.android.com/guide/playcore/engage/faq#deeplinks-attribution)).
- **Optional:** description (within 200 characters); genre list; continue book type — `TYPE_CONTINUE` (resume an unfinished book), `TYPE_NEXT` (next in a series), `TYPE_NEW` (newly released); `DisplayTimeWindow` start/end timestamps (epoch milliseconds; unset means eligible to show).
- **Conditionally required in the Continuation cluster:** last engagement time (epoch milliseconds) and progress percentage complete (greater than 0, less than 100). Newly acquired items may be in the Continuation cluster.

Per type:

- `EbookEntity` — optional publish date (epoch milliseconds), price (free text), page count (positive integer), series name, and series unit index (1 is first; e.g. *Harry Potter and the Prisoner of Azkaban* is 3).
- `AudiobookEntity` — optional narrator (at least one name if provided), publish date (epoch milliseconds), price (free text), duration (positive value), series name, and series unit index.
- `BookSeriesEntity` — **book count is required** (number of books in the series).

### Image specifications

| Aspect ratio | Supported cluster(s) | Minimum pixels | Recommended pixels |
|---|---|---|---|
| Square (1x1) | All clusters | 300x300 | 1200x1200 |
| Landscape (1.91x1) | Featured and continuation | 600x314 | 1200x628 |
| Portrait (4x5) | Recommendation | 480x600 | 960x1200 |

Formats: PNG, JPG, static GIF, WebP. Maximum file size: 5120 KB. Keep important content in the center 80% (image safe area).

Full attribute tables and a builder example are in `read-entities.md` (see Detail Files).

## Step 2: Provide cluster data

Run the publish job in the background (for example with [WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager)), regularly or on events such as the user opening the app or adding something to their cart.

`AppEngagePublishClient` publishes clusters. Its APIs: `isServiceAvailable`, `publishRecommendationClusters`, `publishFeaturedCluster`, `publishContinuationCluster`, `publishUserAccountManagementRequest`, `updatePublishStatus`, `deleteRecommendationsClusters`, `deleteFeaturedCluster`, `deleteContinuationCluster`, `deleteUserManagementCluster`, `deleteClusters`.

**Publish APIs are upserts:** they replace existing content in one transaction — existing data from the partner is removed and the request data stored. Do not call delete then publish to replace content. On error the entire request is rejected and existing state is maintained. The same all-or-nothing rule applies to delete APIs.

### `isServiceAvailable` (v1.6.0 and higher, recommended)

Check availability per cluster type you intend to publish, via a `ServiceAvailabilityRequest`; the result is a map from cluster type to availability. An unsuccessful task means the IPC call itself failed — handle the error, e.g. retry.

| Cluster type | `ClusterType` constant | Integer value |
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
        // IPC call failed; error handling such as retry
    }
}
```

Conditional availability: some apps enable/disable the Engage service intermittently to reduce serving costs, but that leaves stale content unpresented and some surfaces unserved. From v1.6.0, Continuation clusters remain enabled by default across all supported devices while other cluster types are enabled and disabled intermittently. If that default does not suit your app, contact engage-developers@google.com.

Before v1.6.0, `isServiceAvailable` took no request and returned a single boolean; that form is deprecated (code in `read-publishing.md`).

Keep a periodic job checking availability: it can change with Android version upgrades, app upgrades, installs, and uninstalls, and data can then be published once the service becomes available.

### Publish calls

- `publishRecommendationClusters` — a list of `RecommendationCluster` objects (entities plus a title, e.g. "Reconnect with yourself"), via `PublishRecommendationClustersRequest`.
- `publishFeaturedCluster` — a `FeaturedCluster`, via `PublishFeaturedClusterRequest`.
- `publishContinuationCluster` — a `ContinuationCluster`, via `PublishContinuationClusterRequest`.
- `publishUserAccountManagementRequest` — a Sign In card (`SignInCardEntity`) directing users to the app's sign-in page so the app can publish content, or more personalized content. Metadata: action URI (required, deep link to sign-in); image (optional if title provided; 16x9, 1264x712); title (optional if image provided); action text (optional CTA text, e.g. "Sign in"); subtitle (optional).

Kotlin and Java code for each call is in `read-publishing.md`.

### `updatePublishStatus`

Strongly recommended whenever no clusters are published, and worth sending in all scenarios: the explicit status populates integration-health dashboards, lets Google avoid false app-health alerts when nothing is published for an expected reason (`NOT_PUBLISHED`), shows when data is and is not published, and may let Google nudge the user to act so they can see the content.

`AppEngagePublishStatusCode` values: `PUBLISHED`; `NOT_PUBLISHED_REQUIRES_SIGN_IN`; `NOT_PUBLISHED_REQUIRES_SUBSCRIPTION`; `NOT_PUBLISHED_INELIGIBLE_LOCATION`; `NOT_PUBLISHED_NO_ELIGIBLE_CONTENT`; `NOT_PUBLISHED_FEATURE_DISABLED_BY_CLIENT`, `NOT_PUBLISHED_CLIENT_ERROR`, and `NOT_PUBLISHED_SERVICE_ERROR` (all available in v1.3.1); `NOT_PUBLISHED_OTHER` (contact engage-developers@google.com before using).

If content is unpublished because the user is not signed in, publish the Sign In card; if that is not possible, call `updatePublishStatus` with `NOT_PUBLISHED_REQUIRES_SIGN_IN`.

### Delete calls

Call delete APIs only when there is no content to publish, and contact [engage-developers@google.com](mailto:engage-developers@google.com) before using them. `deleteRecommendationsClusters`, `deleteFeaturedCluster`, `deleteContinuationCluster`, and `deleteUserManagementCluster` each remove that cluster's data (these four are available from version 1.1.0). `deleteClusters` takes a `DeleteClustersRequest` with one or many `ClusterType` values and removes all matching clusters.

### Error handling

Listen to the publish task result so failures can be recovered and resubmitted. Errors arrive as an `AppEngageException` carrying an error code:

| Code | Name | Note |
|---|---|---|
| 1 | `SERVICE_NOT_FOUND` | Service not available on the device |
| 2 | `SERVICE_NOT_AVAILABLE` | Service on device but unavailable at call time (e.g. explicitly disabled) |
| 3 | `SERVICE_CALL_EXECUTION_FAILURE` | Threading failure; can be retried |
| 4 | `SERVICE_CALL_PERMISSION_DENIED` | Caller not allowed to make the call |
| 5 | `SERVICE_CALL_INVALID_ARGUMENT` | Invalid data (e.g. more than the allowed number of clusters) |
| 6 | `SERVICE_CALL_INTERNAL` | Service-side error |
| 7 | `SERVICE_CALL_RESOURCE_EXHAUSTED` | Calls made too frequently |

## Step 3: Handle broadcast intents

Besides the publish job, set up a [`BroadcastReceiver`](https://developer.android.com/reference/android/content/BroadcastReceiver) for publish requests. Broadcasts serve app reactivation and forced data sync; they are infrequent, sent only when the Engage Service judges content may be stale (for example, a week old), so users get fresh content even if the app has not run for a long time.

Register the receiver both ways:

- **Dynamically** with `Context.registerReceiver()` on the application context, using permission `com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION` — reaches apps still live in memory.
- **Statically** with a `<receiver>` tag in `AndroidManifest.xml` (`android:permission="com.google.android.engage.REQUEST_ENGAGE_DATA"`, `android:exported="true"`, `android:enabled="true"`) — reaches the app when it is not running.

Intents sent by the service, and the call to start on receipt:

- `com.google.android.engage.action.PUBLISH_RECOMMENDATION` → `publishRecommendationClusters`
- `com.google.android.engage.action.PUBLISH_FEATURED` → `publishFeaturedCluster`
- `com.google.android.engage.action.PUBLISH_CONTINUATION` → `publishContinuationCluster`

Full registration code is in `read-broadcasts.md`.

## Verification, FAQs, and next steps

- Verify the finished integration with the [Engage developer integration workflow](https://developer.android.com/guide/playcore/engage/workflow); see also the [FAQs](https://developer.android.com/guide/playcore/engage/faq).
- Email [engage-developers@google.com](mailto:engage-developers@google.com) with the integrated APK ready for Google testing.
- Google verifies and reviews internally and contacts you if changes are needed.
- When testing completes with no changes needed, Google notifies you that you can publish the updated APK to the Play Store.
- After Google confirms the APK is published, your Recommendation, Featured, and Continuation clusters become visible to users.

## Detail Files

- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/read-entities.md` — full `EbookEntity` / `AudiobookEntity` / `BookSeriesEntity` attribute tables, image specifications, and the `AudiobookEntity` builder example; open with `muse.read` when building entities or checking an attribute's requirement.
- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/read-publishing.md` — full Kotlin and Java code for `isServiceAvailable` (v1.6.0+ and deprecated pre-v1.6.0, including the AI migration prompt), all publish calls, the Sign In card, `updatePublishStatus`, delete calls, and error handling; open with `muse.read` when writing or debugging publish code.
- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/read-broadcasts.md` — full dynamic receiver registration (Kotlin and Java) and the `AndroidManifest.xml` declaration; open with `muse.read` when wiring up broadcast intents.
