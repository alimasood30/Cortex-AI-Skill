# Engage SDK — Other verticals

Integrate the Engage SDK to publish personalized recommendations and
continuation content on on-device surfaces such as
[Collections](https://android-developers.googleblog.com/2024/07/introducing-collections-powered-by-engage-sdk.html),
[Entertainment Space](https://blog.google/products/android/entertainment-space/),
and the Play Store. It adds less than 50 KB (compressed) to the average APK
and takes most apps about a week of developer time; see the
[business site](http://play.google.com/console/about/programs/EngageSDK).
This guide covers content that fits no other category: reservations, events,
lodging, places of interest, people, articles, and similar. The design is a
[bound service](https://developer.android.com/guide/components/bound-services).

Install the Engage SDK [Android skill](https://developer.android.com/tools/agents/android-skills)
(also on [GitHub](https://github.com/android/skills/tree/main/play/engage-sdk-integration))
from the [Android CLI](https://developer.android.com/tools/agents/android-cli)
to integrate, debug, and resolve implementation issues:

    android skills add engage-sdk-integration

## Setup

Minimum API level 19. Add the library, and make sure its repository is in the
project `build.gradle`:

```groovy
dependencies {
    implementation 'com.google.android.engage:engage-core:1.6.0'
}
```

## Clusters and entities

Three cluster types:

- **Recommendation** — personalized suggestions from one developer partner,
  grouped in one UI view. Entities: `ArticleEntity` (text content spanning
  categories, e.g. marketing or a news snippet, with richer metadata than
  `GenericFeaturedEntity`), `EventEntity` (future event; start time is
  critical), `LodgingEntity` (hotel, apartment, vacation home, short- or
  long-term), `StoreEntity` (store, restaurant, cafe; the venue is critical),
  `PointOfInterestEntity` (gas station, venue, theme park, museum,
  attraction, trail; location is critical; never for lodging, a store, or
  dining), `PersonEntity` (a person, e.g. health/fitness, sports, dating).
- **Continuation** — content the user recently engaged with, from multiple
  partners in one UI grouping. Entities: `ArticleEntity` (unfinished
  article/news to resume), `RestaurantReservationEntity`,
  `EventReservationEntity` (sports, eSports, cinema/concert/theater/book
  signing, tours/museum tickets, social/seminar/conference,
  education/training), `LodgingReservationEntity`,
  `TransportationReservationEntity` (flight, ferry, train, bus, ride-hailing,
  cruise), `VehicleRentalReservationEntity` — the reservation entities track
  upcoming or ongoing bookings.
- **Featured** — one cluster near the top of the UI, above all Recommendation
  clusters, showcasing one hero `GenericFeaturedEntity` per partner: the
  single most important, relevant content, not a list item.

Publish limits:

| Cluster | Clusters | Entities per cluster |
|---|---|---|
| Recommendation | At most 7 | 1–50 |
| Continuation | At most 1 | 1–20 |
| Featured | At most 1 | 1–20 `GenericFeaturedEntity` |

Source inconsistencies to design around: the Continuation text caps each
partner at 10 entities while the limits table allows 20 per cluster, and that
table's Continuation type list omits `RestaurantReservationEntity` although
the terminology includes it. Featured likewise allows one entity per partner
within a 20-entity cluster. Stay within the stricter per-partner reading.

## Shared field conventions

Full per-entity attribute tables are in the entities detail file below.
Fields behave the same wherever they appear:

- **Action Uri** is required on all 12 entities: a deep link into the app,
  usable for attribution
  ([FAQ](https://developer.android.com/guide/playcore/engage/faq#deeplinks-attribution)).
- **Poster images**: only 1 is shown; 16:9 recommended; keep 24dp safe space
  top and bottom when a badge overlays the image. The detail file notes where
  an optional poster is highly recommended.
- **Title**: recommended max 50 chars (`StoreEntity` text fields are tighter:
  title/location/callout/fine print under 45 chars, description under 90).
- **Description vs subtitles**: one paragraph (~180 chars) or up to 3
  subtitles (max 50 chars each) is displayed, never both.
- **Badges**: text (max 15 chars) or a small image overlay, e.g. "Live
  update" or read duration; each badge needs text or image.
- **Location**: structured country / city / display address / street / state
  / zip / neighborhood, each ~20 chars max. `StoreEntity` instead takes one
  free-text location.
- **Rating**: max and current values (≥ 0.0) must be given together. Count
  (string the app abbreviates, e.g. "1M") wins over count value (long the
  SDK abbreviates) when both are present.
- **Price**: current price is required if a strikethrough price is given;
  price callout (promo/member discount) under 45 chars.
- **Service provider**: name and/or logo image; one of the two is required.
- **Times** are epoch milliseconds.

Required and conditionally required fields, beyond action Uri:

| Entity | Required | Conditionally required |
|---|---|---|
| `GenericFeaturedEntity` | Poster | — |
| `ArticleEntity` | Title | In Continuation: last engagement time, progress % (0–100) |
| `EventEntity` | Title, start time, mode (`VIRTUAL`/`IN_PERSON`/`HYBRID`), poster | Country/city/display address if in-person or hybrid; current price if strikethrough given |
| `LodgingEntity` | Title, poster, country/city/display address | Current price if strikethrough given |
| `StoreEntity` | Poster (at least one) | — |
| `PointOfInterestEntity` | Title, poster, country/city/display address | Current price if strikethrough given |
| `PersonEntity` | Profile name, square 1:1 avatar, rating max + current | — |
| `RestaurantReservationEntity` | Title, reservation start, country/city/display address | — |
| `EventReservationEntity` | Title, start time, mode | Country/city/display address if in-person or hybrid; current price if strikethrough given |
| `LodgingReservationEntity` | Title, check-in, check-out, country/city/display address | Current price if strikethrough given |
| `TransportationReservationEntity` | Title, type (`FLIGHT`/`TRAIN`/`BUS`/`FERRY`), departure, arrival, transportation number, boarding time | Current price if strikethrough given |
| `VehicleRentalReservationEntity` | Title, pickup time | Current price if strikethrough given |

Note the transportation type enum has no ride-hailing or cruise value
despite the terminology, and boarding time is marked required "(if
applicable)".

## Image specifications

| Aspect ratio | Minimum | Recommended |
|---|---|---|
| Square 1:1 (preferred) | 300x300 | 1200x1200 |
| Landscape 1.91:1 | 600x314 | 1200x628 |
| Portrait 4:5 | 480x600 | 960x1200 |

Host images on public CDNs Google can access. Formats: PNG, JPG, static GIF,
WebP; maximum 5120 KB. Keep important content in the center 80% and use a
transparent background so images work in dark and light themes. The source
gives these ratios alongside the 16:9 poster guidance above without
reconciling the two.

## Content categories

`ArticleEntity` and `GenericFeaturedEntity` may use any category; `EventEntity`,
`EventReservationEntity`, `PointOfInterestEntity`, and `PersonEntity` accept
only the subsets listed in the entities detail file. Values (all `TYPE_`
prefixed): `EDUCATION`, `SPORTS`, `MOVIES_AND_TV_SHOWS`, `BOOKS`,
`AUDIOBOOKS`, `MUSIC`, `DIGITAL_GAMES`, `TRAVEL_AND_LOCAL`, `HOME_AND_AUTO`,
`BUSINESS`, `NEWS`, `FOOD_AND_DRINK`, `SHOPPING`, `HEALTH_AND_FITENESS`
(spelled that way in the source), `MEDICAL`, `PARENTING`, `DATING`.

The field is optional — leave it blank if no category fits — and list
multiple categories most relevant first. Prefer a specific vertical's
entities over generic entities plus a category: check the
[Watch guide](https://developer.android.com/guide/playcore/engage/watch) for
movies/TV, [EbookEntity](https://developer.android.com/guide/playcore/engage/read#ebookentity)
for books, [AudiobookEntity](https://developer.android.com/guide/playcore/engage/read#audiobookentity)
for audiobooks, [ShoppingEntity](https://developer.android.com/guide/playcore/engage/shopping#shoppingentity)
for shopping, and the [Food guide](https://developer.android.com/guide/playcore/engage/food)
for food and drink first.

## Publishing

Run publishing in a background job (for example [WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager)), regularly or on
events such as app open or adding to cart. `AppEngagePublishClient` provides:
`isServiceAvailable`, `publishRecommendationClusters`,
`publishFeaturedCluster`, `publishContinuationCluster`,
`publishUserAccountManagementRequest`, `updatePublishStatus`,
`deleteRecommendationsClusters`, `deleteFeaturedCluster`,
`deleteContinuationCluster`, `deleteUserManagementCluster`, `deleteClusters`.
Exact Kotlin and Java call shapes are in the publishing detail file below.

Rules that govern every call:

- **Publish is an upsert.** One transaction removes the partner's existing
  cluster data and stores the request; on error the whole request is
  rejected and existing state is kept. Never delete then publish to replace
  content.
- **Check availability per cluster type** (v1.6.0+): pass a
  `ServiceAvailabilityRequest` with `addIntendedClusterType(...)` for each
  type you will publish (`TYPE_RECOMMENDATION` 1, `TYPE_FEATURED` 2,
  `TYPE_CONTINUATION` 3, `TYPE_ENGAGEMENT` 8 for user management, others in
  the detail file) and read the returned availability map; a failed task is
  an IPC failure to handle or retry. The pre-1.6.0 no-argument boolean form
  is deprecated. Under intermittent ingestion, Continuation stays enabled by
  default on all supported devices while other types toggle; contact
  engage-developers@google.com if that default does not suit the app. Keep a
  periodic availability check, since availability changes with Android/app
  upgrades, installs, and uninstalls.
- **Sign In card**: `publishUserAccountManagementRequest` publishes a
  `SignInCardEntity` (action Uri required; image 16:9 1264x712 or title, one
  required; optional action text and subtitle) when sign-in is needed to
  publish or personalize.
- **Always report status** with `updatePublishStatus`, including
  `PUBLISHED`: dashboards read it for integration health, it prevents false
  app-health alerts, and Google may use it to nudge users. Codes (all
  `AppEngagePublishStatusCode` values):
  `PUBLISHED`, `NOT_PUBLISHED_REQUIRES_SIGN_IN`,
  `NOT_PUBLISHED_REQUIRES_SUBSCRIPTION`, `NOT_PUBLISHED_INELIGIBLE_LOCATION`,
  `NOT_PUBLISHED_NO_ELIGIBLE_CONTENT`,
  `NOT_PUBLISHED_FEATURE_DISABLED_BY_CLIENT`, `NOT_PUBLISHED_CLIENT_ERROR`,
  `NOT_PUBLISHED_SERVICE_ERROR` (last three from v1.3.1), and
  `NOT_PUBLISHED_OTHER` (contact engage-developers@google.com before using).
  Signed-out with no Sign In card: report `NOT_PUBLISHED_REQUIRES_SIGN_IN`.
- **Delete only when there is nothing to publish**, and contact
  engage-developers@google.com before using delete APIs. Single-cluster
  deletes exist from v1.1.0; `deleteClusters` takes one or more cluster
  types at once.
- **Handle errors**: listen to each publish task; failures arrive as
  `AppEngageException` with an `@AppEngageErrorCode` — 1 `SERVICE_NOT_FOUND`,
  2 `SERVICE_NOT_AVAILABLE` (e.g. disabled), 3
  `SERVICE_CALL_EXECUTION_FAILURE` (threading, retryable), 4
  `SERVICE_CALL_PERMISSION_DENIED`, 5 `SERVICE_CALL_INVALID_ARGUMENT` (e.g.
  too many clusters), 6 `SERVICE_CALL_INTERNAL`, 7
  `SERVICE_CALL_RESOURCE_EXHAUSTED` (calling too frequently).

## Broadcast intents

A `BroadcastReceiver` is required in addition to the publish job, for app
reactivation and forced sync when content may be stale (for example a week
old); broadcasts are infrequent by design. Register it both dynamically
(`Context.registerReceiver()` with
`BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION`, for apps live in memory) and
statically in `AndroidManifest.xml` (`android:exported="true"`,
`android:permission="com.google.android.engage.REQUEST_ENGAGE_DATA"`, for
when the app is not running). Respond to
`com.google.android.engage.action.PUBLISH_RECOMMENDATION` with
`publishRecommendationClusters`, `...PUBLISH_FEATURED` with
`publishFeaturedCluster`, and `...PUBLISH_CONTINUATION` with
`publishContinuationCluster`. Registration code is in the publishing detail
file.

## Verification and launch

Verify with the
[integration workflow](https://developer.android.com/guide/playcore/engage/workflow);
see the [FAQ](https://developer.android.com/guide/playcore/engage/faq) and
contact engage-developers@google.com with questions. To launch: email
engage-developers@google.com an APK ready for Google testing; Google verifies
and reviews, contacting you if changes are needed; once approved, publish the
integrated APK to the Play Store; after Google confirms publication,
Recommendation, Featured, and Continuation clusters may become visible.

## Detail Files

- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/otherverticals-entities.md`
  — full attribute table for all 12 entities (every optional field, limits,
  category subsets) plus the shared conventions in full; open with
  `muse.read` when building or validating a specific entity.
- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/otherverticals-publishing.md`
  — Kotlin and Java code for availability checks (including the deprecated
  pre-1.6.0 form), all publish/delete/status calls, the full `ClusterType`
  table, error handling, and dynamic/static broadcast registration; open
  with `muse.read` when writing the publishing code.
