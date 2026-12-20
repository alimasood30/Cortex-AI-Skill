# Google Play Billing Library release notes

Migration-relevant summary of every release from 1.0 (2017-09-19) to
9.1.0 (2026-06-18), newest first. The latest version in these notes is
**9.1.0**. Releases from 2.1.0 onward also shipped Kotlin extensions.
Full API names, signatures and guide links are in the detail files at
the end; open the era file for the versions a migration crosses.

The upgrade skill itself is an
[Android skill](https://developer.android.com/tools/agents/android-skills)
that installs from the
[Android CLI](https://developer.android.com/tools/agents/android-cli)
with `android skills add play-billing-library-version-upgrade`
(source: https://github.com/android/skills/tree/main/play/play-billing-library-version-upgrade),
activated by a prompt such as "Help me upgrade my Play Billing Library
implementation."

## SDK ladder

- `minSdkVersion`: 21 in 7.0.0, **23 from 8.1.0**.
- `targetSdkVersion`: 31 in 5.1.0, 34 in 7.0.0, **35 from 9.0.0**.
- 8.1.0 supports Kotlin 2.2.0. 9.0.0's blocked-Play-Store handling needs
  AndroidX.core 1.9 or later.

For a stepped migration, the values of the intermediate version govern
that step; for the final target, the newest values govern.

## 9.1.0 (2026-06-18) — Billing Choice

New Billing Choice APIs: `BillingClient.getBillingChoiceInfoAsync()`
(with `GetBillingChoiceInfoParams`, `BillingChoiceInfoResponseListener`,
and the Kotlin suspend extension `getBillingChoiceInfo()`) returning
`BillingChoiceInfo` with image URLs and loyalty information;
`showBillingProgramInformationDialog()` with its params and listener
classes; `BillingProgramAvailabilityDetails.BillingChoiceAvailabilityDetails`
and `ChoiceScreenType`.

## 9.0.0 (2026-05-19)

Migration guide: https://developer.android.com/google/play/billing/migrate-pbl-latest

- Blocked Play Store (for example OEM-customized kids mode) now returns
  `BILLING_UNAVAILABLE` instead of `ERROR`, with a *Play Store is blocked*
  debug message. Needs AndroidX.core 1.9+.
- `DeveloperProvidedBillingDetails.getLinkUri()` is now `@Nullable`;
  handle both `null` and `""` before parsing or launching an intent.
- In-app messaging can prompt users to confirm an upcoming opt-in price
  increase without leaving the app, from the first day they can accept
  it, at most once every 7 days.

## 8.3.0 (2025-12-23) — external payments

- New external-payments program: `BillingProgram.EXTERNAL_PAYMENTS`,
  `EnableBillingProgramParams`, `DeveloperBillingOptionParams`,
  `DeveloperProvidedBillingDetails`, `DeveloperProvidedBillingListener`;
  enable with `Builder.enableBillingProgram(EnableBillingProgramParams)`,
  launch with `BillingFlowParams.Builder.enableDeveloperBillingOption()`.
- Abandoning payment in an external app without returning now returns
  `USER_CANCELED` (1) with debug message `BILLING_ACTIVITY_PAUSED`,
  previously `ERROR` (6).

## 8.2.1 (2025-12-15) and 8.2.0 (2025-12-09)

- 8.2.0 added external content links and the new external-offers route:
  `Builder.enableBillingProgram(int)`, `isBillingProgramAvailableAsync()`
  for eligibility, `createBillingProgramReportingDetailsAsync()` for the
  external transaction token reporting requires, and
  `launchExternalLink()`. External offers also had policy changes (see
  detail file).
- 8.2.0 deprecated `enableExternalOffer()`,
  `isExternalOfferAvailableAsync()`,
  `createExternalOfferReportingDetailsAsync()` and
  `showExternalOfferInformationDialog()` — the 6.2.0 external-offer APIs.
- 8.2.1 fixed bugs in `isBillingProgramAvailableAsync()` and
  `createBillingProgramReportingDetailsAsync()`; use 8.2.1, not 8.2.0,
  for those APIs.

## 8.1.0 (2025-11-06)

- Suspended subscriptions: `queryPurchasesAsync()` can include them;
  `Purchase.isSuspended()` is `true` when paused or the renewal payment
  was declined. Do not grant access — send the user to the subscriptions
  center to fix payment or pause state.
- Item-level subscription replacement:
  `ProductDetailsParams.setSubscriptionProductReplacementParams()` with
  `SubscriptionProductReplacementParams.setOldProductId()` and
  `setReplacementMode()` (modes as in `SubscriptionUpdateParams`,
  remapped, plus new `KEEP_EXISTING` to keep the payment schedule).
  `SubscriptionUpdateParams.setSubscriptionReplacementMode()` will be
  deprecated in favour of this.
- Pre-order details for one-time products enabled:
  `oneTimePurchaseOfferDetails.getPreorderDetails()`.

## 8.0.0 (2025-06-30) — breaking

- "In-app items" are now "one-time products", with multiple purchase
  options and offers per product.
- Breaking: `queryProductDetailsAsync()` now returns unfetched products
  (not found, or no offers for the user) with a product-level status
  code, and `onProductDetailsResponse()` takes
  `(BillingResult, QueryProductDetailsResult)`.
- `Builder.enableAutoServiceReconnection()` opts in to automatic
  reconnection to the Play Billing Service, replacing manual
  `startConnection()` retries after disconnection.
- `launchBillingFlow()` results can carry a sub-response code:
  `PAYMENT_DECLINED_DUE_TO_INSUFFICIENT_FUNDS`, `USER_INELIGIBLE`, or the
  default `NO_APPLICABLE_SUB_RESPONSE_CODE`.
- Removed: `queryPurchaseHistory()`; `querySkuDetailsAsync()` (use
  `queryProductDetailsAsync()`); no-parameter
  `Builder.enablePendingPurchases()` (use
  `enablePendingPurchases(PendingPurchaseParams)`; the removed form
  equalled enabling one-time products only);
  `queryPurchasesAsync(String skuType, ...)` (use the
  `QueryPurchasesParams` form).

## 7.1.1 (2024-10-03) and 7.1.0 (2024-09-19)

Connection thread-safety improvements in 7.1.0, plus `BillingResult`
response-code testing that was buggy in 7.1.0 (only with billing-overrides
testing enabled) and fixed in 7.1.1 — use 7.1.1 to test response codes.

## 7.0.0 (2024-05-14) — breaking

- Installment subscriptions: `ProductDetails.InstallmentPlanDetails`
  exposes eligible installment base plans and commitment setup.
- Pending purchases: `PendingPurchasesParams` with
  `enablePendingPurchases(PendingPurchaseParams)` replaces the
  no-parameter form (deprecated here, removed in 8.0.0).
  `PendingPurchasesParams.Builder.enablePrepaidPlans()` adds pending
  transactions for subscription prepaid plans;
  `Purchase.getPendingPurchaseUpdate()` exposes a pending top-up, upgrade
  or downgrade.
- Removed: `enableAlternativeBilling()`, `AlternativeBillingListener`,
  `AlternativeChoiceDetails` (use `enableUserChoiceBilling()`,
  `UserChoiceBillingListener`, `UserChoiceDetails`);
  `BillingFlowParams.ProrationMode`, `setReplaceProrationMode()`,
  `setReplaceSkusProrationMode()` (use `ReplacementMode` with
  `setSubscriptionReplacementMode()`, itself superseded in 8.1.0);
  `setOldSkuPurchaseToken()` (use `setOldPurchaseToken()`).
- `queryPurchaseHistoryAsync()` deprecated: use `queryPurchasesAsync()`
  for active purchases, your own server for consumed purchases, and the
  voided-purchases API for canceled ones.
- `setOfferToken()` throws on an empty offer token.

## 6.2.1 (2024-04-16) and 6.2.0 (2024-03-06)

6.2.0 added the external-offer APIs (`enableExternalOffer()`,
`isExternalOfferAvailableAsync()`, `showExternalOfferInformationDialog()`,
`createExternalOfferReportingDetailsAsync()`), all deprecated in 8.2.0.
6.2.1 fixed the alternative-billing-only information dialog listener
sometimes not being called.

## 6.1.0 (2023-11-14)

- Alternative billing only (without user choice): `enableAlternativeBillingOnly()`,
  `isAlternativeBillingOnlyAvailableAsync()`,
  `showAlternativeBillingOnlyInformationDialog()`,
  `createAlternativeBillingOnlyReportingDetailsAsync()`.
- User choice billing replaced alternative billing: `UserChoiceBillingListener`,
  `UserChoiceDetails` and `enableUserChoiceBilling()` added; the
  `Alternative*` forms deprecated here and removed in 7.0.0.
- `getBillingConfigAsync()` retrieves the Google Play country.

## 6.0.1 (2023-06-22) and 6.0.0 (2023-05-10) — breaking

6.0.1 was an Android 14 compatibility update (as was 5.2.1 the same day).

- `ReplacementMode` replaces `ProrationMode` (kept for compatibility
  here, removed in 7.0.0).
- `PENDING` purchases get no order ID until they reach `PURCHASED`.
- Removed `queryPurchases` and `launchPriceConfirmationFlow` (the 5.0.0
  notes also list `queryPurchases` as removed; either way, use
  `queryPurchasesAsync`).
- New `NETWORK_ERROR` code for network issues, previously
  `SERVICE_UNAVAILABLE`. Timeouts now return `SERVICE_UNAVAILABLE`;
  `SERVICE_TIMEOUT` is no longer returned from 6.0.0 (earlier versions
  still return it).
- Additional logging of API usage and connection issues.

## 5.2.1 (2023-06-22), 5.2.0 (2023-04-06), 5.1.0 (2022-10-31)

- 5.2.1: Android 14 compatibility.
- 5.2.0: alternative billing for South Korea mobile/tablet
  (`AlternativeBillingListener`, `AlternativeChoiceDetails`,
  `enableAlternativeBilling()` — removed in 7.0.0) and
  `setOriginalExternalTransactionId()` for the originating subscription's
  external transaction ID.
- 5.1.0: `SubscriptionOfferDetails.getOfferId()` and `getBasePlanId()`.

## 5.0.0 (2022-05-11) — breaking

- New subscription model: multiple offers for one subscription product
  (migration guide in detail file).
- `queryProductDetailsAsync()` replaces `querySkuDetailsAsync()`
  (removed in 8.0.0). `SkuDetails` gives way to `ProductDetails`.
- `setIsOfferPersonalized()` for EU personalized-pricing disclosure.
- Removed `queryPurchases()` (replaced by `queryPurchasesAsync` since
  4.0.0) and `setVrPurchaseFlow()` (standard flow instead).
  `launchPriceChangeFlow` deprecated.

## 4.1.0 (2022-02-23) and 4.0.0 (2021-05-18)

- 4.1.0: `showInAppMessages()` for subscription payment declines.
- 4.0.0: `queryPurchasesAsync(String, ...)` replaces `queryPurchases()`
  (the String overload was removed in 8.0.0); replacement mode
  `IMMEDIATE_AND_CHARGE_FULL_PRICE`; `getConnectionState()`;
  `setSubscriptionUpdateParams()` replaces the old-SKU/proration getters
  and setters, which were removed; `getQuantity()` and `getSkus()` on
  `Purchase`/`PurchaseHistoryRecord` replace removed `getSku()`;
  `BillingFlowParams` `getSku`/`getSkuDetails`/`getSkuType` removed.

## 3.x and earlier (2017–2021)

The 2.0 rules below still govern current code; the remaining 1.x–3.x
changes matter when the baseline is that old, with full detail in the
1.x–4.x detail file.

- **2.0 (2019-05-07), still in force:** acknowledge every purchase within
  three days of granting entitlement or it is refunded and revoked
  (`consumeAsync()` within three days already acknowledges). The window
  starts at `PURCHASED`, not `PENDING`. Acknowledge subscriptions with a
  new purchase token (initial, plan change, re-signup — not renewals);
  check `Purchase.isAcknowledged()` first. Pending transactions must be
  supported: grant entitlement and acknowledge only at `PURCHASED`, never
  `PENDING`; pending was one-time-only then, with prepaid-plan pending
  added in 7.0.0. `BillingResult` replaced raw integer response codes.
- 3.0.0 (2020-06-08) removed rewarded SKUs, `ChildDirected`/
  `UnderAgeOfConsent`, developer-payload methods (deprecated in 2.2.0),
  `setAccountId()`/`setDeveloperId()` and `setOldSkus()`/`addOldSku()`,
  and added nullability annotations. 2.2.0 had renamed `setAccountId()`
  to `setObfuscatedAccountId()` (64 characters, no PII), added
  `setObfuscatedProfileId()` and `Purchase.getAccountIdentifiers()`, and
  deprecated developer payload and `loadRewardedSku()`. 2.1.0 released
  the Kotlin extension. 3.0.1–3.0.3 were bug fixes (restore-during-flow
  callback, Kotlin coroutine, `endConnection()` leak, single-task resume).
- 1.x: 1.0 (2017-09-19) embedded the billing permission in the library
  manifest and introduced `BillingClient.newBuilder()` and
  `BillingFlowParams`; 1.1 added proration modes and failure callbacks
  from `launchBillingFlow()`; 1.2 added `launchPriceChangeConfirmationFlow`
  (removed in the 6.0.0 era), `DEFERRED` proration and `setSkuDetails()`
  over `setSku()`; 1.2.1 added rewarded products (removed in 3.0.0);
  1.2.2 moved instantiation to a background thread. Developer Preview 1
  (2017-06-12) was an abstraction over the AIDL billing service.

## Detail Files

- `~/workspace/custom-skills/play-billing-library-version-upgrade/release-notes-detail-8x-9x.md`
  — full 8.0.0–9.1.0 API names, signatures and guide links (Billing
  Choice, external payments/offers/links, suspended and replacement
  subscriptions). Open with `muse.read` when implementing or checking
  any 8.x/9.x API.
- `~/workspace/custom-skills/play-billing-library-version-upgrade/release-notes-detail-5x-7x.md`
  — full 5.0.0–7.1.1 detail and replacement paths for alternative
  billing, external offers and pending purchases. Open with `muse.read`
  when a stepped migration crosses 5.x–7.x.
- `~/workspace/custom-skills/play-billing-library-version-upgrade/release-notes-detail-1x-4x.md`
  — 1.0–4.1.0 history, the still-live 2.0 acknowledge/pending rules in
  full, and what each legacy API was replaced by. Open with `muse.read`
  only when the effective baseline is 4.x or earlier.
