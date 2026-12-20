# Engage SDK for shopping content

Integrate the Engage SDK to deliver personalized recommendations and
continuation content on on-device surfaces such as
[Collections](https://android-developers.googleblog.com/2024/07/introducing-collections-powered-by-engage-sdk.html),
[Entertainment Space](https://blog.google/products/android/entertainment-space/),
and the Play Store. It adds less than 50 KB (compressed) to the average APK and
takes most apps about a week of developer time. See the
[business site](http://play.google.com/console/about/programs/EngageSDK).

This guide is for developer partners delivering shopping content to Engage
content surfaces.

## Category support and surfaces

Surface eligibility depends on the app's content category.

| Status | Content category or use case | Supported surfaces |
|---|---|---|
| **Supported** (eligible on all surfaces) | Clothes shopping; online marketplace; retailer; food & drink shopping / grocery; discounts & coupons; pet / supplies; house & home / real estate | Collections; Play Store Apps tab; Play Store You tab; Play Store store listing page |
| **Not supported** | Shopper app; B2B shopping; seller / merchant app; receipts scanner rewards; telecom service; buy now pay later | — |

## Android skill

Use the Engage SDK [Android skill](https://developer.android.com/tools/agents/android-skills)
([GitHub](https://github.com/android/skills/tree/main/play/engage-sdk-integration))
to integrate, debug, and resolve implementation issues. Install it from the
[Android CLI](https://developer.android.com/tools/agents/android-cli):

    android skills add engage-sdk-integration

## Clusters

Six cluster types: **Recommendation**, **Featured**, **Shopping Cart**,
**Shopping List**, **Reorder**, and **Shopping Order Tracking**. The design is
based on a [bound service](https://developer.android.com/guide/components/bound-services).

- **Recommendation** — personalized or generalized (for example, trending)
  shopping suggestions from one developer partner: products, events, sales,
  promos, and subscriptions. A Recommendation Cluster is a UI view grouping
  recommendations from the same partner; a `ShoppingEntity` is a single item
  in it.
- **Featured** — entities from multiple partners in one UI grouping. There is
  a single Featured cluster, near the top of the UI above all Recommendation
  clusters; each partner may broadcast up to 10 entities into it.
- **Shopping Cart** — a single cluster near the top of the UI, above all
  Recommendation clusters, with a sneak peek of carts from many partners,
  nudging users to complete outstanding carts. Each partner may broadcast up
  to 3 `ShoppingCart` instances; a `ShoppingCart` must show the total item
  count and may include images for some cart items.
- **Shopping List** — a single cluster with a sneak peek of shopping lists
  from multiple partners, prompting users to return to the app to update and
  complete their lists.
- **Reorder** — a single cluster with a sneak peek of previous orders from
  multiple partners, prompting users to reorder. It must show the total item
  count of the previous order plus images or labels for its items.
- **Shopping Order Tracking** — a sneak peek of pending or recently completed
  orders from many partners, surfaced near the top of the UI above all
  Recommendation clusters. Each partner may broadcast multiple
  `ShoppingOrderTrackingEntity` items; each must show the order status and
  order time, and populating the expected delivery time is strongly
  recommended because it is displayed when provided. Provide multiple entities
  if an order has been split into multiple shipments.

| Cluster type | Cluster limit | Maximum entities in a cluster |
|---|---|---|
| Recommendation | At most 7 | At most 50 `ShoppingEntity` |
| Featured | At most 1 | At most 20 `ShoppingEntity` |
| Shopping Cart | At most 1 | At most 3 `ShoppingCart` (multiple carts only for apps with separate carts per merchant) |
| Shopping List | At most 1 | At most 3 `ShoppingList` |
| Shopping Reorder | At most 1 | At most 1 `ReorderEntity` |
| Shopping Order Tracking | At most 3 | At most 3 `ShoppingOrderTrackingEntity` |

## Pre-work

Minimum API level: 19. Add the library (and make sure its repository is in the
project's `build.gradle`):

```groovy
dependencies {
    implementation 'com.google.android.engage:engage-core:1.6.0'
}
```

See also [Package visibility in Android 11](https://developer.android.com/about/versions/11/privacy/package-visibility).

## Step 1: Provide entity data

Supported entities: `ShoppingEntity`, `ShoppingCart`, `ShoppingList`,
`Reorder` (`ShoppingReorderCluster`), and `ShoppingOrderTracking`
(`ShoppingOrderTrackingCluster`). Every entity's Action Uri is a required deep
link to the relevant in-app page; deep links can be used for attribution (see
the [FAQ](https://developer.android.com/guide/playcore/engage/faq#deeplinks-attribution)).
Full attribute tables are in the entities detail file below; the essentials:

- **`ShoppingEntity`** (product, promotion, deal, subscription, or event) —
  required: at least one poster image, Action Uri. Optional: title (under 90
  chars recommended), current price (required if strikethrough price is
  given), strikethrough price, callout and callout fine print (under 45 chars
  each), rating, and a `DisplayTimeWindow` (start/end epoch-millisecond
  timestamps; unset means always eligible).
- **Ratings** (`ShoppingEntity`) use the standard star system. Max value and
  current value (each a number ≥ 0.0) must be provided together. Rating Count
  (string) is for apps that control display formatting — abbreviate, e.g.
  `1M` for 1,000,000; Rating Count Value (long) is for apps that don't. If
  both are present, Count is displayed.
- **`ShoppingCart`** — required: Action Uri, number of items (total units,
  not distinct products: 3 identical shirts + 1 hat = 4; integer ≥ 1).
  Optional: action text (default *View Cart*, v1.1.0+), title (default *Your
  cart*, under 25 chars; include the merchant name if publishing a separate
  cart per merchant), up to 10 cart images in priority order, item labels
  (under 20 chars each), last user interaction timestamp (epoch milliseconds;
  passed by per-merchant publishers and may be used for ranking), and a
  `DisplayTimeWindow`. How many images/labels show depends on form factor.
- **`ShoppingList`** — required: Action Uri, number of items (≥ 1), item
  labels (1–10 in priority order, under 20 chars each), and last user
  interaction timestamp (epoch milliseconds). Optional title (default
  *Shopping list*, under 25 chars). How many labels show depends on form
  factor.
- **`ShoppingReorderCluster`** — required: Action Uri, number of items (total
  units: 3 small coffees + 1 croissant = 4; ≥ 1), and title (under 40 chars).
  Optional: action text (default *Reorder*, v1.1.0+), and up to 10 item labels
  (under 20 chars each) and/or up to 10 poster images — provide at least one
  of labels or images. How many show depends on form factor.
- **`ShoppingOrderTrackingCluster`** — required: title (about 50 chars),
  order type (`IN_STORE_PICKUP`, `SAME_DAY_DELIVERY`, or
  `MULTI_DAY_DELIVERY`), status (about 25 chars; e.g. "Running late", "In
  transit", "Delayed", "Shipped", "Delivered", "Out of stock", "Order
  ready"), order time (epoch milliseconds; displayed if no expected delivery
  window is present), and Action Uri. Optional: `OrderDeliveryTimeWindow`
  start/end (epoch milliseconds for delivery or pickup readiness), poster
  image (1:1 recommended), number of items (≥ 1), description (about 180
  chars) or a subtitle list (up to 3, max 50 chars each) — only one of the
  two is displayed — order value current price, order number (max 25 chars),
  and tracking number (max 25 chars).

### Image specifications

| Aspect ratio | Minimum pixels | Recommended pixels |
|---|---|---|
| Square (1x1) **Preferred for non-featured clusters** | 300x300 | 1200x1200 |
| Landscape (1.91x1) **Preferred for featured clusters** | 600x314 | 1200x628 |
| Portrait (4x5) | 480x600 | 960x1200 |

Formats: PNG, JPG, static GIF, WebP. Maximum file size 5120 KB. Keep
important content in the center 80% of the image and use a transparent
background so it displays properly in dark and light themes.

## Step 2: Provide cluster data

Run the publish job in the background (for example with
[WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager)),
scheduled regularly or on events such as app open or adding an item to the
cart. `AppEngageShoppingClient` publishes shopping clusters. Its APIs:
`isServiceAvailable`, `publishRecommendationClusters`, `publishFeaturedCluster`,
`publishShoppingCarts`, `publishShoppingLists`,
`publishShoppingReorderCluster`, `publishShoppingOrderTrackingCluster`,
`publishUserAccountManagementRequest`, `updatePublishStatus`,
`deleteRecommendationsClusters`, `deleteFeaturedCluster`,
`deleteShoppingCartCluster`, `deleteShoppingListCluster`,
`deleteReorderCluster`, `deleteShoppingOrderTrackingCluster`,
`deleteUserManagementCluster`, and `deleteClusters`. Kotlin/Java examples for
all of them are in the publishing detail file below.

**Publish APIs are upserts:** each call transactionally removes that cluster
type's existing data from the partner and stores the new data; on error the
whole request is rejected and existing state is kept. Never call delete then
publish to replace content. Listen to each publish task's result so failures
can be recovered and resubmitted (see Error handling).

### `isServiceAvailable`

Check whether the service is available and content can be presented, for each
cluster type you intend to publish. In v1.6.0+ (recommended), pass a
`ServiceAvailabilityRequest` built with `addIntendedClusterType(...)`; the
result is a map from cluster type to boolean, and a failed task means the IPC
call itself failed (retry / handle error). The pre-v1.6.0 no-argument form
returning a single boolean is deprecated. To migrate with an AI coding tool
(such as Gemini in Android Studio), prompt: "Use the engage-sdk-integration
skill to use Engage SDK 1.6.0 and refactor isServiceAvailable to pass
ServiceAvailabilityRequest for publishing all cluster types."

| Cluster type | `ClusterType` constant | Value |
|---|---|---|
| Unknown | `TYPE_UNKNOWN` | 0 |
| Recommendation | `TYPE_RECOMMENDATION` | 1 |
| Featured | `TYPE_FEATURED` | 2 |
| Continuation | `TYPE_CONTINUATION` | 3 |
| Shopping Cart | `TYPE_SHOPPING_CART` | 4 |
| User Management | `TYPE_ENGAGEMENT` | 8 |
| Shopping List | `TYPE_SHOPPING_LIST` | 9 |
| Shopping Reorder | `TYPE_SHOPPING_REORDER` | 10 |
| Shopping Order Tracking | `TYPE_SHOPPING_ORDER_TRACKING` | 11 |
| Subscription | `TYPE_SUBSCRIPTION` | 12 |

Conditional availability: some apps enable/disable the Engage service
intermittently to reduce serving costs, which leaves stale content unpresented
and some surfaces unserved. From v1.6.0, with intermittent ingestion,
continuation clusters (Shopping Cart, Shopping List, Reorder, and Shopping
Order Tracking) stay enabled by default on all supported devices while other
types (such as Recommendations) toggle intermittently. If that default
doesn't fit, contact engage-developers@google.com. Keep a periodic job
checking availability: it can change with Android version upgrades, app
upgrades, installs, and uninstalls, and data should publish once the service
becomes available.

### Publish APIs

- `publishRecommendationClusters` — a list of `RecommendationCluster`, each
  with a required `ShoppingEntity` list, a required title (under 25 chars
  recommended, e.g. *Black Friday Deals*), an optional subtitle, and an
  optional Action Uri to the full recommendations page.
- `publishFeaturedCluster` — one `FeaturedCluster`.
- `publishShoppingCarts` — a list of `ShoppingCart`; for separate carts per
  merchant, include the merchant name in the title.
- `publishShoppingLists` — a list of `ShoppingList`.
- `publishShoppingReorderCluster` — one `ShoppingReorderCluster`.
- `publishShoppingOrderTrackingCluster` — one `ShoppingOrderTrackingCluster`.
- `publishUserAccountManagementRequest` — a Sign In card directing users to
  the app's sign-in page so the app can publish (or personalize) content.
  `SignInCardEntity` metadata: Action Uri (required, deep link to sign-in);
  image (16:9, 1264x712) and title — at least one of the two required;
  optional action text (CTA, e.g. "Sign in") and subtitle.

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

Call delete APIs only when there is no content to publish, never delete-then-
publish to replace content, and contact engage-developers@google.com before
using them. On error the request is rejected and existing state is kept.
`deleteRecommendationsClusters`, `deleteFeaturedCluster`,
`deleteShoppingCartCluster`, `deleteShoppingListCluster`,
`deleteReorderCluster`, and `deleteUserManagementCluster` each delete their
cluster's content (all v1.1.0+); `deleteShoppingOrderTrackingCluster` does
the same for order tracking (v1.4.0+); `deleteClusters` deletes one or many
given cluster types.

### Error handling

Errors come back as an `AppEngageException` whose `errorCode` is one of:

| Code | Name | Meaning |
|---|---|---|
| 1 | `SERVICE_NOT_FOUND` | Service not available on the device |
| 2 | `SERVICE_NOT_AVAILABLE` | Service on the device but unavailable at call time (e.g. explicitly disabled) |
| 3 | `SERVICE_CALL_EXECUTION_FAILURE` | Task execution failed due to threading issues; can be retried |
| 4 | `SERVICE_CALL_PERMISSION_DENIED` | Caller not allowed to make the service call |
| 5 | `SERVICE_CALL_INVALID_ARGUMENT` | Request contains invalid data (e.g. more than the allowed number of clusters) |
| 6 | `SERVICE_CALL_INTERNAL` | Error on the service side |
| 7 | `SERVICE_CALL_RESOURCE_EXHAUSTED` | Service call made too frequently |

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
`exported` and `enabled` true) so it fires when the app isn't running and can
publish content then. Registration code is in the broadcasts detail file below.

| Intent | Start |
|---|---|
| `com.google.android.engage.action.PUBLISH_RECOMMENDATION` | `publishRecommendationClusters` |
| `com.google.android.engage.action.PUBLISH_FEATURED` | `publishFeaturedCluster` |
| `com.google.android.engage.action.shopping.PUBLISH_SHOPPING_CART` | `publishShoppingCarts` |
| `com.google.android.engage.action.shopping.PUBLISH_SHOPPING_LIST` | `publishShoppingLists` |
| `com.google.android.engage.action.shopping.PUBLISH_REORDER_CLUSTER` | `publishShoppingReorderCluster` |
| `com.google.android.engage.action.shopping.PUBLISH_SHOPPING_ORDER_TRACKING_CLUSTER` | `publishShoppingOrderTrackingCluster` |

## Verification, contact, and next steps

- Verify the finished integration with the
  [Engage developer integration workflow](https://developer.android.com/guide/playcore/engage/workflow);
  see the [Engage SDK FAQ](https://developer.android.com/guide/playcore/engage/faq).
- Questions: [engage-developers@google.com](mailto:engage-developers@google.com).
- Next steps: email engage-developers@google.com with the integrated APK
  ready for Google testing; Google verifies it internally and reports any
  needed changes; when testing passes, Google confirms you may publish the
  updated APK to the Play Store; once Google confirms the published APK, your
  Recommendation, Featured, Shopping Cart, Shopping List, Reorder, and
  Shopping Order Tracking clusters become visible to users.

## Detail Files

- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/shopping-entities.md` — full attribute/requirement/format tables for `ShoppingEntity`, `ShoppingCart`, `ShoppingList`, `ShoppingReorderCluster`, and `ShoppingOrderTrackingCluster`, plus image specifications; open with `muse.read` when building or validating entity data.
- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/shopping-publishing.md` — `isServiceAvailable` (v1.6.0+ and deprecated pre-1.6.0), all publish, sign-in-card, status, and delete APIs with Kotlin and Java examples, and error handling; open with `muse.read` when implementing publishing.
- `~/workspace/custom-skills/engage-sdk-integration/references/android/guide/playcore/engage/shopping-broadcasts.md` — dynamic (Kotlin/Java) and static (AndroidManifest) `BroadcastReceiver` registration code and the six publish intents; open with `muse.read` when implementing the receiver.
