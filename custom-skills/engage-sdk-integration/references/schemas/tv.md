# Engage SDK — TV vertical schema

Client: `com.google.android.engage.service.AppEngagePublishClient`
(initialise with a `Context`, as for every vertical).

Cluster types: `TYPE_RECOMMENDATION`, `TYPE_FEATURED`, `TYPE_CONTINUATION`,
`TYPE_SUBSCRIPTION`, `TYPE_ENGAGEMENT`.

The schema defines no intents.

## Client methods

| Method | Request |
|---|---|
| `isServiceAvailable` | `ServiceAvailabilityRequest` |
| `publishRecommendationClusters` | `PublishRecommendationClustersRequest` |
| `publishFeaturedCluster` | `PublishFeaturedClusterRequest` |
| `publishContinuationCluster` | `PublishContinuationClusterRequest` |
| `publishSubscription` | `PublishSubscriptionRequest` |
| `publishUserAccountManagementRequest` | `PublishUserAccountManagementRequest` |
| `updatePublishStatus` | `PublishStatusRequest` |
| `deleteRecommendationsClusters` | `DeleteClustersRequest` |
| `deleteFeaturedCluster` | `DeleteClustersRequest` |
| `deleteContinuationCluster` | `DeleteClustersRequest` |
| `deleteSubscription` | `DeleteClustersRequest` |
| `deleteUserManagementCluster` | `DeleteClustersRequest` |

Request and cluster structures live in `../requests.md` and `../clusters.md`;
shared entities in `../common.md`.

## Entities and required fields

Entity classes are in `com.google.android.engage.video.datamodel`, except
`PlatformSpecificUri`, `SubscriptionEntitlement`, and `BundledSubscription`,
which are in `com.google.android.engage.common.datamodel`. Required fields
below are the complete required set per entity; optional fields and every
field's exact type and setter/adder/getter signatures are in the detail file
under Detail Files. A field listed in neither place does not exist on that
entity.

- **MovieEntity** (23 fields) — required: `posterImages`, `name`,
  `playBackUri`, `availability`, `durationMillis`, `contentRatings`,
  `contentRatingsLegacies`.
- **TvShowEntity** (23 fields) — required: `posterImages`, `name`,
  `infoPageUri`, `availability`, `seasonCount`, `contentRatings`,
  `platformSpecificPlaybackUris`, `contentRatingsLegacies`.
- **TvSeasonEntity** (20 fields) — required: `posterImages`, `name`,
  `infoPageUri`, `seasonNumber`, `seasonDisplayNumber`, `availability`,
  `episodeCount`, `contentRatings`, `contentRatingsLegacies`.
- **TvEpisodeEntity** (27 fields) — required: `posterImages`, `name`,
  `playBackUri`, `episodeNumber`, `episodeDisplayNumber`,
  `airDateEpochMillis`, `availability`, `contentRatings`, `durationMillis`,
  `contentRatingsLegacies`.
- **MediaActionFeedEntity** (7 fields) — required: `dataFeedElementId` only.
- **LiveTvProgramEntity** (14 fields) — no required fields, despite every
  field type being `@NonNull`-annotated.
- **LiveStreamingVideoEntity** (21 fields) — required: `posterImages`,
  `name`, `playBackUri`, `broadcaster`.
- **LiveTvChannelEntity** (9 fields) — no required fields, despite every
  field type being `@NonNull`-annotated.
- **VideoClipEntity** (18 fields) — required: `posterImages`, `name`,
  `playBackUri`, `createdTimeEpochMillis`, `durationMillis`, `creator`.
- **RatingSystem** (2 fields) — required: `rating`, `agencyName`.
- **PlatformSpecificUri** (2 fields) — required: `platformType`, `actionUri`.
- **SubscriptionEntitlement** (3 fields) — required: `entitlementId`.
- **BundledSubscription** (4 fields) — no required fields.

## Continuation-cluster fields

MovieEntity, TvShowEntity, TvSeasonEntity, TvEpisodeEntity,
LiveStreamingVideoEntity, and VideoClipEntity each carry three fields that
are optional in general but required in a ContinuationCluster:
`lastEngagementTimeMillis`, `watchNextType`, and
`lastPlayBackPositionTimeMillis`. No other entity has them.

## Reading the field detail

Most fields have one identical signature (type, setter/adder, bulk adder,
getter) on every entity that has them, so the detail file states each
signature once; the eight fields that vary by entity show which entities
use each variant there. Check the detail file's schema quirks before
generating entity code — several look like errors but are as the schema
states them.

## Detail Files

- `~/workspace/custom-skills/engage-sdk-integration/tv-schema-fields-detail.md`
  — every TV field's exact type and accessor signatures (including the eight
  per-entity variants), each entity's optional fields in schema order, and
  the schema quirks not to "fix". Open with `muse.read` when building,
  mapping, or validating any TV entity.
