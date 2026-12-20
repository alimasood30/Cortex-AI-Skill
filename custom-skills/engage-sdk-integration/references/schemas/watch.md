# Engage SDK — Watch vertical schema

Client: `com.google.android.engage.service.AppEngagePublishClient`.

Cluster types: `TYPE_RECOMMENDATION`, `TYPE_FEATURED`, `TYPE_CONTINUATION`.
The schema defines no intents. Its client methods still include subscription
and user-account publishing/deletion (below), although no subscription
cluster type is listed for this vertical.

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

All nine entity classes are in `com.google.android.engage.video.datamodel`
(e.g. `com.google.android.engage.video.datamodel.MovieEntity`). Required
fields below are the complete required set per entity, in schema order;
optional fields and every field's exact type and setter/adder/getter
signatures are in the detail file under Detail Files. A field listed in
neither place does not exist on that entity.

- **MovieEntity** (23 fields) — required: `posterImages`, `name`,
  `playBackUri`, `availability`, `durationMillis`, `contentRatings`,
  `contentRatingsLegacies`.
- **TvShowEntity** (23 fields) — required: `posterImages`, `name`,
  `infoPageUri`, `availability`, `seasonCount`, `contentRatings`,
  `contentRatingsLegacies`, `platformSpecificPlaybackUris`.
- **TvSeasonEntity** (20 fields) — required: `posterImages`, `name`,
  `infoPageUri`, `seasonNumber`, `seasonDisplayNumber`, `availability`,
  `episodeCount`, `contentRatings`, `contentRatingsLegacies`.
- **TvEpisodeEntity** (27 fields) — required: `posterImages`, `name`,
  `playBackUri`, `episodeNumber`, `episodeDisplayNumber`,
  `airDateEpochMillis`, `availability`, `contentRatings`,
  `contentRatingsLegacies`, `durationMillis`.
- **MediaActionFeedEntity** (7 fields) — required: `dataFeedElementId`.
- **LiveTvProgramEntity** (14 fields) — no required fields, despite every
  field type being `@NonNull`-annotated.
- **LiveStreamingVideoEntity** (21 fields) — required: `posterImages`, `name`,
  `playBackUri`, `broadcaster`.
- **LiveTvChannelEntity** (9 fields) — no required fields, despite every field
  type being `@NonNull`-annotated.
- **VideoClipEntity** (18 fields) — required: `posterImages`, `name`,
  `playBackUri`, `createdTimeEpochMillis`, `durationMillis`, `creator`.

## Continuation-cluster fields

MovieEntity, TvShowEntity, TvSeasonEntity, TvEpisodeEntity,
LiveStreamingVideoEntity, and VideoClipEntity each carry three fields that
are optional in general but required in a ContinuationCluster:
`lastEngagementTimeMillis`, `watchNextType`, and
`lastPlayBackPositionTimeMillis`. No other entity has them.

## Detail Files

- `~/workspace/custom-skills/engage-sdk-integration/watch-schema-fields-detail.md`
  — every Watch field's exact type and accessor signatures (each distinct
  signature stated once, including the eight fields whose signature varies
  by entity), each entity's optional fields in schema order, and the schema
  quirks not to "fix" — check those before generating entity code, as
  several look like errors but are as the schema states them. Open with
  `muse.read` when building, mapping, or validating any Watch entity.
