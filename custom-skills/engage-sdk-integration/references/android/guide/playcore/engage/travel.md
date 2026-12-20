# Engage SDK — Travel & Events

Integrate Engage SDK to deliver personalized recommendations and continuation
content on on-device surfaces such as
[Collections](https://android-developers.googleblog.com/2024/07/introducing-collections-powered-by-engage-sdk.html),
[Entertainment Space](https://blog.google/products/android/entertainment-space/),
and the Play Store. It adds less than 50 KB (compressed) to the average APK and
takes most apps about a week of developer time; see the
[business site](http://play.google.com/console/about/programs/EngageSDK).
This guide covers delivering travel and events content to Engage surfaces.

## Category support and surfaces

Eligibility depends on the app's content category:

| Status | Category / use case | Surfaces |
|---|---|---|
| Supported (all surfaces) | All Travel & local except unsupported subcategories below; Events (all subcategories); pet activity, monitoring, sitting, walking | Collections; Play Store Apps tab; Play Store You tab; Play Store store listing page |
| Not supported | Flight trackers | — |

## Android skill

Use the Engage SDK [Android skill](https://developer.android.com/tools/agents/android-skills)
([GitHub](https://github.com/android/skills/tree/main/play/engage-sdk-integration))
to integrate and debug. Install it from the
[Android CLI](https://developer.android.com/tools/agents/android-cli):

    android skills add engage-sdk-integration

For AI coding tools (e.g. Gemini in Android Studio), suggested v1.6.0
migration prompt: "Use the engage-sdk-integration skill to
use Engage SDK 1.6.0 and refactor isServiceAvailable to pass
ServiceAvailabilityRequest for publishing all cluster types."

## Clusters

Four cluster types: **Recommendation**, **Featured**, **Reservation**, and
**Continue Search**.

- **Recommendation** — personalized (or generalized, e.g. trending) travel &
  event suggestions from one developer partner: articles, events, lodging,
  places of interest. One cluster holds one entity type only — `ArticleEntity`,
  `EventEntity`, `LodgingEntity`, `PointOfInterestEntity`, or `StoreEntity`,
  never a mix.
- **Reservation** — content the user recently engaged with, from multiple
  partners in one grouping; each partner may broadcast at most 10 entities.
  Entity types: `RestaurantReservationEntity` (restaurant/cafe bookings),
  `EventReservationEntity` (sports, eSports, cinema/concert/theatre/book
  signing, guided tours/museum tickets, social/seminar/conference,
  education/training), `LodgingReservationEntity` (hotel/vacation rental),
  `TransportationReservationEntity` (flight, ferry, train, bus, ride-hailing,
  cruise), `VehicleRentalReservationEntity`.
- **Featured** — one cluster from multiple partners, near the top with priority
  above all Recommendation clusters; each partner may broadcast up to 10
  `GenericFeaturedEntity` items. A featured item is a single top item — the
  most important, interesting, relevant content — not a recommendation list.
- **Continue Search** — recent travel searches across the user's travel apps,
  pinned second, after Reservation and before Featured and Recommendation;
  each partner may broadcast up to 3 `PointOfInterestEntity` items the user
  previously searched for.

Entity meanings: `ArticleEntity` = text (articles, blogs, marketing, news);
`EventEntity` = future event, start time critical; `LodgingEntity` =
hotel/apartment/vacation home, short- or long-term; `StoreEntity` =
store/restaurant/cafe, venue critical; `PointOfInterestEntity` = gas station,
venue, theme park, museum, attraction, trail, location critical — never for
lodging, a store, or dining.

## Pre-work and limits

Minimum API level 19. The design is a
[bound service](https://developer.android.com/guide/components/bound-services).
Add the library (and its repository in the project `build.gradle`):

```groovy
dependencies {
    implementation 'com.google.android.engage:engage-core:1.6.0'
}
```

| Cluster | Max clusters | Entities per cluster |
|---|---|---|
| Recommendation | 7 | 1–50 |
| Reservation | 1 | 1–20 |
| Featured | 1 | 1–20 |
| Continue Search | 1 | 1–3 |

The 20-entity Reservation/Featured figures are cluster totals; the
10-per-partner caps above still apply to each partner's contribution.

## Step 1: Provide entity data

The 11 supported entities are the five Recommendation types, `GenericFeaturedEntity`,
and the five Reservation types named above. Required and conditional fields:

- `GenericFeaturedEntity` — required: Action Uri, poster images. Title optional.
- `ArticleEntity` — required: Action Uri, title. Optional: poster (highly
  recommended), source title (under 25 chars) and source image, content publish
  time and last engagement time (epoch ms), progress percentage (int 0–100).
- `EventEntity` — required: Action Uri, title, localized start timestamp +
  timezone, event mode (`VIRTUAL`, `IN_PERSON`, `HYBRID`), poster images.
  Location country, city, and display address are required for `IN_PERSON` or
  `HYBRID`. Optional: end time (epoch ms), price (below).
- `LodgingEntity` — required: Action Uri, title, poster images, location
  country, city, and display address. Optional: availability time window
  (localized start/end timestamp + timezone), rating, price.
- `StoreEntity` — required: poster images (at least one), Action Uri. Optional:
  title, single free-text location, callout, callout fine print, and category
  (for dining, cuisine such as "french", "ramen", "fine dining"), each under
  45 chars; description under 90 chars; rating. It has no badge, subtitle, or
  content-category fields.
- `PointOfInterestEntity` — required: Action Uri, title. In a Recommendation
  cluster, poster images and location country, city, and display address
  (max ~35 chars) are also required; in Continue Search, last engagement time
  (Joda-Time `Instant`) is required. Optional: availability window, badges,
  rating, price.
- `RestaurantReservationEntity` — required: Action Uri, title, localized
  reservation start timestamp + timezone, location country, city, display
  address. Optional: poster, table size (integer > 0).
- `EventReservationEntity` — required: Action Uri, title, localized start
  timestamp + timezone, event mode. Location country/city/display address
  required for `IN_PERSON`/`HYBRID`. Optional: poster (highly recommended),
  localized end timestamp + timezone, service provider, reservation ID, price,
  rating.
- `LodgingReservationEntity` — required: Action Uri, title (e.g. "Your Stay
  from Dec 12th"), localized check-in and check-out timestamp + timezone,
  location country, city, display address (max ~35 chars). Optional: poster,
  reservation ID, rating, price.
- `TransportationReservationEntity` — required: Action Uri, title (e.g. "SFO to
  SAN"), transportation type (`FLIGHT`, `TRAIN`, `BUS`, `FERRY` — the enum has
  no ride-hailing/cruise value despite the cluster description), localized
  departure, arrival, and boarding timestamp + timezone (boarding is marked
  required, "if applicable"), and transportation number (flight/bus/train/
  ferry/cruise number). Optional: departure and arrival location sets, service
  provider (e.g. airline name), poster, reservation ID, price.
- `VehicleRentalReservationEntity` — required: Action Uri, title (e.g. "Avis
  Union Square SF"), localized pickup timestamp + timezone. Optional: localized
  return timestamp + timezone, pickup and return address sets, service provider
  (e.g. "Avis Car Rental"), poster, confirmation ID, price.

### Shared field rules

- **Action Uri** (required everywhere): deep link to the entity in the provider
  app; deep links can be used for attribution
  ([FAQ](https://developer.android.com/guide/playcore/engage/faq#deeplinks-attribution)).
- **Title**: recommended max 50 chars (Store: under 45; longer text may ellipsize).
- **Poster images**: only 1 is shown when several are provided; recommended
  aspect ratio 16:9. With a badge, keep 24 dp safe space at the top and bottom.
- **Description vs subtitle list** (all entities except Store, which has its
  own shorter description): description is one paragraph, recommended 180
  chars; subtitle list is up to 3 single lines, max 50 chars each. Only one of
  the two is displayed, not both.
- **Badges** (`GenericFeaturedEntity`, `ArticleEntity`, `EventEntity`,
  `LodgingEntity`, `PointOfInterestEntity`, `EventReservationEntity` only):
  each badge is free text (max 15 chars) or a
  small image overlaid on the image, e.g. "Live update" or article read
  duration; either text or image is required for a badge.
- **Location**: structured location (country, city, display address, street
  address, state, zip, neighborhood; each max ~20 chars unless noted) on
  `EventEntity`, `LodgingEntity`, `PointOfInterestEntity`, and the restaurant,
  event, and lodging reservations; departure/arrival sets on transportation,
  pickup/return sets on vehicle rental; none on `GenericFeaturedEntity` or
  `ArticleEntity`; single free text on `StoreEntity`. Lodging display address:
  city, possibly state/country; street/neighborhood only if the user is near or
  familiar, or the city is in the cluster title; abbreviate ("St", "Ave"). POI:
  succinct abbreviated address including city; it may be truncated.
- **Localized times**: timestamp is a Joda-Time `Instant`, timezone a Joda-Time
  `DateTimeZone` (see Timezone specifications), except the epoch-ms fields noted.
- **Price** (`EventEntity`, `LodgingEntity`, `PointOfInterestEntity`, and the
  event, lodging, transportation, and vehicle-rental reservations): current
  price is required if a strikethrough
  (original) price is provided; both free text. Price callout (promo/member
  discount) recommended under 45 chars.
- **Rating** (`LodgingEntity`, `StoreEntity`, `PointOfInterestEntity`,
  `EventReservationEntity`, `LodgingReservationEntity`): max value and current
  value (numbers ≥ 0.0) must
  be provided together. Count is a display string you abbreviate yourself
  (e.g. "1M"); count value is a `Long` the surface abbreviates. If both are
  present, count is displayed.
- **Service provider** (event/transportation/vehicle reservations): name or
  image; either text or image is required for the provider.
- **DisplayTimeWindow** (optional on every entity): start/end epoch-ms
  timestamps bounding when content is shown; unset means eligible to be shown.

### Image specifications

| Aspect ratio | Minimum | Recommended |
|---|---|---|
| Square 1x1 (preferred) | 300x300 | 1200x1200 |
| Landscape 1.91x1 | 600x314 | 1200x628 |
| Portrait 4x5 | 480x600 | 960x1200 |

Images must be hosted on public CDNs Google can access. Formats: PNG, JPG,
static GIF, WebP. Maximum file size 5120 KB. Keep important content in the
center 80% (safe area); use a transparent background for light/dark themes.

### Timezone specifications

Prefer an ID (e.g. `"America/Los_Angeles"`) over an offset (e.g. `"-07:00"`):
`DateTimeZone.forID("America/Los_Angeles")`.

### Content categories

Optional list of enums, most relevant first; leave blank if none apply:
`TYPE_EDUCATION`, `TYPE_SPORTS`, `TYPE_MOVIES_AND_TV_SHOWS`, `TYPE_BOOKS`,
`TYPE_AUDIOBOOKS`, `TYPE_MUSIC`, `TYPE_DIGITAL_GAMES`, `TYPE_TRAVEL_AND_LOCAL`,
`TYPE_HOME_AND_AUTO`, `TYPE_BUSINESS`, `TYPE_NEWS`, `TYPE_FOOD_AND_DRINK`,
`TYPE_SHOPPING`, `TYPE_HEALTH_AND_FITENESS` (spelling as in the SDK docs),
`TYPE_MEDICAL`, `TYPE_PARENTING`, `TYPE_DATING`.

`ArticleEntity` and `GenericFeaturedEntity` may use any category. `EventEntity`
and `EventReservationEntity` may use movies/TV, digital games, music, travel &
local, health & fitness, education, sports, dating. `PointOfInterestEntity`
may use travel & local, movies/TV, medical, education, sports. Other entities
here have no content-category field. Prefer the specific entity over a generic
entity plus category: Watch entities for movies/TV, `EbookEntity` /
`AudiobookEntity` for books/audiobooks, `ShoppingEntity` for shopping, Food
entities for food & drink.

## Step 2: Provide cluster data

Run the publish job in the background (e.g.
[WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager)),
scheduled regularly or on events such as app open or adding to cart.
`AppEngageTravelClient` publishes clusters; full Kotlin/Java for every API
below is in the publishing detail files.

Publish APIs are **upserts**: they replace existing content in one transaction
(old data removed, new data stored). Never call delete then publish to replace
content. On error the whole request is rejected and existing state is kept.
The same transactional rule applies to delete APIs.

### `isServiceAvailable` (v1.6.0+, recommended)

Pass a `ServiceAvailabilityRequest` listing every cluster type you intend to
publish (`ServiceAvailabilityRequest.Builder().addIntendedClusterType(...)`);
the result is a map from cluster type to availability. `ClusterType` values:
`TYPE_UNKNOWN` 0, `TYPE_RECOMMENDATION` 1, `TYPE_FEATURED` 2,
`TYPE_CONTINUATION` 3, `TYPE_ENGAGEMENT` 8 (user management),
`TYPE_SUBSCRIPTION` 12, `TYPE_CONTINUE_SEARCH` 13, `TYPE_RESERVATION` 14.
Handle IPC failure separately from a false availability result.

Conditional availability: some apps toggle Engage to reduce serving costs,
leaving stale content unserved. From v1.6.0, continuation clusters (Reservation,
Continue Search) stay enabled by default on all supported devices; other types
(e.g. Recommendation) toggle intermittently. If that default does not suit the
app, contact engage-developers@google.com. Keep a periodic availability check:
it changes with Android/app upgrades, installs, and uninstalls; publish once
available. The pre-v1.6.0 no-argument form is deprecated (code in detail file).

### Publish APIs

- `publishRecommendationClusters(PublishRecommendationClustersRequest)` —
  builder `addRecommendationCluster(RecommendationCluster.Builder().addEntity(e).setTitle("Top Picks For You"))`.
- `publishFeaturedCluster(PublishFeaturedClusterRequest)` —
  `setFeaturedCluster(FeaturedCluster.Builder().addEntity(e))`.
- `publishReservationCluster(PublishReservationClusterRequest)` —
  `setReservationCluster(ReservationCluster.Builder()...)` with
  `addLodgingReservationEntity`, `addVehicleRentalReservationEntity`,
  `addTransportationReservationEntity`, `addEventReservationEntity`,
  `addRestaurantReservationEntity`.
- `publishContinueSearchCluster(PublishContinueSearchClusterRequest)` —
  `setContinueSearchCluster(ContinueSearchCluster.Builder().addPointOfInterestEntity(e))`.
- `publishUserAccountManagementRequest(PublishUserAccountManagementRequest)` —
  publishes a Sign In card directing users to the app's sign-in page so the app
  can publish (more personalized) content: `setSignInCardEntity(SignInCardEntity.Builder().addPosterImage(Image.Builder()...).setActionText("Sign In").setActionUri(...))` (image builder sets URI, height, width in pixels).
  Card fields: Action Uri required; image (16:9, 1264x712) and title are each
  optional but at least one is required; action text and subtitle optional.

### `updatePublishStatus`

Call `updatePublishStatus(PublishStatusRequest.Builder().setStatusCode(...))`
whenever no cluster is published for an internal business reason — and report
`PUBLISHED` when content is published. The explicit status populates health
dashboards, prevents false alerts when non-publishing is expected, shows when
data is/isn't published, and may let Google nudge users to act. Codes
(`AppEngagePublishStatusCode`): `PUBLISHED`;
`NOT_PUBLISHED_REQUIRES_SIGN_IN`; `NOT_PUBLISHED_REQUIRES_SUBSCRIPTION`;
`NOT_PUBLISHED_INELIGIBLE_LOCATION`; `NOT_PUBLISHED_NO_ELIGIBLE_CONTENT`;
`NOT_PUBLISHED_FEATURE_DISABLED_BY_CLIENT`, `NOT_PUBLISHED_CLIENT_ERROR`,
`NOT_PUBLISHED_SERVICE_ERROR` (all since v1.3.1); `NOT_PUBLISHED_OTHER` (contact
engage-developers@google.com before using). If content is withheld because the
user is signed out, publish the Sign In card; if that is impossible, report
`NOT_PUBLISHED_REQUIRES_SIGN_IN`.

### Delete APIs

`deleteRecommendationsClusters()`, `deleteFeaturedCluster()`,
`deleteReservationCluster()`, `deleteUserManagementCluster()` (all since
v1.1.0), `deleteContinueSearchCluster()` (since v1.5.6), and
`deleteClusters(DeleteClustersRequest.Builder().addClusterType(...))` for one
or many cluster types at once. Call delete only when there is no content to
publish, never as a pre-step to publishing, and contact
engage-developers@google.com before using delete APIs.

### Error handling

Listen to the publish task result to recover and resubmit failures.
Errors arrive as `AppEngageException` with an `AppEngageErrorCode`:

| Code | Name | Meaning |
|---|---|---|
| 1 | `SERVICE_NOT_FOUND` | Service not available on the device |
| 2 | `SERVICE_NOT_AVAILABLE` | Present but unavailable now, e.g. explicitly disabled |
| 3 | `SERVICE_CALL_EXECUTION_FAILURE` | Threading failure; can be retried |
| 4 | `SERVICE_CALL_PERMISSION_DENIED` | Caller not allowed to make the call |
| 5 | `SERVICE_CALL_INVALID_ARGUMENT` | Invalid data, e.g. too many clusters |
| 6 | `SERVICE_CALL_INTERNAL` | Service-side error |
| 7 | `SERVICE_CALL_RESOURCE_EXHAUSTED` | Called too frequently |

## Step 3: Handle broadcast intents

A `BroadcastReceiver` for publish requests is required besides the publish job.
Broadcasts reactivate the app and force data sync, are infrequent, and fire only
when content may be stale (e.g. a week old). Register it both ways (code in the
delete/broadcast detail file):

- **Dynamically** with `Context.registerReceiver()` on the application context,
  permission `BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION`,
  scheduler `null`, so live-in-memory apps hear it. Intent constants:
  `com.google.android.engage.service.Intents.ACTION_PUBLISH_RECOMMENDATION` and
  `.ACTION_PUBLISH_FEATURED`;
  `com.google.android.engage.travel.service.Intents.ACTION_PUBLISH_CONTINUE_SEARCH`
  and `.ACTION_PUBLISH_RESERVATION`.
- **Statically** in `AndroidManifest.xml` with a `<receiver>` for
  `.AppEngageBroadcastReceiver`, `android:permission="com.google.android.engage.REQUEST_ENGAGE_DATA"`,
  `android:exported="true"`, `android:enabled="true"`, and one intent-filter per
  action, so the app can receive and publish while not running.

Actions and the recommended response: `com.google.android.engage.action.PUBLISH_RECOMMENDATION`
→ `publishRecommendationClusters`; `...action.PUBLISH_FEATURED` →
`publishFeaturedCluster`; `...action.travel.PUBLISH_CONTINUE_SEARCH` →
`publishContinueSearchCluster`; `...action.travel.PUBLISH_RESERVATION` →
`publishReservationCluster`.

## Verification, FAQ, contact, next steps

Verify with the [integration workflow](https://developer.android.com/guide/playcore/engage/workflow);
see the [FAQ](https://developer.android.com/guide/playcore/engage/faq).
Questions: engage-developers@google.com. To launch, email that address the
integrated APK for Google testing; Google verifies it and reports needed
changes; once testing passes, Google confirms you may publish to the Play
Store; after Google confirms publication, all four clusters may be published
and visible to users.

## Detail Files

All in `~/workspace/custom-skills/engage-sdk-integration/`; open with `muse.read`.

- `travel-recommendation-entities-detail.md` — attribute tables for `GenericFeaturedEntity`, `ArticleEntity`, `EventEntity`, `LodgingEntity`, `StoreEntity`, `PointOfInterestEntity`, plus UI figure links; open for exact field requirements/formats.
- `travel-reservation-entities-detail.md` — attribute tables for the five Reservation entities; open for exact field requirements/formats.
- `travel-publishing-detail.md` — Kotlin/Java for `isServiceAvailable` (incl. deprecated pre-v1.6.0 form), publish APIs, sign-in card, `updatePublishStatus`; open when writing that code.
- `travel-delete-broadcast-detail.md` — Kotlin/Java for delete APIs, error handling, dynamic/static broadcast registration; open when writing that code.
