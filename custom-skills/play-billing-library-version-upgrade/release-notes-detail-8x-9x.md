# Play Billing Library release detail — 8.x to 9.x

Full API names and links behind the summary in
`references/android/google/play/billing/release-notes.md`. Open when
implementing Billing Choice, external payments/offers/links, suspended or
replacement subscriptions, or checking an exact 8.x/9.x signature. Every
release below also shipped matching Kotlin extensions.

## 9.1.0 (2026-06-18) — Billing Choice

Guide: https://developer.android.com/google/play/billing/billingchoice

- `BillingClient.getBillingChoiceInfoAsync(GetBillingChoiceInfoParams, BillingChoiceInfoResponseListener)` — billing choices available to the user.
- `BillingChoiceInfo` — response details, including image URLs and loyalty information.
- `GetBillingChoiceInfoParams` — configures the request.
- `BillingChoiceInfoResponseListener` — callback.
- Kotlin extension: `BillingClient.getBillingChoiceInfo()` suspend function.
- `BillingClient.showBillingProgramInformationDialog(Activity, BillingProgramInformationDialogParams, BillingProgramInformationDialogListener)` — information dialog for a billing program, configured by `BillingProgramInformationDialogParams`.
- `BillingProgramAvailabilityDetails.BillingChoiceAvailabilityDetails` — billing-choice availability details.
- `ChoiceScreenType` (nested in `BillingChoiceAvailabilityDetails`) — type of choice screen.

## 9.0.0 (2026-05-19)

Migration guide: https://developer.android.com/google/play/billing/migrate-pbl-latest

- Blocked Play Store activity: where the Play Store app is blocked by the
  system (for example OEM-customized kids mode), the response code changed
  from `ERROR` to `BILLING_UNAVAILABLE`, and `BillingResult` carries a
  *Play Store is blocked* debug message. Requires AndroidX.core 1.9 or
  later (https://developer.android.com/jetpack/androidx/releases/core#1.9.0).
- `DeveloperProvidedBillingDetails.getLinkUri()` is now `@Nullable`,
  supporting cases where the direct link URI for external payments is
  unavailable at payment-selection stage. Handle both `null` and `""`
  before parsing or launching browser intents.
- `targetSdkVersion` updated to 35.
- In-app messaging can notify users of an upcoming opt-in price increase
  and let them confirm without leaving the app
  (https://developer.android.com/google/play/billing/subscriptions#in-app-messaging).
  The message shows starting on the first day the user can accept the
  increase, at most once every 7 days.

## 8.3.0 (2025-12-23) — external payments

Guide: https://developer.android.com/google/play/billing/externalpaymentlinks

- New classes: `BillingProgram.EXTERNAL_PAYMENTS`,
  `EnableBillingProgramParams`, `DeveloperBillingOptionParams`,
  `DeveloperProvidedBillingDetails`, `DeveloperProvidedBillingListener`.
- `BillingClient.Builder.enableBillingProgram(EnableBillingProgramParams)`
  enables external payments.
- `BillingFlowParams.Builder.enableDeveloperBillingOption(DeveloperBillingOptionParams)`
  launches the external payments flow.
- Drop-off error: if a user leaves to pay in an external app (such as an
  e-wallet) and abandons without returning, the code is now
  `BillingResponseCode.USER_CANCELED` (1) with debug message
  `BILLING_ACTIVITY_PAUSED`; previously `BillingResponseCode.ERROR` (6).

## 8.2.1 (2025-12-15)

- Bug fix in `isBillingProgramAvailableAsync` and
  `createBillingProgramReportingDetailsAsync`. Update to 8.2.1 to use
  these APIs introduced in 8.2.0 — do not rely on them on 8.2.0.

## 8.2.0 (2025-12-09) — external content links and external offers

Guides: https://developer.android.com/google/play/billing/externalcontentlinks
and https://developer.android.com/google/play/billing/external

- `BillingClient.Builder.enableBillingProgram(int)` — set up `BillingClient` for these programs.
- `BillingClient.isBillingProgramAvailableAsync(int, BillingProgramAvailabilityListener)` — user eligibility.
- `BillingClient.createBillingProgramReportingDetailsAsync(BillingProgramReportingDetailsParams, BillingProgramReportingDetailsListener)` — creates the external transaction token required for reporting.
- `BillingClient.launchExternalLink(Activity, LaunchExternalLinkParams, LaunchExternalLinkResponseListener)` — starts the external link to a digital content offer or an app download.
- External offers policy changes:
  https://support.google.com/googleplay/android-developer/answer/16505463 ;
  integration guide: https://developer.android.com/google/play/billing/external/integration
- Deprecated in 8.2.0: `BillingClient.Builder.enableExternalOffer()`,
  `isExternalOfferAvailableAsync(...)`,
  `createExternalOfferReportingDetailsAsync(...)`,
  `showExternalOfferInformationDialog(...)`. Use the
  `enableBillingProgram` family above instead.

## 8.1.0 (2025-11-06)

- Suspended subscriptions: a new parameter on
  `BillingClient.queryPurchasesAsync(QueryPurchasesParams, PurchasesResponseListener)`
  includes suspended subscriptions when querying subscriptions. Suspended
  subscriptions are still attributed to the user but not active, because
  the user paused or the renewal payment method was declined. The returned
  `Purchase` has `isSuspended() = true`; do not grant access — guide the
  user to the subscriptions center
  (https://play.google.com/store/account/subscriptions) to fix payment
  methods or pause state and re-activate.
- Subscription replacement: `BillingFlowParams.ProductDetailsParams` gained
  `setSubscriptionProductReplacementParams()`. Its
  `SubscriptionProductReplacementParams` has `setOldProductId` (the old
  product replaced by the current `ProductDetails`) and
  `setReplacementMode` (item-level; modes essentially as in
  `SubscriptionUpdateParams` with updated value mapping). New mode
  `KEEP_EXISTING` keeps the existing payment schedule unchanged for an item.
- `SubscriptionUpdateParams.setSubscriptionReplacementMode` will be
  deprecated; use `SubscriptionProductReplacementParams.setReplacementMode`.
- `minSdkVersion` updated to 23.
- Pre-order APIs for one-time products enabled:
  `ProductDetails.oneTimePurchaseOfferDetails.getPreorderDetails()`
  (https://developer.android.com/google/play/billing/one-time-product-multi-purchase-options-offers#pre-order).
- Kotlin 2.2.0 supported (https://kotlinlang.org/docs/whatsnew22.html).

## 8.0.0 (2025-06-30)

- Terminology: *in-app items* are now *one-time products*, which can have
  multiple purchase options and offers.
- `queryProductDetailsAsync()` improved: before 8.0.0, products that could
  not be fetched (not found, or no offers available to the user) were not
  returned. From 8.0.0, unfetched products are returned with a new
  product-level status code. Breaking signature change:
  `ProductDetailsResponseListener.onProductDetailsResponse(BillingResult, QueryProductDetailsResult)`.
  See https://developer.android.com/google/play/billing/integrate#process-the-result
- Automatic service reconnection:
  `BillingClient.Builder.enableAutoServiceReconnection()` opts in to the
  library reconnecting to the Play Billing Service automatically, removing
  manual `startConnection()` calls after a disconnection.
  https://developer.android.com/google/play/billing/integrate#automatic-service-reconnection
- `launchBillingFlow()` `BillingResult` sub-response codes, populated only
  in some failure cases:
  `PAYMENT_DECLINED_DUE_TO_INSUFFICIENT_FUNDS` (funds below price),
  `USER_INELIGIBLE` (offer eligibility not met),
  `NO_APPLICABLE_SUB_RESPONSE_CODE` (default).
- Removed in 8.0.0:
  - `queryPurchaseHistory()` — alternatives at
    https://developer.android.com/google/play/billing/query-purchase-history
  - `querySkuDetailsAsync()` — use `queryProductDetailsAsync()`.
  - `BillingClient.Builder.enablePendingPurchases()` (no parameters) — use
    `enablePendingPurchases(PendingPurchaseParams)`. The removed form was
    equivalent to
    `enablePendingPurchases(PendingPurchasesParams.newBuilder().enableOneTimeProducts().build())`.
  - `queryPurchasesAsync(String skuType, PurchasesResponseListener)` — use
    `queryPurchasesAsync(QueryPurchasesParams, PurchasesResponseListener)`.
