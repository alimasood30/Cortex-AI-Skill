# Engage TV schema — full field detail

Detail for `references/schemas/tv.md`. Open when building or validating a TV
entity: it gives every field's exact type and accessor signatures, and each
entity's optional fields. Required fields per entity are listed in `tv.md`;
required (there) plus optional (here) is the entity's complete field set —
a field in neither list does not exist on that entity.

## Field signatures

One row per distinct signature. Most fields have one signature wherever
they appear; the eight fields with variants (`entityId`, `posterImages`,
`name`, `availabilityTimeWindows`, `genres`, `contentRatings`,
`platformSpecificPlaybackUris`, `seasonNumber`) show which entities use
each variant. `—` means the schema defines no such accessor.

| Field | Type | Setter / adder | Bulk adder | Getter | Applies to |
|---|---|---|---|---|---|
| `entityId` | `String` | `setEntityId(String)` | — | `getEntityId()` | MovieEntity, TvShowEntity, TvSeasonEntity, TvEpisodeEntity, LiveStreamingVideoEntity, VideoClipEntity. |
| `entityId` | `@NonNull String` | `setEntityId(@NonNull String)` | — | `getEntityId()` | LiveTvProgramEntity, LiveTvChannelEntity. |
| `posterImages` | `List<Image>` | `addPosterImage(Image)` | `addPosterImages(List<Image>)` | `getPosterImages()` | MovieEntity, TvShowEntity, TvSeasonEntity, TvEpisodeEntity, LiveStreamingVideoEntity, VideoClipEntity. |
| `posterImages` | `List<List<Image>>` | `addPosterImage(@NonNull Image)` | `addPosterImages(List<Image>)` | `getPosterImages()` | MediaActionFeedEntity. |
| `posterImages` | `List<@NonNull Image>` | `addPosterImage(@NonNull Image)` | `addPosterImages(List<Image>)` | `getPosterImages()` | LiveTvProgramEntity. |
| `name` | `String` | `setName(String)` | — | `getName()` | MovieEntity, TvShowEntity, TvSeasonEntity, TvEpisodeEntity, LiveStreamingVideoEntity, VideoClipEntity. |
| `name` | `@NonNull String` | `setName(@NonNull String)` | — | `getName()` | MediaActionFeedEntity, LiveTvProgramEntity, LiveTvChannelEntity. |
| `lastEngagementTimeMillis` | `Long` | `setLastEngagementTimeMillis(long)` | — | `getLastEngagementTimeMillis()` | all entities with this field. Required for ContinuationCluster. |
| `watchNextType` | `@WatchNextType int` | `setWatchNextType(@WatchNextType int)` | — | `getWatchNextType()` | all entities with this field. Required for ContinuationCluster. |
| `lastPlayBackPositionTimeMillis` | `Long` | `setLastPlayBackPositionTimeMillis(long)` | — | `getLastPlayBackPositionTimeMillis()` | all entities with this field. Required for ContinuationCluster. |
| `availabilityTimeWindows` | `List<DisplayTimeWindow>` | `addAvailabilityTimeWindow(DisplayTimeWindow)` | — | `getAvailabilityTimeWindows()` | MovieEntity, TvShowEntity, TvSeasonEntity, TvEpisodeEntity, LiveStreamingVideoEntity, VideoClipEntity. |
| `availabilityTimeWindows` | `List<@NonNull DisplayTimeWindow>` | `addAvailabilityTimeWindow(@NonNull DisplayTimeWindow)` | `addAvailabilityTimeWindows(List<DisplayTimeWindow>)` | `getAvailabilityTimeWindows()` | LiveTvProgramEntity. |
| `allAvailabilityTimeWindows` | `List<List<DisplayTimeWindow>>` | `addAllAvailabilityTimeWindows(DisplayTimeWindow)` | `addAllAvailabilityTimeWindows(List<DisplayTimeWindow>)` | — | all entities with this field. |
| `playBackUri` | `Uri` | `setPlayBackUri(Uri)` | — | `getPlayBackUri()` | all entities with this field. |
| `infoPageUri` | `Uri` | `setInfoPageUri(Uri)` | — | `getInfoPageUri()` | all entities with this field. |
| `releaseDateEpochMillis` | `Long` | `setReleaseDateEpochMillis(long)` | — | `getReleaseDateEpochMillis()` | all entities with this field. |
| `availability` | `@ContentAvailability int` | `setAvailability(@ContentAvailability int)` | — | `getAvailability()` | all entities with this field. |
| `durationMillis` | `Long` | `setDurationMillis(long)` | — | `getDurationMillis()` | all entities with this field. |
| `genres` | `List<String>` | `addGenre(String)` | `addGenres(List<String>)` | `getGenres()` | MovieEntity, TvShowEntity, TvSeasonEntity, TvEpisodeEntity. |
| `genres` | `List<@NonNull String>` | `addGenre(@NonNull String)` | `addGenres(List<String>)` | `getGenres()` | LiveTvProgramEntity, LiveStreamingVideoEntity. |
| `contentRatings` | `List<String>` | `addContentRating(RatingSystem)` | `addContentRatings(List<RatingSystem>)` | `getContentRatings()` | MovieEntity, TvShowEntity, TvSeasonEntity, TvEpisodeEntity. |
| `contentRatings` | `List<@NonNull RatingSystem>` | `addContentRating(@NonNull RatingSystem)` | `addContentRatings(List<RatingSystem>)` | `getContentRatings()` | LiveTvProgramEntity, LiveStreamingVideoEntity, LiveTvChannelEntity. |
| `downloadedOnDevice` | `Boolean` | `setDownloadedOnDevice(boolean)` | — | `isDownloadedOnDevice()` | all entities with this field. |
| `price` | `Price` | `setPrice(Price)` | — | `getPrice()` | all entities with this field. |
| `platformSpecificPlaybackUris` | `List<PlatformSpecificUri>` | `addPlatformSpecificPlaybackUri(PlatformSpecificUri)` | `addPlatformSpecificPlaybackUris(List<PlatformSpecificUri>)` | `getPlatformSpecificPlaybackUris()` | MovieEntity, TvShowEntity, TvEpisodeEntity, LiveStreamingVideoEntity, VideoClipEntity. |
| `platformSpecificPlaybackUris` | `List<@NonNull PlatformSpecificUri>` | `addPlatformSpecificPlaybackUri(@NonNull PlatformSpecificUri)` | `addPlatformSpecificPlaybackUris(List<PlatformSpecificUri>)` | `getPlatformSpecificPlaybackUris()` | LiveTvProgramEntity, LiveTvChannelEntity. |
| `recommendationReason` | `@NonNull RecommendationReason` | `setRecommendationReason(@NonNull RecommendationReason)` | — | `getRecommendationReason()` | all entities with this field. |
| `description` | `@NonNull String` | `setDescription(@NonNull String)` | — | `getDescription()` | all entities with this field. |
| `contentRatingsLegacies` | `List<List<String>>` | `addContentRatingsLegacy(String)` | `addContentRatingsLegacy(List<String>)` | `getContentRatingsLegacy()` | all entities with this field. |
| `callToActionText` | `@NonNull String` | `setCallToActionText(@NonNull String)` | — | `getCallToActionText()` | all entities with this field. |
| `tags` | `List<@NonNull String>` | `addTag(@NonNull String)` | `addTags(List<String>)` | `getTags()` | all entities with this field. |
| `firstEpisodeAirDateEpochMillis` | `Long` | `setFirstEpisodeAirDateEpochMillis(long)` | — | `getFirstEpisodeAirDateEpochMillis()` | all entities with this field. |
| `latestEpisodeAirDateEpochMillis` | `Long` | `setLatestEpisodeAirDateEpochMillis(long)` | — | `getLatestEpisodeAirDateEpochMillis()` | all entities with this field. |
| `seasonCount` | `Integer` | `setSeasonCount(int)` | — | `getSeasonCount()` | all entities with this field. |
| `seasonNumber` | `Integer` | `setSeasonNumber(int)` | — | — | TvSeasonEntity. |
| `seasonNumber` | `String` | `setSeasonNumber(String)` | — | `getSeasonNumber()` | TvEpisodeEntity. |
| `seasonDisplayNumber` | `String` | `setSeasonDisplayNumber(String)` | — | `getSeasonDisplayNumber()` | all entities with this field. |
| `episodeCount` | `Integer` | `setEpisodeCount(int)` | — | `getEpisodeCount()` | all entities with this field. |
| `episodeNumber` | `Integer` | `setEpisodeNumber(int)` | — | — | all entities with this field. |
| `episodeDisplayNumber` | `String` | `setEpisodeDisplayNumber(String)` | — | `getEpisodeDisplayNumber()` | all entities with this field. |
| `airDateEpochMillis` | `Long` | `setAirDateEpochMillis(long)` | — | `getAirDateEpochMillis()` | all entities with this field. |
| `seasonTitle` | `String` | `setSeasonTitle(String)` | — | `getSeasonTitle()` | all entities with this field. |
| `showTitle` | `String` | `setShowTitle(String)` | — | `getShowTitle()` | all entities with this field. |
| `isNextEpisodeAvailable` | `Boolean` | `setIsNextEpisodeAvailable(boolean)` | — | `getIsNextEpisodeAvailable()` | all entities with this field. |
| `dataFeedElementId` | `@NonNull String` | `setDataFeedElementId(@NonNull String)` | — | `getDataFeedElementId()` | all entities with this field. |
| `channelId` | `@NonNull String` | `setChannelId(@NonNull String)` | — | `getChannelId()` | all entities with this field. |
| `channelName` | `@NonNull String` | `setChannelName(@NonNull String)` | — | `getChannelName()` | all entities with this field. |
| `channelLogoImage` | `@NonNull Image` | `setChannelLogoImage(@NonNull Image)` | — | `getChannelLogoImage()` | all entities with this field. |
| `startTimeEpochMillis` | `Long` | `setStartTimeEpochMillis(long)` | — | `getStartTimeEpochMillis()` | all entities with this field. |
| `endTimeEpochMillis` | `Long` | `setEndTimeEpochMillis(long)` | — | `getEndTimeEpochMillis()` | all entities with this field. |
| `broadcaster` | `String` | `setBroadcaster(String)` | — | `getBroadcaster()` | all entities with this field. |
| `viewCount` | `String` | `setViewCount(String)` | — | `getViewCount()` | all entities with this field. |
| `broadcasterIcon` | `Image` | `setBroadcasterIcon(Image)` | — | `getBroadcasterIcon()` | all entities with this field. |
| `logoImage` | `@NonNull Image` | `setLogoImage(@NonNull Image)` | — | `getLogoImage()` | all entities with this field. |
| `createdTimeEpochMillis` | `Long` | `setCreatedTimeEpochMillis(long)` | — | `getCreatedTimeEpochMillis()` | all entities with this field. |
| `creator` | `String` | `setCreator(String)` | — | `getCreator()` | all entities with this field. |
| `creatorImage` | `Image` | `setCreatorImage(Image)` | — | `getCreatorImage()` | all entities with this field. |
| `rating` | `@NonNull String` | `setRating(@NonNull String)` | — | `getRating()` | all entities with this field. |
| `agencyName` | `@NonNull String` | `setAgencyName(@NonNull String)` | — | `getAgencyName()` | all entities with this field. |
| `platformType` | `@PlatformType int` | `setPlatformType(@PlatformType int)` | — | `getPlatformType()` | all entities with this field. |
| `actionUri` | `Uri` | `setActionUri(Uri)` | — | `getActionUri()` | all entities with this field. |
| `entitlementId` | `String` | `setEntitlementId(String)` | — | `getEntitlementId()` | all entities with this field. |
| `displayName` | `String` | `setDisplayName(String)` | — | `getDisplayName()` | all entities with this field. |
| `expirationTimeMillis` | `Long` | `setExpirationTimeMillis(long)` | — | `getExpirationTimeMillis()` | all entities with this field. |
| `bundledSubscriptionProviderPackageName` | `String` | `setBundledSubscriptionProviderPackageName(String)` | — | `getBundledSubscriptionProviderPackageName()` | all entities with this field. |
| `subscriptionType` | `@SubscriptionType int` | `setSubscriptionType(@SubscriptionType int)` | — | `getSubscriptionType()` | all entities with this field. |
| `entitlements` | `List<SubscriptionEntitlement>` | `addEntitlement(SubscriptionEntitlement)` | `addEntitlements(List<SubscriptionEntitlement>)` | `getEntitlements()` | all entities with this field. |

## Optional fields by entity

In schema order.

- **MovieEntity** (23 fields, 7 required): `entityId`, `lastEngagementTimeMillis`, `watchNextType`, `lastPlayBackPositionTimeMillis`, `availabilityTimeWindows`, `allAvailabilityTimeWindows`, `infoPageUri`, `releaseDateEpochMillis`, `genres`, `downloadedOnDevice`, `price`, `platformSpecificPlaybackUris`, `recommendationReason`, `description`, `callToActionText`, `tags`.
- **TvShowEntity** (23 fields, 8 required): `entityId`, `lastEngagementTimeMillis`, `watchNextType`, `lastPlayBackPositionTimeMillis`, `availabilityTimeWindows`, `allAvailabilityTimeWindows`, `playBackUri`, `firstEpisodeAirDateEpochMillis`, `latestEpisodeAirDateEpochMillis`, `genres`, `price`, `recommendationReason`, `description`, `callToActionText`, `tags`.
- **TvSeasonEntity** (20 fields, 9 required): `entityId`, `lastEngagementTimeMillis`, `watchNextType`, `lastPlayBackPositionTimeMillis`, `availabilityTimeWindows`, `allAvailabilityTimeWindows`, `playBackUri`, `firstEpisodeAirDateEpochMillis`, `latestEpisodeAirDateEpochMillis`, `genres`, `price`.
- **TvEpisodeEntity** (27 fields, 10 required): `entityId`, `lastEngagementTimeMillis`, `watchNextType`, `lastPlayBackPositionTimeMillis`, `availabilityTimeWindows`, `allAvailabilityTimeWindows`, `infoPageUri`, `genres`, `seasonNumber`, `seasonTitle`, `downloadedOnDevice`, `price`, `showTitle`, `isNextEpisodeAvailable`, `platformSpecificPlaybackUris`, `callToActionText`, `tags`.
- **MediaActionFeedEntity** (7 fields, 1 required): `name`, `recommendationReason`, `description`, `posterImages`, `callToActionText`, `tags`.
- **LiveTvProgramEntity** (14 fields, 0 required): `channelId`, `channelName`, `channelLogoImage`, `platformSpecificPlaybackUris`, `contentRatings`, `genres`, `availabilityTimeWindows`, `posterImages`, `recommendationReason`, `description`, `entityId`, `name`, `callToActionText`, `tags`.
- **LiveStreamingVideoEntity** (21 fields, 4 required): `entityId`, `lastEngagementTimeMillis`, `watchNextType`, `lastPlayBackPositionTimeMillis`, `availabilityTimeWindows`, `allAvailabilityTimeWindows`, `startTimeEpochMillis`, `endTimeEpochMillis`, `viewCount`, `broadcasterIcon`, `platformSpecificPlaybackUris`, `description`, `genres`, `contentRatings`, `recommendationReason`, `callToActionText`, `tags`.
- **LiveTvChannelEntity** (9 fields, 0 required): `entityId`, `name`, `description`, `logoImage`, `contentRatings`, `platformSpecificPlaybackUris`, `recommendationReason`, `callToActionText`, `tags`.
- **VideoClipEntity** (18 fields, 6 required): `entityId`, `lastEngagementTimeMillis`, `watchNextType`, `lastPlayBackPositionTimeMillis`, `availabilityTimeWindows`, `allAvailabilityTimeWindows`, `creatorImage`, `viewCount`, `downloadedOnDevice`, `platformSpecificPlaybackUris`, `callToActionText`, `tags`.
- **RatingSystem** (2 fields, 2 required): no optional fields.
- **PlatformSpecificUri** (2 fields, 2 required): no optional fields.
- **SubscriptionEntitlement** (3 fields, 1 required): `displayName`, `expirationTimeMillis`.
- **BundledSubscription** (4 fields, 0 required): `bundledSubscriptionProviderPackageName`, `subscriptionType`, `expirationTimeMillis`, `entitlements`.

## Schema quirks — do not "fix" these

- `contentRatings` on Movie/TvShow/TvSeason/TvEpisode is typed
  `List<String>` yet its adders take `RatingSystem` / `List<RatingSystem>`;
  on LiveTvProgram/LiveStreamingVideo/LiveTvChannel it is
  `List<@NonNull RatingSystem>` with `@NonNull` adder. Both forms are as
  the schema states them.
- `contentRatingsLegacies` (Movie/TvShow/TvSeason/TvEpisode, required) is
  `List<List<String>>`; single and bulk adders share the name
  `addContentRatingsLegacy` (String vs `List<String>` overloads) and the
  getter is singular: `getContentRatingsLegacy()`.
- `allAvailabilityTimeWindows` is `List<List<DisplayTimeWindow>>` with no
  getter; single and bulk adders share the name
  `addAllAvailabilityTimeWindows` (`DisplayTimeWindow` vs
  `List<DisplayTimeWindow>` overloads). Plain `availabilityTimeWindows`
  has a bulk adder only on LiveTvProgramEntity.
- `seasonNumber` differs by entity: TvSeasonEntity required `Integer`,
  `setSeasonNumber(int)`, no getter; TvEpisodeEntity optional `String`,
  `setSeasonNumber(String)`, `getSeasonNumber()`. TvEpisodeEntity's
  required `episodeNumber` (`Integer`, `setEpisodeNumber(int)`) likewise
  has no getter; with `allAvailabilityTimeWindows`, these are the only
  fields without one.
- MediaActionFeedEntity `posterImages` is typed `List<List<Image>>`
  although its adders take `@NonNull Image` / `List<Image>`;
  LiveTvProgramEntity's is `List<@NonNull Image>`.
