# Engage SDK — Other verticals: entity attributes in full

Detail file for `otherverticals.md` in this directory. Open it when building or
validating a specific entity for the "other" categories (reservations, events,
lodging, places, people, articles). The main guide holds cluster rules, shared
conventions in brief, image specs, content categories, and publishing.

## Shared field conventions

These apply wherever the field appears below; entity tables only note what
differs.

- **Action Uri** — required on all 12 entities. Deep link to the entity in the
  provider app; deep links can be used for attribution
  (https://developer.android.com/guide/playcore/engage/faq#deeplinks-attribution).
- **Poster images** — only 1 image is shown when several are provided.
  Recommended aspect ratio 16:9. If a badge is provided, keep 24dp safe space
  at the top and bottom of the image. Entity tables note where an optional
  poster is highly recommended.
- **Title** — free text, recommended max 50 chars, unless the table gives a
  different limit.
- **Description / subtitle list** — description is one paragraph, recommended
  180 chars; subtitle list is up to 3 single-line subtitles, recommended max
  50 chars each. Either the description or the subtitle list is displayed,
  not both.
- **Badges** — each badge is free text (max 15 chars) or a small image, shown
  as an overlay on the image/video (for example "Live update", article read
  duration). For each badge, either text or image is required.
- **Location** — structured fields country, city, display address, street
  address, state/province, zip code, neighborhood; each free text,
  recommended max ~20 chars. Display address is what the user sees (address
  or venue name).
- **Rating** — max value and current value are numbers ≥ 0.0 and must be
  provided together. Count is a string the app abbreviates itself (for
  example "1M" for 1,000,000, so it is not truncated on small displays);
  count value is a long the SDK abbreviates. If both count and count value
  are present, count is displayed.
- **Price** — current price (free text) is conditionally required: it must be
  provided if a strikethrough (original) price is provided. Price callout
  features a promo, event, or member discount; recommended under 45 chars,
  longer text may ellipsize.
- **Service provider** — name (free text) and/or logo image; either text or
  image is required for the service provider.
- **Times** — epoch timestamps in milliseconds.
- **Content categories** — list of `TYPE_*` enums, most relevant first; see
  the main guide for the 17 values, and each table below for eligibility.
  The enum is
  spelled `TYPE_HEALTH_AND_FITENESS` in the source.

## Recommendation and Featured entities

### `GenericFeaturedEntity` (Featured cluster)

Single top/hero content from a developer; the most important content for the
user, unlike a Recommendation item.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Poster images | Required | |
| Title | Optional | Recommended 50 chars |
| Description | Optional | |
| Subtitle list | Optional | |
| Badges (text / image) | Optional | |
| Content categories | Optional | Any category eligible |

### `ArticleEntity` (Recommendation and Continuation)

Text-based content relevant to more than one category; more text/image
metadata than `GenericFeaturedEntity`. Examples: marketing content, news
snippet. In Continuation it represents unfinished articles or other content
the user would continue from where they left off.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Title | Required | |
| Poster images | Optional | Highly recommended |
| Source — title | Optional | Author, organization, or reporter name; under 25 chars |
| Source — image | Optional | Author/organization/reporter image |
| Description | Optional | |
| Subtitle list | Optional | |
| Badges (text / image) | Optional | |
| Content publish time | Optional | When content was published/updated in the app |
| Last engagement time | Conditionally required | Required in the Continuation cluster |
| Progress percentage | Conditionally required | Required in Continuation; int 0–100 inclusive, % consumed |
| Content categories | Optional | Any category eligible |

### `EventEntity` (Recommendation)

A future event; start time is the critical information.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Title | Required | |
| Start time | Required | |
| Event mode | Required | Enum: `VIRTUAL`, `IN_PERSON`, `HYBRID` |
| Poster images | Required | |
| Location — country, city, display address | Conditionally required | Required for `IN_PERSON` or `HYBRID` events |
| Location — street, state, zip, neighborhood | Optional | |
| End time | Optional | |
| Description | Optional | |
| Subtitle list | Optional | |
| Badges (text / image) | Optional | |
| Price — current / strikethrough / callout | Conditionally required / optional / optional | |
| Content categories | Optional | Subset only: `TYPE_MOVIES_AND_TV_SHOWS` (cinema), `TYPE_DIGITAL_GAMES` (eSports), `TYPE_MUSIC` (concert), `TYPE_TRAVEL_AND_LOCAL` (tour, festival), `TYPE_HEALTH_AND_FITENESS` (yoga class), `TYPE_EDUCATION` (class), `TYPE_SPORTS` (football game), `TYPE_DATING` (meetup) |

### `LodgingEntity` (Recommendation)

Accommodation: hotel, apartment, vacation home for short- or long-term rental.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Title | Required | |
| Poster images | Required | |
| Location — country, city, display address | Required | |
| Location — street, state, zip, neighborhood | Optional | |
| Badges (text / image) | Optional | |
| Description | Optional | |
| Subtitle list | Optional | |
| Availability time window — start / end | Optional | When the lodging is open/available |
| Rating — max / current / count / count value | Optional | |
| Price — current / strikethrough / callout | Conditionally required / optional / optional | |

No content-categories field.

### `StoreEntity` (Recommendation)

An individual store, restaurant, cafe, or grocery store; the venue is the
critical information. Its text fields use tighter limits and it has no
badges, subtitles, or content categories.

| Attribute | Requirement | Notes |
|---|---|---|
| Poster images | Required | At least one image |
| Action Uri | Required | |
| Title | Optional | Store name; under 45 chars, longer may ellipsize |
| Location | Optional | Single free-text field (not structured); under 45 chars |
| Callout | Optional | Promo, event, or update; under 45 chars |
| Callout fine print | Optional | Under 45 chars |
| Description | Optional | Under 90 chars |
| Rating — max / current / count / count value | Optional | |

### `PointOfInterestEntity` (Recommendation)

A place of interest: gas station, event venue, theme park, museum, tourist
attraction, hiking trail. Location is critical. Do not use it for lodging, a
store, or a dining venue.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Title | Required | |
| Poster images | Required | |
| Location — country, city, display address | Required | |
| Location — street, state, zip, neighborhood | Optional | |
| Availability time window — start / end | Optional | When the place is open/available |
| Badges (text / image) | Optional | |
| Description | Optional | |
| Subtitle list | Optional | |
| Rating — max / current / count / count value | Optional | |
| Price — current / strikethrough / callout | Conditionally required / optional / optional | Ticket/entry-pass price |
| Content categories | Optional | Subset only: `TYPE_TRAVEL_AND_LOCAL`, `TYPE_MOVIES_AND_TV_SHOWS` (theater), `TYPE_MEDICAL` (hospital), `TYPE_EDUCATION` (school), `TYPE_SPORTS` (stadium) |

### `PersonEntity` (Recommendation)

A person, for example in health and fitness, sports, or dating.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Profile — name | Required | Name, id, or handle, e.g. "John Doe", "@TeamPixel"; max 50 chars |
| Profile — avatar | Required | Must be square 1:1 |
| Profile — additional text | Optional | For example the handle; max 15 chars |
| Profile — additional image | Optional | Small image, e.g. verified badge |
| Header image | Optional | 16:9 recommended; highly recommended; 24dp badge safe space |
| Popularity — count | Optional | Followers/popularity, e.g. "3.7 M"; count + label combined max 20 chars; count wins over count value |
| Popularity — count value | Optional | Long; use when the app does not abbreviate itself |
| Popularity — label | Optional | For example "Likes"; count + label combined max 20 chars |
| Popularity — visual | Optional | Icon/emoji for the interaction; must be square 1:1; more than 1 image allowed, not all shown on all form factors |
| Rating — max value | Required | Must pair with current value |
| Rating — current value | Required | Must pair with max value |
| Rating — count / count value | Optional | |
| Location — country, city, display address, street, state, zip, neighborhood | Optional | Where the person is located or serving |
| Badges (text / image) | Optional | |
| Description | Optional | |
| Subtitle list | Optional | |
| Content categories | Optional | Subset only: `TYPE_HEALTH_AND_FITENESS` (yoga/fitness trainer), `TYPE_HOME_AND_AUTO` (plumber), `TYPE_SPORTS` (player), `TYPE_DATING` |

## Reservation entities (Continuation cluster)

### `RestaurantReservationEntity`

Upcoming or ongoing restaurant/cafe reservation.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Title | Required | |
| Reservation start time | Required | |
| Location — country, city, display address | Required | |
| Location — street, state, zip, neighborhood | Optional | |
| Poster images | Optional | 16:9 recommended |
| Description | Optional | |
| Subtitle list | Optional | |
| Table size | Optional | People in the reservation group; integer > 0 |

No badges, price, rating, or reservation ID field.

### `EventReservationEntity`

Upcoming or ongoing event reservation: sports (football match), gaming
(eSports), entertainment (cinema, concert, theater, book signing), travel/POI
(guided tours, museum tickets), social/seminar/conference, education/training.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Title | Required | |
| Start time | Required | |
| Event mode | Required | Enum: `VIRTUAL`, `IN_PERSON`, `HYBRID` |
| Location — country, city, display address | Conditionally required | Required for `IN_PERSON` or `HYBRID` |
| Location — street, state, zip, neighborhood | Optional | |
| Poster images | Optional | Highly recommended |
| End time | Optional | |
| Service provider — name / image | Optional | For example event organizer/tour name |
| Description | Optional | |
| Subtitle list | Optional | |
| Badges (text / image) | Optional | |
| Reservation ID | Optional | Free text |
| Price — current / strikethrough / callout | Conditionally required / optional / optional | Ticket/pass price |
| Rating — max / current / count / count value | Optional | |
| Content categories | Optional | Same subset as `EventEntity` |

### `LodgingReservationEntity`

Upcoming or ongoing hotel or vacation-rental reservation.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Title | Required | For example "Your Stay from Dec 12th" |
| Check-in time | Required | |
| Check-out time | Required | |
| Location — country, city, display address | Required | |
| Location — street, state, zip, neighborhood | Optional | |
| Poster images | Optional | |
| Description | Optional | |
| Subtitle list | Optional | |
| Reservation ID | Optional | Free text |
| Rating — max / current / count / count value | Optional | |
| Price — current / strikethrough / callout | Conditionally required / optional / optional | |

### `TransportationReservationEntity`

Upcoming or ongoing transportation reservation. The terminology mentions
flight, ferry, train, bus, ride-hailing, and cruise, but the type enum below
has no ride-hailing or cruise value.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Title | Required | For example "SFO to SAN" |
| Transportation type | Required | Enum: `FLIGHT`, `TRAIN`, `BUS`, `FERRY` |
| Departure time | Required | |
| Arrival time | Required | |
| Transportation number | Required | Flight/bus/train/ferry/cruise number; free text |
| Boarding time | Required | Source adds "(if applicable)" |
| Departure location — country, city, display address, street, state, zip, neighborhood | Optional | All seven fields |
| Arrival location — country, city, display address, street, state, zip, neighborhood | Optional | All seven fields |
| Service provider — name / image | Optional | For example airline name |
| Poster images | Optional | 16:9 recommended |
| Description | Optional | |
| Subtitle list | Optional | |
| Reservation ID | Optional | Free text |
| Price — current / strikethrough / callout | Conditionally required / optional / optional | |

### `VehicleRentalReservationEntity`

Upcoming or ongoing vehicle-rental reservation.

| Attribute | Requirement | Notes |
|---|---|---|
| Action Uri | Required | |
| Title | Required | For example "Avis Union Square SF" |
| Pickup time | Required | |
| Return time | Optional | |
| Pickup address — country, city, display address, street, state, zip, neighborhood | Optional | All seven fields |
| Return address — country, city, display address, street, state, zip, neighborhood | Optional | All seven fields |
| Service provider — name / image | Optional | For example "Avis Car Rental" |
| Poster images | Optional | 16:9 recommended |
| Description | Optional | |
| Subtitle list | Optional | |
| Confirmation ID | Optional | Free text (not called reservation ID) |
| Price — current / strikethrough / callout | Conditionally required / optional / optional | |

## UI examples

Source figures showing one entity in its cluster (base:
`https://developer.android.com/static/images/guide/playcore/engage/`):

- Recommendation: `article-entity-travel.png`, `event-entity-travel.png`,
  `lodging-entity-travel.png`, `store-entity-travel.png`,
  `poi-entity-travel.png`, `person-entity-dating.png`
- Continuation: `article-entity-continuation-travel.png`,
  `restaurant-reservation-entity-travel.png`,
  `event-reservation-entity-travel.png`,
  `lodging-reservation-entity-travel.png`,
  `transportation-reservation-entity-travel.png`,
  `vehicle-rental-reservation-entity-travel.png`
- Featured: `featured-item-health-and-fitness.png`
