# Engage Watch — Media Home migration detail

Detail for `references/android/guide/playcore/engage/watch.md`. Open only
when migrating an existing Media Home integration. Media Home is deprecated
and superseded by Engage SDK, which publishes to more devices and form
factors. Questions: engage-developers@google.com.

## Data-model mapping

| Media Home (`MediaHomeVideoContract`) | Engage SDK |
|---|---|
| `com.google.android.mediahome.video.PreviewChannel` | `com.google.android.engage.common.datamodel.RecommendationCluster` |
| `com.google.android.mediahome.video.PreviewChannel.Builder` | `com.google.android.engage.common.datamodel.RecommendationCluster.Builder` |
| `com.google.android.mediahome.video.PreviewChannelHelper` | `com.google.android.engage.video.service.AppEngageVideoClient` |
| `com.google.android.mediahome.video.PreviewProgram` | Split into `EventVideo`, `LiveStreamingVideo`, `Movie`, `TvEpisode`, `TvSeason`, `TvShow`, `VideoClipEntity` |
| `com.google.android.mediahome.video.PreviewProgram.Builder` | Builders of those same split classes |
| `com.google.android.mediahome.video.VideoContract` | No longer needed |
| `com.google.android.mediahome.video.WatchNextProgram` | Attributes on `EventVideoEntity`, `LiveStreamingVideoEntity`, `MovieEntity`, `TvEpisodeEntity`, `TvSeasonEntity`, `TvShowEntity`, `VideoClipEntity` |
| `com.google.android.mediahome.video.WatchNextProgram.Builder` | Attributes on those same entity classes |

## Publishing model change

Media Home published clusters and entities through separate calls:

```java
// 1. Fetch existing channels
List<PreviewChannel> channels = PreviewChannelHelper.getAllChannels();
// 2. If none, publish new channels
long channelId = PreviewChannelHelper.publishChannel(builder.build());
// 3. If existing, decide whether to update channel contents
PreviewChannelHelper.updatePreviewChannel(channelId, builder.build());
// 4. Delete all programs in the channel
PreviewChannelHelper.deleteAllPreviewProgramsByChannelId(channelId);
// 5. Publish new programs in the channel
PreviewChannelHelper.publishPreviewProgram(builder.build());
```

Engage combines cluster and entities into one call — all entities in a
cluster publish together with it (Kotlin; Java mirrors with `new`):

```kotlin
RecommendationCluster.Builder()
            .addEntity(MOVIE_ENTITY)
            .addEntity(MOVIE_ENTITY)
            .addEntity(MOVIE_ENTITY)
            .setTitle("Top Picks For You")
            .build()
```
