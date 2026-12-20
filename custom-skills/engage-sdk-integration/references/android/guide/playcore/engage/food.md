# Engage SDK for food content

Integrate the Engage SDK to deliver personalized recommendations and
continuation content on on-device surfaces such as
[Collections](https://android-developers.googleblog.com/2024/07/introducing-collections-powered-by-engage-sdk.html),
[Entertainment Space](https://blog.google/products/android/entertainment-space/),
and the Play Store. It adds less than 50 KB (compressed) to the average APK and
takes most apps about a week of developer time. See the
[business site](http://play.google.com/console/about/programs/EngageSDK).

This guide covers food content: food ordering, food or restaurant reviews and
discovery, meal subscriptions, and recipes.

## Category support and surfaces

Surface eligibility depends on the app's content category.

| Status | Content category or use case | Supported surfaces |
|---|---|---|
| **Supported** (eligible on all surfaces) | Food / coffee / drink ordering or delivery; restaurant / food discovery, reviews, and reservations; meal subscriptions; recipes and cooking | Collections; Play Store Apps tab; Play Store You tab; Play Store store listing page |
| **Not supported** | Driver / deliverer app; cooking tools / controls | — |

## Android skill

Use the Engage SDK [Android skill](https://developer.android.com/tools/agents/android-skills)
([GitHub](https://github.com/android/skills/tree/main/play/engage-sdk-integration))
to integrate, debug, and resolve implementation issues. Install it from the
[Android CLI](https://developer.android.com/tools/agents/android-cli):

    android skills add engage-sdk-integration

## Clusters

Five cluster types: **Recommendation**, **Featured**, **Food Shopping Cart**,
**Food Shopping List**, and **Reorder**. The design is based on a
[bound service](https://developer.android.com/guide/components/bound-services).

- **Recommendation** — personalized or generalized (for example, new on sale)
  food suggestions from one developer partner: recipes, stores, dishes, or
  groceries. A cluster holds `ProductEntity`, `StoreEntity`, or `RecipeEntity`
  listings, never a mix of entity types.
- **Featured** — entities from multiple partners in one grouping. There is a
  single Featured cluster, near the top of the UI above all Recommendation
  clusters; each partner may broadcast up to 10 entities into it.
- **Food Shopping Cart** — a single cluster with a sneak peek of grocery carts
  from multiple partners, prompting users to complete outstanding carts. It
  must show the total item count and may include images for items in the cart.
- **Food Shopping List** — a single cluster with a sneak peek of grocery
  shopping lists from multiple partners, prompting users to return to the app
  to update and complete their lists.
- **Reorder** — a single cluster with a sneak peek of previous orders from
  multiple partners, prompting users to reorder. It must show the total item
  count of the previous order plus images or labels for its items.

| Cluster type | Cluster limit | Maximum entities in a cluster |
|---|---|---|
| Recommendation | At most 7 | At most 50 (`ProductEntity`, `RecipeEntity`, or `StoreEntity`) |
| Featured | At most 1 | At most 20 (`ProductEntity`, `RecipeEntity`, or `StoreEntity`) |
| Food Shopping Cart | At most 1 | At most 3 `FoodShoppingCart` |
| Food Shopping List | At most 1 | At most 3 `FoodShoppingList` |
| Food Reorder | At most 1 | At most 1 `ReorderEntity` |

## Pre-work

Minimum API level: 19. Add the library (and make sure its repository is in the
project's `build.gradle`):

```groovy
dependencies {
    implementation 'com.google.android.engage:engage-core:1.6.0'
}
```

## Step 1: Provide entity data

Supported entities: `ProductEntity`, `StoreEntity`, `RecipeEntity`,
`FoodShoppingCart`, `FoodShoppingList`, and `FoodReorderCluster`. Every
entity's Action Uri is a required deep link to the relevant in-app page; deep
links can be used for attribution (see the
[FAQ](https://developer.android.com/guide/playcore/engage/faq#deeplinks-attribution)).
Full attribute tables are in the entities detail file below; the essentials:

- **`ProductEntity`** (grocery item, dish, promotion) — required: at least one
  poster image, Action Uri. Optional: title (under 90 chars recommended),
  current price (required if strikethrough price is given), strikethrough
  price, callout and callout fine print (under 45 chars each), rating, and a
  `DisplayTimeWindow` (start/end epoch-millisecond timestamps; unset means
  always eligible).
- **`StoreEntity`** (restaurant, grocery store) — required: poster image,
  Action Uri. Optional, under 45 chars each unless noted: title, location,
  callout, callout fine print, category (for dining, cuisine such as "french",
  "ramen", "fine dining"), description (under 90 chars), and rating.
- **`RecipeEntity`** — required: poster image, Action Uri. Optional: title,
  author, cook/preparation time, callout, category (under 45 chars each),
  description (under 90 chars), and rating.
- **Ratings** (Product/Store/Recipe) use the standard star system. Max value
  and current value (each a number ≥ 0.0) must be provided together. Rating
  Count (string) is for apps that control display formatting — abbreviate,
  e.g. `1M` for 1,000,000; Rating Count Value (long) is for apps that don't.
  If both are present, Count is displayed.
- **`FoodShoppingCart`** — required: Action Uri, number of items (total units,
  not distinct products: 3 oranges + 1 apple = 4; integer ≥ 1), and last user
  interaction timestamp (epoch milliseconds). Optional: title (default
  *Your cart*, under 25 chars), action text (default *View Cart*, v1.1.0+), up
  to 10 cart images in priority order, item labels (under 20 chars each), and
  a `DisplayTimeWindow`. How many images/labels show depends on form factor.
- **`FoodShoppingList`** — required: Action Uri, number of items (≥ 1), last
  user interaction timestamp, and item labels (1–10 in priority order, under
  20 chars each). Optional title (default *Shopping list*, under 25 chars).
- **`FoodReorderCluster`** — required: Action Uri, number of items (total
  units: 3 small coffees + 1 croissant = 4; ≥ 1), and title (under 40 chars).
  Optional: action text (default *Reorder*, v1.1.0+), and up to 10 item labels
  (under 20 chars each) and/or up to 10 poster images — provide at least one
  of labels or images.

### Image specifications

| Aspect ratio | Minimum pixels | Recommended pixels |
|---|---|---|
| Square (1x1) **Preferred** | 300x300 | 1200x1200 |
| Landscape (1.91x1) | 600x314 | 1200x628 |
| Portrait (4x5) | 480x600 | 960x1200 |

Formats: PNG, JPG, static GIF, WebP. Maximum file size 5120 KB. Keep
important content in the center 80% of the image and use a transparent
background so it displays properly in dark and light themes.

## Step 2: Provide cluster data

Run the publish job in the background (for example with
[WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager)),
scheduled regularly or on events such as app open or adding an item to the
cart. `AppEngageFoodClient` publishes food clusters. Its APIs:
`isServiceAvailable`, `publishRecommendationClusters`, `publishFeaturedCluster`,
`publishFoodShoppingCarts`, `publishFoodShoppingLists`, `publishReorderCluster`,
`publishUserAccountManagementRequest`, `updatePublishStatus`,
`deleteRecommendationsClusters`, `deleteFeaturedCluster`,
`deleteFoodShoppingCartCluster`, `deleteFoodShoppingListCluster`,
`deleteReorderCluster`, `deleteUserManagementCluster`, and `deleteClusters`.
Kotlin/Java examples for all of them are in the publishing detail file below.

**Publish APIs are upserts:** each call transactionally removes that cluster
type's existing data from the partner and stores the new data; on error the
whole request is rejected and existing state is kept. Never call delete then
publish to replace content. Listen to each publish task's result so failures
can be recovered and resubmitted (see Error handling).

### `isServiceAvailable`

Check availability for each cluster type you intend to publish. In v1.6.0+
(recommended), pass a `ServiceAvailabilityRequest` built with
`addIntendedClusterType(...)`; the result is a map from cluster type to
boolean, and a failed task means the IPC call itself failed (retry / handle
error). The pre-v1.6.0 no-argument form returning a single boolean is
deprecated. To migrate with an AI coding tool, prompt: "Use the
engage-sdk-integration skill to use Engage SDK 1.6.0 and refactor
isServiceAvailable to pass ServiceAvailabilityRequest for publishing all
cluster types."

| Cluster type | `ClusterType` constant | Value |
|---|---|---|
| Unknown | `TYPE_UNKNOWN` | 0 |
| Recommendation | `TYPE_RECOMMENDATION` | 1 |
| Featured | `TYPE_FEATURED` | 2 |
| Continuation | `TYPE_CONTINUATION` | 3 |
| Food Reorder | `TYPE_FOOD_REORDER` | 5 |
| Food Shopping Cart | `TYPE_FOOD_SHOPPING_CART` | 6 |
| Food Shopping List | `TYPE_FOOD_SHOPPING_LIST` | 7 |
| User Management | `TYPE_ENGAGEMENT` | 8 |
| Subscription | `TYPE_SUBSCRIPTION` | 12 |

Conditional availability: some apps enable/disable the Engage service
intermittently to reduce serving costs, which leaves stale content unpresented
and some surfaces unserved. From v1.6.0, with intermittent ingestion,
continuation clusters (Food Shopping Cart, Food Shopping List, Reorder) stay
enabled by default on all supported devices while other types (such as
Recommendations) toggle intermittently. If that default doesn't fit, contact
engage-developers@google.com. Keep a periodic job checking availability: it
can change with Android version upgrades, app upgrades, installs, and
uninstalls, and data should publish once the service becomes available.

### Publish APIs

- `publishRecommendationClusters` — a list of `RecommendationCluster`, each
  with a required same-type entity list, a required title (under 25 chars
  recommended, e.g. *Big savings on Thanksgiving menu*), an optional subtitle,
  and an optional Action Uri to the full recommendations page.
- `publishFeaturedCluster` — one `FeaturedCluster`.
- `publishFoodShoppingCarts` — a list of `FoodShoppingCart`.
- `publishFoodShoppingLists` — a list of `FoodShoppingList`.
- `publishReorderCluster` — one `FoodReorderCluster`.
- `publishUserAccountManagementRequest` — a Sign In card directing users to
  the app's sign-in page so the app can publish (or personalize) content.
  `SignInCardEntity` metadata: Action Uri (required, deep link to sign-in);
  image (16:9, 1264x712) and title — at least one of the two required; optional
  action text (CTA, e.g. "Sign in") and subtitle.

### `updatePublishStatus`

Strongly recommended whenever no clusters are published, and worth sending in
all scenarios: explicit status populates integration-health dashboards, an
expected `NOT_PUBLISHED` state avoids false app-health alerts, it shows when
data is and isn't published, and Google may use it to nudge users. Codes in
`AppEngagePublishStatusCode`:

- `PUBLISHED` — content is published.
- `NOT_PUBLISHED_REQUIRES_SIGN_IN` — user not signed in. Prefer publishing the
  Sign In card; use this code if you can't.
- `NOT_PUBLISHED_REQUIRES_SUBSCRIPTION` — user not subscribed.
- `NOT_PUBLISHED_INELIGIBLE_LOCATION` — user location ineligible.
- `NOT_PUBLISHED_NO_ELIGIBLE_CONTENT` — no eligible content.
- `NOT_PUBLISHED_FEATURE_DISABLED_BY_CLIENT` — feature disabled by the client
  (v1.3.1+).
- `NOT_PUBLISHED_CLIENT_ERROR` — client error (v1.3.1+).
- `NOT_PUBLISHED_SERVICE_ERROR` — service error (v1.3.1+).
- `NOT_PUBLISHED_OTHER` — other reason; contact engage-developers@google.com
  before using it.

### Delete APIs

`deleteRecommendationsClusters`, `deleteFeaturedCluster`,
`deleteFoodShoppingCartCluster`, `deleteFoodShoppingListCluster`,
`deleteReorderCluster`, and `deleteUserManagementCluster` (each available from
v1.1.0) remove that cluster's data; `deleteClusters` takes a
`DeleteClustersRequest` with one or many cluster types and removes all
matching clusters. On error the request is rejected and existing state is
kept. Call delete only when there is no content to publish, never as part of
replacing content, and contact engage-developers@google.com before using
delete APIs.

### Error handling

Failures surface as an `AppEngageException` carrying an `AppEngageErrorCode`:

| Code | Name | Meaning |
|---|---|---|
| 1 | `SERVICE_NOT_FOUND` | Service not available on the device |
| 2 | `SERVICE_NOT_AVAILABLE` | Service present but unavailable at call time (e.g. explicitly disabled) |
| 3 | `SERVICE_CALL_EXECUTION_FAILURE` | Threading failure; can be retried |
| 4 | `SERVICE_CALL_PERMISSION_DENIED` | Caller not allowed to make the call |
| 5 | `SERVICE_CALL_INVALID_ARGUMENT` | Invalid request data (e.g. too many clusters) |
| 6 | `SERVICE_CALL_INTERNAL` | Service-side error |
| 7 | `SERVICE_CALL_RESOURCE_EXHAUSTED` | Calls made too frequently |

## Step 3: Handle broadcast intents

Besides scheduled publishing, register a `BroadcastReceiver` for publish
requests. These intents serve app reactivation and forced data sync, fire
infrequently (only when the Engage Service judges content possibly stale, e.g.
a week old), and keep content fresh even if the app hasn't run for a long
time. Register the receiver **both** ways: dynamically with
`Context.registerReceiver()` (for apps live in memory, using
`BroadcastReceiverPermissions.BROADCAST_REQUEST_DATA_PUBLISH_PERMISSION`) and
statically with a `<receiver>` tag in `AndroidManifest.xml`
(`android:permission="com.google.android.engage.REQUEST_ENGAGE_DATA"`,
`exported` and `enabled` true) so it fires when the app isn't running and
can publish content then.
Registration code is in the broadcasts detail file below.

| Intent | Start |
|---|---|
| `com.google.android.engage.action.PUBLISH_RECOMMENDATION` | `publishRecommendationClusters` |
| `com.google.android.engage.action.PUBLISH_FEATURED` | `publishFeaturedCluster` |
| `com.google.android.engage.action.food.PUBLISH_FOOD_SHOPPING_CART` | `publishFoodShoppingCarts` |
| `com.google.android.engage.action.food.PUBLISH_FOOD_SHOPPING_LIST` | `publishFoodShoppingLists` |
| `com.google.android.engage.action.food.PUBLISH_REORDER_CLUSTER` | `publishReorderCluster` |

## Verification, contact, and next steps

- Verify the finished integration with the
  [Engage developer integration workflow](https://developer.android.com/guide/playcore/engage/workflow);
  see the [Engage SDK FAQ](https://developer.android.com/guide/playcore/engage/faq).
- Questions: [engage-developers@google.com](mailto:engage-developers@google.com).
- Next steps: email engage-developers@google.com with the integrated APK ready
  for Google testing; Google verifies it internally and reports any needed
  changes; when testing passes, Google confirms you may publish the updated
  APK to the Play Store; once Google confirms the published APK, your
  Recommendation, Featured, Shopping Cart, Shopping List, and Reorder clusters
  become visible to users.

## Detail Files

- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/food-entities.md` — full attribute/requirement/format tables for `ProductEntity`, `StoreEntity`, `RecipeEntity`, `FoodShoppingCart`, `FoodShoppingList`, and `FoodReorderCluster`, plus image specifications; open with `muse.read` when building or validating entity data.
- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/food-publishing.md` — `isServiceAvailable` (v1.6.0+ and deprecated pre-1.6.0), all publish, sign-in-card, status, and delete APIs with Kotlin and Java examples, and error handling; open with `muse.read` when implementing publishing.
- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/food-broadcasts.md` — dynamic (Kotlin/Java) and static (AndroidManifest) `BroadcastReceiver` registration code and the five publish intents; open with `muse.read` when implementing the receiver.
