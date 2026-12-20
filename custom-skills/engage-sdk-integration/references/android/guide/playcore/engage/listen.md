# Engage SDK — Listen (audio)

Deliver personalized recommendations and continuation content for audio
(music, podcasts, audiobooks, live radio) to on-device surfaces:
[Collections](https://android-developers.googleblog.com/2024/07/introducing-collections-powered-by-engage-sdk.html),
[Entertainment Space](https://blog.google/products/android/entertainment-space/),
and the Play Store. Adds less than 50 KB (compressed) to the average APK;
most apps take about a week of developer time. Business site:
<http://play.google.com/console/about/programs/EngageSDK>.

This file is the condensed guide. Full entity tables, Kotlin/Java publishing
examples, and broadcast-receiver code are in the detail files at the end.

## Category support and surfaces

Surface eligibility depends on the app's content category:

| Status | Content category or use case | Supported surfaces |
|---|---|---|
| **Supported** (all surfaces) | Music streaming, audiobooks, podcasts, live radio | Collections, Entertainment Space, Play Store Apps tab, Play Store You tab, Play Store store listing page |
| **Partially supported** (some surfaces) | Live audio streams | Collections, Entertainment Space |
| **Not supported** | MP3 player / library, music maker, audio recorder / converter / tool, music recognition, music education (supported in education) | — |

## Android skill

Use the Engage SDK [Android skill](https://developer.android.com/tools/agents/android-skills)
([GitHub](https://github.com/android/skills/tree/main/play/engage-sdk-integration))
to integrate, debug, and resolve implementation issues. Install from the
[Android CLI](https://developer.android.com/tools/agents/android-cli):

    android skills add engage-sdk-integration

## Terminology

Three cluster types: **Recommendation**, **Continuation**, **Featured**.

- **Recommendation cluster:** a UI group of personalized suggestions from one
  developer partner. Each item is an **entity** (playlist, audiobook,
  podcast, etc. — see Step 1).
- **Continuation cluster:** recently engaged audio from multiple partners in
  one grouping. Each partner may broadcast a maximum of 10 entities (the cluster holds at most 20 across partners; see Summary).
- **Featured cluster:** a single multi-partner grouping near the top of the
  UI, with priority placement above all Recommendation clusters. Each partner
  may broadcast up to 10 entities (cluster maximum 20; see Summary).

## Pre-work

Minimum API level: 19. Add the library (and its repository in the project
`build.gradle`):

```groovy
dependencies {
    implementation 'com.google.android.engage:engage-core:1.6.0'
}
```

## Summary

The design is a [bound service](https://developer.android.com/guide/components/bound-services).
Publish limits:

| Cluster type | Cluster limits | Maximum entities in a cluster |
|---|---|---|
| Recommendation Cluster(s) | At most 7 | At most 50 |
| Continuation Cluster | At most 1 | At most 20 |
| Featured Cluster | At most 1 | At most 20 |

## Step 1: Provide entity data

Nine entity types for Listen. Required attributes (full tables, including all
optional attributes, in `listen-entities.md`):

| Entity | Required |
|---|---|
| `MusicAlbumEntity` | Name, poster images, info page URI, artists |
| `MusicArtistEntity` | Name, poster images, info page URI |
| `MusicTrackEntity` | Name, poster images, playback URI, artists |
| `MusicVideoEntity` | Name, poster images, playback URI |
| `PlaylistEntity` | Name, poster images, playback URI |
| `PodcastSeriesEntity` | Name, poster images, info page URI |
| `PodcastEpisodeEntity` | Name, poster images, playback URI, podcast series title, duration, publish date |
| `LiveRadioStationEntity` | Name, poster images, playback URI |
| `AudiobookEntity` | Name, poster images, author (≥1), action link URI; last engagement time and progress % are conditionally required in the Continuation cluster |

Common optional-attribute rules:

- At least one poster image on every entity. Info/playback/action URIs are
  deep links into the provider app; deep links can be used for attribution
  ([FAQ](https://developer.android.com/guide/playcore/engage/faq#deeplinks-attribution)).
- Description, where supported, must be within 200 characters. Durations and
  dates are in (epoch) milliseconds. Progress percentage is an integer 0–100
  (audiobooks in Continuation: greater than 0, less than 100; newly acquired
  audiobooks may join the continue cluster).
- Set `explicit` true for explicit / parental-advisory items; they show an
  "E" tag. Last engagement time and progress are recommended for Continuation
  items and may be used for ranking.
- Type-specific optionals include genres, hosts, downloaded-on-device,
  songs/episode counts, album format (ALBUM incl. LP/double LP, EP, SINGLE,
  Mixtape), music labels, radio frequency/show title, audiobook narrator,
  price (free text), series name/index, and a display time window
  (start/end epoch timestamps). Podcast episodes and audiobooks also take a
  continue/next/new type (`TYPE_CONTINUE`, `TYPE_NEXT`, `TYPE_NEW`).

### Image specifications

| Aspect ratio | Requirement | Minimum pixels | Recommended pixels |
|---|---|---|---|
| Square (1x1) | **Required** | 300x300 | 1200x1200 |
| Landscape (1.91x1) | Optional | 600x314 | 1200x628 |
| Portrait (4x5) | Optional | 480x600 | 960x1200 |

Formats: PNG, JPG, static GIF, WebP. Maximum file size 5120 KB. Keep
important content in the center 80% of the image.

## Step 2: Provide cluster data

Run the publish job in the background (e.g.
[WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager)),
scheduled regularly or on events (app open, item added to cart).
`AppEngagePublishClient` APIs: `isServiceAvailable`,
`publishRecommendationClusters`, `publishFeaturedCluster`,
`publishContinuationCluster`, `publishUserAccountManagementRequest`,
`updatePublishStatus`, `deleteRecommendationsClusters`,
`deleteFeaturedCluster`, `deleteContinuationCluster`,
`deleteUserManagementCluster`, `deleteClusters`. Kotlin/Java examples for
each are in `listen-publishing.md`.

Rules that apply to all publish/delete APIs:

- Publish APIs are **upserts**: they replace existing content in one
  transaction. Do not call delete then publish to replace content. On error
  the whole request is rejected and existing state is maintained.
- Delete APIs are only for when there is no content to publish; contact
  engage-developers@google.com before using them. The per-cluster delete
  APIs are available from v1.1.0.
- Listen to the task result of publish calls so failures can be recovered
  and resubmitted (see Error handling).

### `isServiceAvailable` (v1.6.0+, recommended)

Check availability per cluster type you intend to publish by passing a
`ServiceAvailabilityRequest` built with `addIntendedClusterType(...)`; the
result is a map from cluster type to boolean. `ClusterType` values:
`TYPE_UNKNOWN` 0, `TYPE_RECOMMENDATION` 1, `TYPE_FEATURED` 2,
`TYPE_CONTINUATION` 3, `TYPE_ENGAGEMENT` (user management) 8,
`TYPE_SUBSCRIPTION` 12. The no-argument form used before v1.6.0 is
deprecated. To migrate with an AI coding tool, prompt: "Use the
engage-sdk-integration skill to use Engage SDK 1.6.0 and refactor
isServiceAvailable to pass ServiceAvailabilityRequest for publishing all
cluster types."

Conditional availability: some apps enable/disable the service intermittently
to reduce serving costs, which leaves stale content unpresented. From
v1.6.0, Continuation clusters stay enabled by default on all supported
devices while other cluster types are enabled/disabled intermittently; email
engage-developers@google.com if that default does not suit the app.

Keep a periodic job checking availability: it can change with Android/app
upgrades, installs, and uninstalls, and data should publish once the service
becomes available.

### Publish APIs

- `publishRecommendationClusters` — list of `RecommendationCluster` (entities
  plus a title, e.g. "Trending music").
- `publishFeaturedCluster` — a single `FeaturedCluster`.
- `publishContinuationCluster` — a single `ContinuationCluster`.
- `publishUserAccountManagementRequest` — a Sign In card directing users to
  the app's sign-in page so content (or more personalized content) can be
  published. `SignInCardEntity` fields: action URI **required**; image
  (16x9, 1264x712) and title each optional but at least one must be provided;
  action text (CTA, e.g. "Sign in") and subtitle optional.

### `updatePublishStatus`

Strongly recommended whenever no cluster is published for an internal
business reason — and report `PUBLISHED` when content is published too. The
explicit status populates integration-health dashboards, prevents false
alerts when non-publishing is expected, shows when data is/isn't published,
and lets Google nudge users to act. `AppEngagePublishStatusCode` values:
`PUBLISHED`, `NOT_PUBLISHED_REQUIRES_SIGN_IN`,
`NOT_PUBLISHED_REQUIRES_SUBSCRIPTION`, `NOT_PUBLISHED_INELIGIBLE_LOCATION`,
`NOT_PUBLISHED_NO_ELIGIBLE_CONTENT`,
`NOT_PUBLISHED_FEATURE_DISABLED_BY_CLIENT` (v1.3.1),
`NOT_PUBLISHED_CLIENT_ERROR` (v1.3.1), `NOT_PUBLISHED_SERVICE_ERROR`
(v1.3.1), `NOT_PUBLISHED_OTHER` (contact engage-developers@google.com before
using). If content is unpublished because the user is not logged in, publish
the Sign In card; if that is not possible, report
`NOT_PUBLISHED_REQUIRES_SIGN_IN`.

### Delete APIs

`deleteRecommendationsClusters`, `deleteFeaturedCluster`,
`deleteContinuationCluster`, and `deleteUserManagementCluster` each remove
that cluster's data. `deleteClusters` takes a `DeleteClustersRequest` with
one or many `ClusterType` values and removes all matching clusters.

### Error handling

Failures return an `AppEngageException` carrying an `AppEngageErrorCode`:

| Code | Name | Meaning |
|---|---|---|
| 1 | `SERVICE_NOT_FOUND` | Service not available on the device |
| 2 | `SERVICE_NOT_AVAILABLE` | Service on device but not available at call time (e.g. explicitly disabled) |
| 3 | `SERVICE_CALL_EXECUTION_FAILURE` | Threading failure; can be retried |
| 4 | `SERVICE_CALL_PERMISSION_DENIED` | Caller not allowed to make the call |
| 5 | `SERVICE_CALL_INVALID_ARGUMENT` | Invalid data (e.g. too many clusters) |
| 6 | `SERVICE_CALL_INTERNAL` | Service-side error |
| 7 | `SERVICE_CALL_RESOURCE_EXHAUSTED` | Calls made too frequently |

## Step 3: Handle broadcast intents

Required alongside the publish job: a
[`BroadcastReceiver`](https://developer.android.com/reference/android/content/BroadcastReceiver)
that receives content-publish requests, mainly for app reactivation and
forced data sync when content may be stale (e.g. a week old); broadcasts are
not sent frequently. Register it **both** ways (code in
`listen-broadcasts.md`):

- Dynamically via `Context.registerReceiver()` on the application context,
  with permission
  `com.google.android.engage.service.BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION`,
  for apps still live in memory.
- Statically with a `<receiver>` in `AndroidManifest.xml`
  (`android:permission="com.google.android.engage.REQUEST_ENGAGE_DATA"`,
  `exported=true`, `enabled=true`), so a non-running app can receive and
  publish.

Intent actions, each should trigger the matching publish call:

- `com.google.android.engage.action.PUBLISH_RECOMMENDATION` →
  `publishRecommendationClusters`
- `com.google.android.engage.action.PUBLISH_FEATURED` →
  `publishFeaturedCluster`
- `com.google.android.engage.action.PUBLISH_CONTINUATION` →
  `publishContinuationCluster`

## Integration workflow, FAQs, contact

- Verify the finished integration with the
  [Engage developer integration workflow](https://developer.android.com/guide/playcore/engage/workflow).
- FAQs: [Engage SDK Frequently Asked Questions](https://developer.android.com/guide/playcore/engage/faq).
- Questions: [engage-developers@google.com](mailto:engage-developers@google.com).

## Next steps

1. Email engage-developers@google.com with the integrated APK ready for
   Google testing.
2. Google verifies/reviews internally and contacts you if changes are needed.
3. When testing passes, Google notifies you to publish the updated APK to
   the Play Store.
4. After Google confirms the APK is published, the Recommendation, Featured,
   and Continuation clusters become visible to users.

## Detail Files

- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/listen-entities.md`
  — full required/optional attribute tables for all nine Listen entities,
  image specifications, and `MusicAlbumEntity`/`AudiobookEntity` builder
  examples. Open with `muse.read` when building or validating a specific
  entity.
- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/listen-publishing.md`
  — Step 2 in full: Kotlin/Java for `isServiceAvailable` (v1.6.0+ and the
  deprecated pre-1.6.0 form), all publish, sign-in card, publish-status, and
  delete APIs, plus the error-handling example. Open with `muse.read` when
  writing or debugging publishing code.
- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/listen-broadcasts.md`
  — Step 3 in full: dynamic receiver registration in Kotlin and Java, and
  the static `AndroidManifest.xml` receiver declaration. Open with
  `muse.read` when wiring up publish-request broadcasts.
