# Play Billing Library release detail — 1.x to 4.x

History behind the summary in
`references/android/google/play/billing/release-notes.md`. Open only when
the effective baseline is 4.x or earlier, or when identifying which old
API a legacy call came from. Most APIs named here were later deprecated
and removed; the replacement is noted where the notes give one. Code
samples from the original 1.x notes used since-removed APIs (`setSku()`,
`querySkuDetailsAsync()`) and are not kept.

## 4.1.0 (2022-02-23)

- `BillingClient.showInAppMessages()` for handling subscription payment
  declines: https://developer.android.com/google/play/billing/subscriptions#payment-declines

## 4.0.0 (2021-05-18)

- `BillingClient.queryPurchasesAsync(String, PurchasesResponseListener)`
  replaces `queryPurchases(String)`, to be removed later. (The String
  overload itself was removed in 8.0.0 for the `QueryPurchasesParams` form.)
- New subscription replacement mode `IMMEDIATE_AND_CHARGE_FULL_PRICE`.
- `BillingClient.getConnectionState()`; Javadoc/implementation state which
  thread a method can be called on and which thread results post to.
- `BillingFlowParams.Builder.setSubscriptionUpdateParams()` is the way to
  initiate subscription updates, replacing and removing
  `BillingFlowParams#getReplaceSkusProrationMode`, `#getOldSkuPurchaseToken`,
  `#getOldSku`, `Builder#setReplaceSkusProrationMode`, `Builder#setOldSku`.
- `Purchase.getQuantity()` and `PurchaseHistoryRecord.getQuantity()`.
- `Purchase.getSkus()` and `PurchaseHistoryRecord.getSkus()` replace
  `getSku` on both, which were removed.
- Removed `BillingFlowParams#getSku`, `#getSkuDetails`, `#getSkuType`.

## 3.0.3 (2021-03-12), 3.0.2 (2020-11-24), 3.0.1 (2020-09-30)

- 3.0.3: fixed memory leak on `endConnection()`; fixed single-task launch
  mode so `onPurchasesUpdated()` fires when the app resumes from the
  launcher with the billing dialog previously visible. Unity plugin updated
  to Java 3.0.3 for the same fixes.
- 3.0.2: fixed Kotlin extension coroutine failing with "Already resumed";
  fixed unresolved references with kotlinx.coroutines 1.4+.
- 3.0.1: fixed `PurchasesUpdatedListener` possibly not being called when
  the app was killed and restored during the billing flow.

## 3.0.0 (2020-06-08)

- Removed: rewarded SKU support; `ChildDirected` and `UnderAgeOfConsent`
  parameters; deprecated developer-payload methods; deprecated
  `BillingFlowParams.setAccountId()` and `setDeveloperId()`; deprecated
  `setOldSkus(String)` and `addOldSku(String)`.
- Added nullability annotations.
- `SkuDetails.getIntroductoryPriceCycles()` returns `int`, not `String`.
- Fixed billing flow treated as having extra params when none were set.

## 2.2.1 (2020-05-20)

- Updated the default Java library version the Kotlin extension depends on.

## 2.2.0 (2020-03-23)

- Purchases attributed to the correct user without custom developer-payload
  solutions; developer payload deprecated, to be removed later (removed in
  3.0.0). Alternatives:
  https://developer.android.com/google/play/billing/developer-payload
- Unity: Play Billing Library 2 for Unity released alongside Java/Kotlin,
  for game developers using the Unity in-app purchase API:
  https://developer.android.com/google/play/billing/unity
- Deprecated `setDeveloperPayload()`/`getDeveloperPayload()` on
  `AcknowledgePurchaseParams` and on `ConsumeParams`.
- `BillingFlowParams.setAccountId()` renamed `setObfuscatedAccountId()`
  (64-character limit, no personally identifiable information);
  `setAccountId()` deprecated. Added `setObfuscatedProfileId()`, working
  the same way.
- `Purchase.getAccountIdentifiers()` returns the obfuscated account
  identifiers set in `BillingFlowParams`.
- `BillingClient.loadRewardedSku()` deprecated with rewarded SKUs.

## 2.1.0 (2019-12-10)

- Kotlin extension released: idiomatic Kotlin APIs, better null-safety,
  coroutines. Examples:
  https://developer.android.com/google/play/billing/billing_library_overview
- `BillingFlowParams.setOldSku(String)` deprecated, replaced by
  `setOldSku(String, String purchaseToken)` to disambiguate when multiple
  accounts on the device own the same SKU.

## 2.0.3 (2019-08-05), 2.0.2 (2019-07-08), 2.0.1 (2019-06-06)

- 2.0.3: `querySkuDetailsAsync()` occasionally failed with
  `DEVELOPER_ERROR` instead of succeeding; fixed.
- 2.0.2: reference-documentation updates only, no functionality change.
- 2.0.1: debug messages sometimes returned `null`; potential memory leak.

## 2.0 (2019-05-07)

Rules from this release that still govern current integrations:

- Acknowledge every purchase within three days of granting entitlement, or
  the user is automatically refunded and the purchase revoked. Consuming
  with `consumeAsync()` within three days already acknowledges, so no
  extra step is needed there. Applies to PBL 2.0 and newer, not to older
  versions or the AIDL API. For pending transactions the three-day window
  starts at `PURCHASED`, not while `PENDING`. For subscriptions,
  acknowledge any purchase with a new purchase token — initial purchases,
  plan changes and re-signups, not renewals. Check first with
  `Purchase.isAcknowledged()` or the acknowledgement booleans in the
  Developer API (`Purchases.products`, `Purchases.subscriptions`).
  Acknowledge via `consumeAsync()` for consumables,
  `acknowledgePurchase()` for non-consumed products, or the server API
  `acknowledge()`.
- Pending transactions must be supported: grant entitlement only when
  `Purchase.getPurchaseState()` is `PURCHASED`, never while `PENDING`
  (for example cash paid at a physical store). Enable with
  `enablePendingPurchases()` at initialization — its form changed in
  7.0.0/8.0.0 to `enablePendingPurchases(PendingPurchasesParams)`. Check
  status on app start (now with `queryPurchasesAsync()`) and in
  `onPurchasesUpdated()`. The Developer API
  `Purchases.products` gained a `PENDING` state; pending was not supported
  for subscriptions then (prepaid-plan pending arrived in 7.0.0). New
  real-time developer notification `OneTimeProductNotification` with
  `ONE_TIME_PRODUCT_PURCHASED` or `ONE_TIME_PRODUCT_CANCELED`, only for
  delayed payment forms such as cash. Acknowledge only at `PURCHASED`.
  License testers get two delayed-payment test instruments that
  auto-complete or auto-cancel after a couple of minutes; verify the app
  neither grants nor acknowledges immediately, and does both once the
  completing instrument finishes.

Superseded parts of 2.0:

- `BillingFlowParams.setSku()` removed; products had to be fetched with
  `querySkuDetailsAsync()` and passed via `setSkuDetails()`, and caching
  `SkuDetails` between sessions was discouraged. Both APIs are gone:
  `queryProductDetailsAsync()`/`ProductDetails` from 5.0.0,
  `querySkuDetailsAsync()` removed in 8.0.0.
- Developer payload supported, attachable only at acknowledge/consume
  (not at flow launch, unlike AIDL, because purchases can start outside
  the app), read via `Purchase.getDeveloperPayload()`, immutable once set.
  Deprecated in 2.2.0, removed in 3.0.0.
- Consistent offers, then in testing with general availability not
  guaranteed: `SkuDetails.getOriginalPriceAmountMicros()` and
  `getOriginalPrice()` returned the pre-discount price.
- `consumeAsync()` takes `ConsumeParams` (purchase token plus optional
  developer payload) instead of a raw token; the old form was removed.
- `queryPurchaseHistoryAsync()` returns `PurchaseHistoryRecord`, like
  `Purchase` without `autoRenewing`, `orderId` and `packageName`; the data
  itself was unchanged.
- APIs that returned a `BillingResponse` int now return `BillingResult`
  (response code plus an en-US debug string not meant for end users).
- `SkuDetails.getIntroductoryPriceAmountMicros()` returns `long`, not
  `String`.

## 1.2.2 (2019-03-07) and 1.2.1 (2019-03-04)

- 1.2.2: fixed a 1.2.1 threading issue — background calls no longer block
  the main thread. Instantiation fully migrated to a background thread to
  reduce ANRs; instantiating from a background thread is allowed, main
  thread still recommended.
- 1.2.1: rewarded products added (removed in 3.0.0); public constructors
  for `PurchasesResult` and `SkuDetailsResult` for testing;
  `SkuDetails.getOriginalJson()`; all AIDL service calls on background
  threads; null callback listeners no longer passed into public APIs.

## 1.2 (2018-10-18)

- Library licensed under the Android Software Development Kit License
  Agreement.
- `launchPriceChangeConfirmationFlow` prompted users to review a pending
  subscription price change set in Play Console, via
  `PriceChangeFlowParams` and `PriceChangeConfirmationListener`. Removed
  in the 6.0.0 era (as `launchPriceConfirmationFlow`).
- New proration mode `DEFERRED`: subscription update applies at next
  renewal.
- `BillingFlowParams.setSku()` deprecated for `setSkuDetails()`.

## 1.1 (2018-05-07)

- Proration mode specifiable in `BillingFlowParams` for subscription
  upgrade/downgrade; the `replaceSkusProration` boolean flag unsupported,
  use `replaceSkusProrationMode`. Modes then:
  `IMMEDIATE_WITH_TIME_PRORATION` (immediate, expiration prorated,
  default), `IMMEDIATE_AND_CHARGE_PRORATED_PRICE` (immediate, same cycle,
  prorated charge, upgrade only), `IMMEDIATE_WITHOUT_PRORATION`
  (immediate, new price at next recurrence, same cycle). All superseded
  by `ReplacementMode` (6.0.0) and item-level replacement params (8.1.0).
- `launchBillingFlow()` triggers the `PurchasesUpdatedListener` callback
  for failed responses too, asynchronously, keeping the synchronous return
  value (issue 68087141).
- Async methods exit early when the service is disconnected; `Builder`
  param objects no longer mutate built objects.

## 1.0 (2017-09-19)

Announcement: https://android-developers.googleblog.com/2017/09/google-play-billing-library-10-released.html

- Billing permission embedded in the library manifest;
  `com.android.vending.BILLING` no longer needed in the app manifest.
- `BillingClient.Builder` via `BillingClient.newBuilder(context)`;
  builder pattern for `SkuDetailsParams`; API argument names and order
  made consistent.
- `launchBillingFlow()` takes a `BillingFlowParams` instance.
- `queryPurchaseHistoryAsync()` and `querySkuDetailsAsync()` arguments
  wrapped in builders; results returned as response code plus a list of
  `SkuDetails`, unwrapping the previous result class.
- `onConsumeResponse()` argument order changed for consistency;
  `PurchaseResult` unwrapped.
- Bug fixes: no response code in `PURCHASES_UPDATED` bundle
  (https://issuetracker.google.com/issues/64075043); `ProxyBillingActivity`
  and `PurchasesUpdatedListener` during device rotation
  (https://issuetracker.google.com/issues/63266562).

## Developer Preview 1 (2017-06-12)

Announcement: https://android-developers.googleblog.com/2017/06/money-made-easily-with-new-google-play.html

- Preview release: abstraction layer over the AIDL billing service so
  developers could focus on app logic such as architecture and navigation.
