# Engage SDK — Watch (video) integration

Engage SDK supersedes Media Home, which is deprecated; existing Media Home
integrations should migrate (see Detail Files). It delivers Continue
Watching content and personalized recommendations across
[Collections](https://android-developers.googleblog.com/2024/07/introducing-collections-powered-by-engage-sdk.html),
[Entertainment Space](https://blog.google/products/android/entertainment-space/),
and the Play Store, adds under 50 KB (compressed) to the average APK, and
takes most apps about a week of developer time. Business overview:
http://play.google.com/console/about/programs/EngageSDK. For Continue
Watching on Google TV, see the
[TV integration guide](https://developer.android.com/guide/playcore/engage/tv).
Questions: engage-developers@google.com.

The Engage [Android skill](https://developer.android.com/tools/agents/android-skills)
helps integrate, debug, and resolve issues; install it from the
[Android CLI](https://developer.android.com/tools/agents/android-cli) with
`android skills add engage-sdk-integration`
(https://github.com/android/skills/tree/main/play/engage-sdk-integration).

## Category support and surfaces

Eligibility depends on the app's content category:

| Status | Categories | Surfaces |
|---|---|---|
| Supported (all surfaces) | Movies & TV streaming; Live TV / Sports; on-demand video clips; sports videos; drama shorts; video podcasts | Collections, Entertainment Space, Play Store Apps tab, Play Store You tab, Play Store store listing |
| Partially supported | Video clips from news apps | Collections, Entertainment Space |
| Not supported | Remote controls; video downloaders, players, and editors; movie & TV reviews; movie tickets; TV guides; video calls & chatrooms | — |

## Clusters

Three cluster types; an **entity** is one item (movie, show, episode, live
video, clip, …) inside a cluster.

- **Recommendation** — personalized suggestions from one partner, grouped
  in that partner's cluster.
- **Continuation** — unfinished videos and relevant newly released
  episodes from multiple partners in one grouping. Personalized
  recommendations plus personalized Continuation content together drive
  the best engagement.
- **Featured** — a selection from multiple partners in a single cluster,
  placed near the top of the UI above all Recommendation clusters.

Publish limits:

| Cluster type | Max clusters | Max entities per cluster |
|---|---|---|
| Recommendation | 7 | 50 |
| Continuation | 1 | 20 |
| Featured | 1 | 20 |

Within those cluster totals, each partner may broadcast at most
10 entities in the Continuation cluster and up to 10 in the Featured
cluster.

## Pre-work

Minimum API level 19. The design is a
[bound service](https://developer.android.com/guide/components/bound-services).
Add the library (and its repository in the project `build.gradle`):

```groovy
dependencies {
    implementation 'com.google.android.engage:engage-core:1.6.0'
}
```

See also [Package visibility in Android 11](https://developer.android.com/about/versions/11/privacy/package-visibility).

## Step 1: Provide entity data

Six Watch entities: `MovieEntity`, `TvShowEntity`, `TvSeasonEntity`,
`TvEpisodeEntity`, `LiveStreamingVideoEntity`, and `VideoClipEntity`
(social-media video, e.g. TikTok or YouTube). Full attribute tables, shared
field definitions, and a builder example are in the entities detail file.

Every entity requires a name and at least one poster image with an aspect
ratio (landscape preferred; portrait plus landscape recommended). Images:
PNG, JPG, static GIF, or WebP, max 5120 KB, important content in the
center 80%.

Required beyond that:

- **Movie / TvEpisode / LiveStreamingVideo / VideoClip:** playback URI
  (mobile); platform-specific playback URIs optional on mobile, required
  for Google TV. Movie, TvEpisode, and VideoClip also require duration in
  milliseconds (positive for episode/clip).
- **TvShow / TvSeason:** info page URI; playback URI optional. No
  platform-specific playback URIs are listed for TvSeason.
- **TvEpisode on Google TV Continue Watching:** show title, season number,
  and display episode number (v1.3.1+) become required.
- **In the Continuation cluster (all entities):** watch next type
  (`CONTINUE` watched >1 minute; `NEW` exactly one unwatched new episode;
  `NEXT` more episodes remain; `WATCHLIST` user-saved), last engagement
  time, and — for `CONTINUE` — last playback position, times in epoch
  milliseconds.

Optional fields include call-to-action text and tags on all entities;
availability (`AVAILABLE`, `FREE_WITH_SUBSCRIPTION`, `PAID_CONTENT`,
`PURCHASED`), offer price, genre, and content ratings on Movie/TvShow/
TvSeason/TvEpisode; and entity-specific dates, counts, broadcaster,
creator, and localized view counts. Playback and info URIs are deep links
and can carry attribution parameters.

## Step 2: Publish clusters

Run publishing in the background (e.g. WorkManager), regularly or on events
such as app open. `AppEngagePublishClient` provides `isServiceAvailable`,
`publishRecommendationClusters`, `publishFeaturedCluster`,
`publishContinuationCluster`, `publishUserAccountManagementRequest`,
`updatePublishStatus`, and delete calls (`deleteRecommendationsClusters`,
`deleteFeaturedCluster`, `deleteContinuationCluster`,
`deleteUserManagementCluster`, `deleteClusters`). Code for each is in the
publishing detail file.

Rules that govern all of them:

- **Check availability first.** On v1.6.0+ (recommended), pass a
  `ServiceAvailabilityRequest` naming each intended cluster type
  (`TYPE_RECOMMENDATION` 1, `TYPE_FEATURED` 2, `TYPE_CONTINUATION` 3,
  `TYPE_ENGAGEMENT` 8, `TYPE_SUBSCRIPTION` 12, `TYPE_UNKNOWN` 0) and read
  the returned type-to-boolean map; the pre-1.6.0 no-argument boolean form
  is deprecated. Keep rechecking periodically — availability changes with
  Android/app upgrades, installs, and uninstalls. Under intermittent
  ingestion, Continuation stays enabled by default while other types
  toggle; contact engage-developers@google.com if that default does not fit.
- **Publish is an upsert.** It replaces existing content in one
  transaction; never delete-then-publish to replace. On error the whole
  request is rejected and prior state is kept.
- **Sign In card** (`publishUserAccountManagementRequest`): action URI
  required, plus an image (16:9, 1264x712) or a title; action text and
  subtitle optional.
- **Always report status** with `updatePublishStatus`, including
  `PUBLISHED` and expected non-publishing (`NOT_PUBLISHED_REQUIRES_SIGN_IN`,
  `_REQUIRES_SUBSCRIPTION`, `_INELIGIBLE_LOCATION`, `_NO_ELIGIBLE_CONTENT`,
  and v1.3.1+ `_FEATURE_DISABLED_BY_CLIENT`, `_CLIENT_ERROR`,
  `_SERVICE_ERROR`; `_OTHER` only after contacting Google). This feeds
  health dashboards and prevents false alerts. If the user is signed out,
  publish the Sign In card, or report `NOT_PUBLISHED_REQUIRES_SIGN_IN`.
- **Delete only when there is nothing to publish** (single-cluster deletes
  need v1.1.0+), and contact engage-developers@google.com before using
  delete APIs.
- **Handle errors:** listen to the publish task; failures are
  `AppEngageException` with codes 1 `SERVICE_NOT_FOUND`,
  2 `SERVICE_NOT_AVAILABLE`, 3 `SERVICE_CALL_EXECUTION_FAILURE` (retryable),
  4 `SERVICE_CALL_PERMISSION_DENIED`, 5 `SERVICE_CALL_INVALID_ARGUMENT`,
  6 `SERVICE_CALL_INTERNAL`, 7 `SERVICE_CALL_RESOURCE_EXHAUSTED`
  (calling too frequently).

## Step 3: Handle broadcast intents

In addition to the publish job, a `BroadcastReceiver` is required. The
service sends publish requests infrequently, for reactivation and forced
sync when content may be stale (e.g. a week old). Register the receiver
**both** dynamically (`Context.registerReceiver()`, reaches a live app) and
statically in `AndroidManifest.xml` (reaches a non-running app;
`android:permission="com.google.android.engage.REQUEST_ENGAGE_DATA"`,
exported and enabled). Actions
`com.google.android.engage.action.PUBLISH_RECOMMENDATION`,
`...PUBLISH_FEATURED`, and `...PUBLISH_CONTINUATION` should each trigger
the matching publish call. Registration code is in the broadcasts detail
file.

## Verification and launch

Verify with the
[Engage developer integration workflow](https://developer.android.com/guide/playcore/engage/workflow);
see the [FAQ](https://developer.android.com/guide/playcore/engage/faq) for
common questions. Then email the integrated, test-ready APK to
engage-developers@google.com. Google verifies it and reports any required
changes; only after Google confirms testing is complete should the updated
APK be published to the Play Store, after which Recommendation, Featured,
and Continuation clusters may become visible to users.

## Detail Files

- `~/workspace/custom-skills/engage-sdk-integration/watch-entities-detail.md`
  — full per-entity attribute tables, shared field and watch-next-type
  definitions, image specs, and the `MovieEntity` builder example; open
  with `muse.read` when building or validating an entity.
- `~/workspace/custom-skills/engage-sdk-integration/watch-publishing-detail.md`
  — `AppEngagePublishClient` code: availability checks (including
  conditional availability and the deprecated form), publish and Sign In
  card calls, publish-status codes, delete calls, and error handling; open
  with `muse.read` when implementing publishing.
- `~/workspace/custom-skills/engage-sdk-integration/watch-broadcasts-detail.md`
  — dynamic and static `BroadcastReceiver` registration code and the three
  publish actions; open with `muse.read` when wiring up broadcasts.
- `~/workspace/custom-skills/engage-sdk-integration/watch-migration-detail.md`
  — Media Home to Engage class-mapping table and the old separate-call vs
  new combined publishing model; open with `muse.read` only when migrating
  an existing Media Home integration.
