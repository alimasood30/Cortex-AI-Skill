# Engage SDK — health & fitness

Deliver personalized recommendations and continuation content to on-device
surfaces — [Collections](https://android-developers.googleblog.com/2024/07/introducing-collections-powered-by-engage-sdk.html),
[Entertainment Space](https://blog.google/products/android/entertainment-space/),
and the Play Store. Adds under 50 KB (compressed) to the average APK; about a
week of developer time for most apps. Business overview:
[play.google.com/console/about/programs/EngageSDK](http://play.google.com/console/about/programs/EngageSDK).

Android skill for integrating, debugging, and resolving implementation issues
([GitHub](https://github.com/android/skills/tree/main/play/engage-sdk-integration)),
installed via the [Android CLI](https://developer.android.com/tools/agents/android-cli):

```bash
android skills add engage-sdk-integration
```

## Eligibility

| Status | Content | Surfaces |
|---|---|---|
| Supported (all surfaces) | Fitness classes, fitness routines, relaxation & meditation, routes/trails discovery, meal planning | Collections; Play Store Apps tab, You tab, and store listing page |
| Not supported | BMI calculator, physical activity tracker/step counter, calorie counter, sleep tracker, tools/remotes, medical apps | — |

## Clusters and entities

- **Recommendation** — personalized or generalized (e.g. trending) suggestions
  from one developer partner; articles, people, or events. One cluster holds a single
  entity type only: `ArticleEntity`, `PersonEntity`, or `EventEntity`, never mixed.
- **Continuation** — content the user recently engaged with, from multiple
  partners in one grouping: `ArticleEntity` (unfinished article/blog/news
  snippet) or `EventReservationEntity` (upcoming/ongoing reservation, e.g. a
  training session).
- **Featured** — a single multi-partner cluster near the top of the UI, above
  all Recommendation clusters. `GenericFeaturedEntity` is the partner's single
  most important, most relevant item (hero card).

Entity uses: `ArticleEntity` text content (articles, blog posts, marketing,
news snippets); `PersonEntity` a coach or similar person; `EventEntity` a
future event where start time is critical (blood donation camp, training,
gym/yoga class). UI examples:
[Article](https://developer.android.com/static/images/guide/playcore/engage/article-entity-health-and-fitness.png),
[Person](https://developer.android.com/static/images/guide/playcore/engage/person-entity-health-and-fitness.png),
[Event](https://developer.android.com/static/images/guide/playcore/engage/event-entity-health-and-fitness.png),
[Article continuation](https://developer.android.com/static/images/guide/playcore/engage/article-entity-continuation-health-and-fitness.png),
[Event reservation](https://developer.android.com/static/images/guide/playcore/engage/event-reservation-entity-health-and-fitness.png),
[Featured](https://developer.android.com/static/images/guide/playcore/engage/featured-item-health-and-fitness.png).

Limits (Summary table): Recommendation at most 7 clusters, 1–50 entities each;
Continuation at most 1 cluster, 1–20 entities; Featured at most 1 cluster,
1–20 entities. Note: the Terminology section instead says each partner may
broadcast at most 10 Continuation and 10 Featured entities — the source
disagrees with itself, so stay at or under 10 unless Google confirms otherwise.

## Setup

Minimum API level 19; design is a
[bound service](https://developer.android.com/guide/components/bound-services).
Include the Engage repository in the project `build.gradle`, then:

```groovy
dependencies {
    implementation 'com.google.android.engage:engage-core:1.6.0'
}
```

## Entity requirements (summary)

Full attribute tables, formats, and eligible content-category subsets are in
the entities detail file below. Required fields:

| Entity | Required | Conditionally required |
|---|---|---|
| `GenericFeaturedEntity` | Action URI (deep link), poster image | — |
| `ArticleEntity` | Action URI, title | In Continuation: last engagement time (epoch ms), progress percentage (int 0–100) |
| `PersonEntity` | Action URI, profile name, profile avatar (square 1:1), rating max + current value (each requires the other, ≥ 0.0) | — |
| `EventEntity` | Action URI, title, start time (epoch ms), event mode (`VIRTUAL`/`IN_PERSON`/`HYBRID`), poster image | `IN_PERSON`/`HYBRID`: location country, city, display address |
| `EventReservationEntity` | Action URI, title, start time (epoch ms), event mode | `IN_PERSON`/`HYBRID`: location country, city, display address |

Shared optional patterns across entities:

- Action URIs are deep links into the provider app and can carry attribution
  ([FAQ](https://developer.android.com/guide/playcore/engage/faq#deeplinks-attribution)).
- Title/name recommended max 50 chars. Description (recommended 180 chars)
  **or** a subtitle list (up to 3, max 50 chars each) is shown, never both.
- Poster/header: only 1 image shown if several are supplied, 16:9 recommended,
  highly recommended even when optional; keep 24 dp safe space top and bottom
  when a badge overlays it.
- Badges: free text (max 15 chars, e.g. "Live update", read duration) or a
  small image; a badge needs text or image.
- Location fields (country, city, display/street address, state, zip,
  neighborhood) each recommended max ~20 chars.
- Price: current price is required if a strikethrough price is given; price
  callout (promo/member discount) under 45 chars or it ellipsizes.
- Ratings/popularity: a display string (`Count`, e.g. "3.7 M", "1M") wins over
  the raw `Count Value` (Long) when both are given; supply the value alone to
  let the SDK handle abbreviation. Count + label combined max 20 chars.
- `ArticleEntity` extras: source title (under 25 chars) and image, content
  publish time (epoch ms). `PersonEntity` extras: additional text (max 15
  chars), additional image (e.g. verified badge), header image, popularity
  count/label/visual (visual square 1:1), location. `EventReservationEntity`
  extras: poster, end time, service provider name or image (either text or image required), reservation ID, price, rating.

### Images

Hosted on public CDNs so Google can fetch them. PNG, JPG, static GIF, or WebP;
max 5120 KB. Square 1:1 preferred (min 300×300, recommended 1200×1200);
landscape 1.91:1 (600×314 / 1200×628); portrait 4:5 (480×600 / 960×1200).
Keep important content in the center 80%; transparent background displays
correctly in dark and light themes.

### Content categories

Optional list of enums (17 values, in the entities detail file; note the
source spelling `TYPE_HEALTH_AND_FITENESS`), most relevant first; leave blank
if none fit. `ArticleEntity` and `GenericFeaturedEntity` may use any category;
`EventEntity`, `EventReservationEntity`, and `PersonEntity` only an eligible
subset — check the table before populating. Prefer the dedicated entity over
a generic entity + category for movies/TV
([Watch](https://developer.android.com/guide/playcore/engage/watch)), books
([EbookEntity](https://developer.android.com/guide/playcore/engage/read#ebookentity)),
audiobooks
([AudiobookEntity](https://developer.android.com/guide/playcore/engage/read#audiobookentity)),
shopping
([ShoppingEntity](https://developer.android.com/guide/playcore/engage/shopping#shoppingentity)),
and food ([Food guide](https://developer.android.com/guide/playcore/engage/food)).

## Publishing

Run the publish job in the background (e.g.
[WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager)),
regularly or on events such as app open. `AppEngagePublishClient` APIs:
`isServiceAvailable`, `publishRecommendationClusters`, `publishFeaturedCluster`,
`publishContinuationCluster`, `publishUserAccountManagementRequest`,
`updatePublishStatus`, `deleteRecommendationsClusters`, `deleteFeaturedCluster`,
`deleteContinuationCluster`, `deleteUserManagementCluster`, `deleteClusters`.
Kotlin/Java examples for all of them are in the publishing detail file.

Rules that apply to every publish/delete call:

- Publish APIs are **upserts**: in one transaction the partner's existing
  cluster data is removed and replaced. Never call delete then publish to
  replace content.
- On error the whole request is rejected and existing state is kept. Listen to
  the task result so failures can be recovered and resubmitted; errors arrive
  as `AppEngageException` with an `AppEngageErrorCode` (1 `SERVICE_NOT_FOUND`,
  2 `SERVICE_NOT_AVAILABLE`, 3 `SERVICE_CALL_EXECUTION_FAILURE` — retryable,
  4 `SERVICE_CALL_PERMISSION_DENIED`, 5 `SERVICE_CALL_INVALID_ARGUMENT`,
  6 `SERVICE_CALL_INTERNAL`, 7 `SERVICE_CALL_RESOURCE_EXHAUSTED` — too frequent).
- Delete APIs are only for when there is no content to publish — contact
  engage-developers@google.com before using them. The four single-cluster
  delete APIs are available from 1.1.0; `deleteClusters` takes one or more
  `ClusterType`s.

### Service availability (v1.6.0+)

Check per cluster type with a `ServiceAvailabilityRequest` of intended
`ClusterType`s; the result maps each type to a Boolean. Constants:
`TYPE_UNKNOWN` 0, `TYPE_RECOMMENDATION` 1, `TYPE_FEATURED` 2,
`TYPE_CONTINUATION` 3, `TYPE_ENGAGEMENT` 8 (user management),
`TYPE_SUBSCRIPTION` 12. The pre-1.6.0 no-argument form is deprecated (example
in the detail file). Keep a periodic job re-checking availability — it changes
with Android/app upgrades, installs, and uninstalls.

Conditional availability: some apps enable/disable Engage intermittently to
cut serving costs, which leaves stale content unserved. From v1.6.0,
Continuation clusters stay enabled by default on all supported devices while
other types (e.g. Recommendations) toggle intermittently; email
engage-developers@google.com if that default does not suit the app. Migration
prompt for AI coding tools: "Use the engage-sdk-integration skill to use
Engage SDK 1.6.0 and refactor isServiceAvailable to pass
ServiceAvailabilityRequest for publishing all cluster types."

### Sign-in card and publish status

`publishUserAccountManagementRequest` publishes a Sign In card deep-linking to
the app's sign-in page, so content (or more personalized content) can follow.
Action URI required; image (16:9, 1264×712) or title required, the other
optional; action text (CTA) and subtitle optional.

Call `updatePublishStatus` whenever no cluster is published — and report
`PUBLISHED` when it is — so dashboards show integration health, Google does
not alert on expected non-publishing, and users can be nudged appropriately.
Codes: `PUBLISHED`, `NOT_PUBLISHED_REQUIRES_SIGN_IN`,
`NOT_PUBLISHED_REQUIRES_SUBSCRIPTION`, `NOT_PUBLISHED_INELIGIBLE_LOCATION`,
`NOT_PUBLISHED_NO_ELIGIBLE_CONTENT`, `NOT_PUBLISHED_FEATURE_DISABLED_BY_CLIENT`,
`NOT_PUBLISHED_CLIENT_ERROR`, `NOT_PUBLISHED_SERVICE_ERROR` (last three from
v1.3.1), and `NOT_PUBLISHED_OTHER` (ask engage-developers@google.com first).
If the user is signed out, publish the Sign In card; if that is impossible,
report `NOT_PUBLISHED_REQUIRES_SIGN_IN`.

## Broadcast intents

Also register a `BroadcastReceiver` for publish requests, both ways:
dynamically via `Context.registerReceiver()` (app live in memory) and
statically with `<receiver>` in `AndroidManifest.xml` (app not running).
Intents arrive infrequently, when Engage judges content stale (e.g. a week
old), for reactivation/data sync. Map each to its publish call:
`com.google.android.engage.action.PUBLISH_RECOMMENDATION` →
`publishRecommendationClusters`, `...PUBLISH_FEATURED` →
`publishFeaturedCluster`, `...PUBLISH_CONTINUATION` →
`publishContinuationCluster`. Dynamic registration uses
`BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION`;
the manifest receiver needs `android:permission="com.google.android.engage.REQUEST_ENGAGE_DATA"`,
`exported="true"`, `enabled="true"`. Full code is in the broadcasts detail file.

## Verification and launch

Follow the [integration workflow](https://developer.android.com/guide/playcore/engage/workflow)
to verify, and the [FAQ](https://developer.android.com/guide/playcore/engage/faq)
for common questions. Then email engage-developers@google.com with the
integrated APK ready for Google testing; Google verifies internally and
reports any needed changes. When testing passes, Google confirms the app may
publish the updated APK to the Play Store; after Google confirms publication,
Recommendation, Featured, and Continuation clusters may be published and
visible to users. Questions: engage-developers@google.com.

## Detail Files

- `healthandfitness-entities.md` (same directory) — full attribute tables for
  all five entities, image specifications, and the 17 content-category enums
  with eligible subsets; open with `muse.read` when building or validating an
  entity.
- `healthandfitness-publishing.md` (same directory) — Kotlin/Java examples for
  `isServiceAvailable` (v1.6.0+ and deprecated), every publish/delete API,
  sign-in card, publish-status codes, and error handling; open with
  `muse.read` when writing publish code.
- `healthandfitness-broadcasts.md` (same directory) — dynamic and manifest
  `BroadcastReceiver` code; open with `muse.read` when wiring publish-request
  intents.
