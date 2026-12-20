# Engage Watch entities — full attribute detail

Detail for `references/android/guide/playcore/engage/watch.md`. Open when
building or validating a Watch entity. Shared rules are stated once here;
each entity section lists only what differs.

## Shared by all six entities

Entities: `MovieEntity`, `TvShowEntity`, `TvSeasonEntity`,
`TvEpisodeEntity`, `LiveStreamingVideoEntity`, `VideoClipEntity`
(the last is a social-media video, e.g. TikTok or YouTube).

- **Name — required.**
- **Poster images — required:** at least one, provided with an aspect ratio.
  Landscape is preferred; passing both portrait and landscape for different
  scenarios is recommended.
- **Call to action text — optional,** free text.
- **Tags — optional,** list of tags.
- **Deep links:** playback and info-page URIs are deep links into the
  provider app and can carry attribution parameters
  (https://developer.android.com/guide/playcore/engage/faq#deeplinks-attribution).

### Continuation-cluster fields (all six, conditionally required)

- **Watch next type** — required in the Continuation cluster, one of:
  - `CONTINUE`: user has watched more than 1 minute of this content.
  - `NEW`: user watched all available episodes of episodic content and
    exactly one unwatched new episode has become available (TV shows,
    recorded matches in a series, etc.).
  - `NEXT`: user watched one or more complete episodes and either more than
    one episode remains, or exactly one remains that is not `NEW` and was
    released before the user started watching.
  - `WATCHLIST`: user explicitly added the movie, event, or series to a
    watchlist.
- **Last engagement time** — required in the Continuation cluster, epoch
  milliseconds.
- **Last playback position time** — required in the Continuation cluster
  when watch next type is `CONTINUE`, epoch milliseconds.

### Availability (Movie, TvShow, TvSeason, TvEpisode only — optional)

- `AVAILABLE`: available with no further action.
- `FREE_WITH_SUBSCRIPTION`: available after buying a subscription.
- `PAID_CONTENT`: requires purchase or rental.
- `PURCHASED`: already purchased or rented by the user.

Those four also share optional: **offer price** (free text), **genre**
(free text), **content ratings** (free text, industry standard, e.g.
https://www.spectrum.net/support/tv/tv-and-movie-ratings-descriptions).
LiveStreamingVideo and VideoClip have none of availability, offer price,
genre, or content ratings.

### Image specifications

- Formats: PNG, JPG, static GIF, WebP.
- Maximum file size: 5120 KB.
- Keep important content in the center 80% of the image (safe area).

## Per-entity attributes

### `MovieEntity`

| Attribute | Requirement | Notes |
|---|---|---|
| Playback URI | Required for mobile | Deep link that starts playing the movie |
| Platform-specific playback URIs | Optional mobile; required Google TV | |
| Info page URI | Optional | Deep link to movie details |
| Release date | Optional | Epoch milliseconds |
| Duration | **Required** | Milliseconds |

### `TvShowEntity`

| Attribute | Requirement | Notes |
|---|---|---|
| Info page URI | **Required** | Deep link to show details |
| Playback URI | Optional | Deep link that starts playing the show |
| Platform-specific playback URIs | Optional mobile; required Google TV | |
| First / latest episode air date | Optional | Epoch milliseconds |
| Season count | Optional | Positive integer |

### `TvSeasonEntity`

| Attribute | Requirement | Notes |
|---|---|---|
| Info page URI | **Required** | Deep link to season details |
| Playback URI | Optional | Deep link that starts playing the season |
| Display season number | Optional, v1.3.1+ | String |
| First / latest episode air date | Optional | Epoch milliseconds |
| Episode count | Optional | Positive integer |

No platform-specific playback URIs are listed for TvSeason.

### `TvEpisodeEntity`

| Attribute | Requirement | Notes |
|---|---|---|
| Playback URI | **Required** for mobile | Deep link that starts playing the episode |
| Platform-specific playback URIs | Optional mobile; required Google TV | |
| Info page URI | Optional | Deep link to episode details |
| Show title | Optional mobile; required Google TV Continue Watching | Parent show title |
| Season number | Optional mobile; required Google TV Continue Watching | String |
| Display episode number | Optional mobile; required Google TV Continue Watching, v1.3.1+ | String |
| Air date | Optional | Epoch milliseconds |
| Duration | **Required** | Positive, milliseconds |

### `LiveStreamingVideoEntity`

| Attribute | Requirement | Notes |
|---|---|---|
| Playback URI | **Required** for mobile | Deep link that starts playing the video |
| Platform-specific playback URIs | Optional mobile; required Google TV | |
| Broadcaster | Optional | Free text |
| Start / end time | Optional | Epoch milliseconds |
| View count | Optional | Free text, must be localized |

### `VideoClipEntity`

| Attribute | Requirement | Notes |
|---|---|---|
| Playback URI | **Required** for mobile | Deep link that starts playing the video |
| Platform-specific playback URIs | Optional mobile; required Google TV | |
| Created time | Optional | Epoch milliseconds |
| Duration | **Required** | Positive, milliseconds |
| Creator | Optional | Free text |
| Creator image | Optional | Creator avatar image |
| View count | Optional | Free text, must be localized |

## Builder example

Kotlin shown; Java uses the same builder with `new`, explicit
`new Image.Builder()`, and semicolons.

```kotlin
var movie = MovieEntity.Builder()
    .setName("Avengers")
    .addPosterImage(Image.Builder()
                          .setImageUri(Uri.parse("http://www.x.com/image.png"))
                          .setImageHeightInPixel(960)
                          .setImageWidthInPixel(408)
                          .build())
    .setPlayBackUri(Uri.parse("http://tv.com/playback/1"))
    .setReleaseDateEpochMillis(1633032895L)
    .setAvailability(ContentAvailability.AVAILABILITY_AVAILABLE)
    .setDurationMillis(12345678L)
    .addGenre("action")
    .addContentRating("R")
    .setWatchNextType(WatchNextType.TYPE_NEW)
    .setLastEngagementTimeMillis(1664568895L)
    .setCallToActionText("Watch Now")
    .addTag("Action")
    .build()
```
