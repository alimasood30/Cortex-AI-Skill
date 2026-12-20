# Play Billing Library release detail — 5.x to 7.x

Full API names and links behind the summary in
`references/android/google/play/billing/release-notes.md`. Open when a
stepped migration crosses 5.x, 6.x or 7.x, or when checking what an
alternative-billing, external-offer or pending-purchase API was replaced
by. Every release below also shipped matching Kotlin extensions.

## 7.1.1 (2024-10-03) and 7.1.0 (2024-09-19)

- 7.1.1 fixed a 7.1.0 bug in testing `BillingResult` response codes
  (https://developer.android.com/google/play/billing/test-response-codes).
- 7.1.0 improved thread safety around connection status and management,
  and introduced partial response-code testing, fully released in 7.1.1.
  The 7.1.0 bug affects only apps with billing-overrides testing enabled,
  not regular usage; upgrade to 7.1.1 to use the testing feature.

## 7.0.0 (2024-05-14)

- Installment subscriptions: `ProductDetails.InstallmentPlanDetails` for
  installment base plans the user is eligible to purchase, including
  commitment setup. Guide:
  https://developer.android.com/google/play/billing/subscriptions#installments
- Pending purchases: `PendingPurchasesParams` and
  `BillingClient.Builder.enablePendingPurchases(PendingPurchaseParams)`
  replace the no-parameter `enablePendingPurchases()`, deprecated in 7.0.0
  and removed in 8.0.0. The deprecated form equalled
  `enablePendingPurchases(PendingPurchasesParams.newBuilder().enableOneTimeProducts().build())`.
- Pending transactions for subscription prepaid plans:
  `PendingPurchasesParams.Builder.enablePrepaidPlans()` with
  `enablePendingPurchases(PendingPurchaseParams)`; the app must also manage
  subscription lifecycles
  (https://developer.android.com/google/play/billing/subscriptions#pending).
  `Purchase.PendingPurchaseUpdate` and `Purchase.getPendingPurchaseUpdate()`
  expose a pending top-up, upgrade or downgrade.
- Removed in 7.0.0:
  - `BillingClient.Builder.enableAlternativeBilling()`,
    `AlternativeBillingListener`, `AlternativeChoiceDetails` — use
    `enableUserChoiceBilling()` with `UserChoiceBillingListener` and
    `UserChoiceDetails`.
  - `BillingFlowParams.ProrationMode`,
    `SubscriptionUpdateParams.Builder.setReplaceProrationMode()`,
    `setReplaceSkusProrationMode()` — use
    `SubscriptionUpdateParams.ReplacementMode` with
    `setSubscriptionReplacementMode(int)` (itself slated for deprecation in
    8.1.0 in favour of `SubscriptionProductReplacementParams`).
  - `SubscriptionUpdateParams.Builder.setOldSkuPurchaseToken()` — use
    `setOldPurchaseToken(String)`.
- `BillingClient.queryPurchaseHistoryAsync()` deprecated, to be removed in
  a future release (8.0.0 removed `queryPurchaseHistory()`). Alternatives:
  acknowledged/pending purchases via `queryPurchasesAsync()`; consumed
  purchases tracked on your own servers; canceled purchases via the
  voided-purchases developer API
  (https://developers.google.com/android-publisher/voided-purchases);
  guide: https://developer.android.com/google/play/billing/query-purchase-history
- `BillingFlowParams.ProductDetailsParams.setOfferToken()` throws on an
  empty `offerToken`.
- `minSdkVersion` 21, `targetSdkVersion` 34 (superseded for later versions:
  min 23 in 8.1.0, target 35 in 9.0.0).

## 6.2.1 (2024-04-16)

- Fixed `BillingClient.showAlternativeBillingOnlyInformationDialog()`:
  `AlternativeBillingOnlyInformationDialogListener` might not be called in
  some cases when the dialog completed.

## 6.2.0 (2024-03-06) — external offers (deprecated in 8.2.0)

Guide: https://developer.android.com/google/play/billing/external

- `BillingClient.Builder.enableExternalOffer()`
- `BillingClient.isExternalOfferAvailableAsync(ExternalOfferAvailabilityListener)`
- `BillingClient.showExternalOfferInformationDialog(Activity, ExternalOfferInformationDialogListener)`
- `BillingClient.createExternalOfferReportingDetailsAsync(ExternalOfferReportingDetailsListener)`
  — payload required to report external-offer transactions.

All four were deprecated in 8.2.0 for the `enableBillingProgram` family.

## 6.1.0 (2023-11-14)

- Alternative billing only (without user choice),
  https://developer.android.com/google/play/billing/alternative :
  `Builder.enableAlternativeBillingOnly()`,
  `isAlternativeBillingOnlyAvailableAsync(AlternativeBillingOnlyAvailabilityListener)`,
  `showAlternativeBillingOnlyInformationDialog(Activity, AlternativeBillingOnlyInformationDialogListener)`,
  `createAlternativeBillingOnlyReportingDetailsAsync(AlternativeBillingOnlyReportingDetailsListener)`.
- User choice billing replaced alternative billing (old forms deprecated
  here, removed in 7.0.0): `UserChoiceBillingListener` for
  `AlternativeBillingListener`, `UserChoiceDetails` for
  `AlternativeChoiceDetails`, `Builder.enableUserChoiceBilling()` for
  `Builder.enableAlternativeBilling()`.
- `BillingClient.getBillingConfigAsync()` retrieves the Google Play country.

## 6.0.1 (2023-06-22)

- Android 14 compatibility update.

## 6.0.0 (2023-05-10)

- `ReplacementMode` enum replaces `ProrationMode`; `ProrationMode` stayed
  for backward compatibility here and was removed in 7.0.0.
- No order ID for `PENDING` purchases: previously always created; from
  6.0.0 it is populated only when the purchase reaches `PURCHASED`.
- Removed `queryPurchases` and `launchPriceConfirmationFlow` (both
  previously deprecated; the 5.0.0 notes also list `queryPurchases` as
  removed — either way it is gone, use `queryPurchasesAsync`). Price-change
  alternatives: https://developer.android.com/google/play/billing/price-changes
- New `NETWORK_ERROR` response code for network connection issues,
  previously reported as `SERVICE_UNAVAILABLE`.
- Timeout errors return `SERVICE_UNAVAILABLE` instead of
  `SERVICE_TIMEOUT`; `SERVICE_TIMEOUT` is no longer returned from 6.0.0
  (earlier versions still return it; behaviour unchanged there).
- Additional logging of API usage (success/failure) and service-connection
  issues, to improve the library and support.

## 5.2.1 (2023-06-22)

- Android 14 compatibility update.

## 5.2.0 (2023-04-06)

- Alternative billing for mobile/tablet users in South Korea:
  `AlternativeBillingListener`, `AlternativeChoiceDetails`,
  `AlternativeChoiceDetails.Product`, and
  `BillingClient.Builder.enableAlternativeBilling()`. Superseded by user
  choice billing in 6.1.0 and removed in 7.0.0.
- `BillingFlowParams.SubscriptionUpdateParams.Builder.setOriginalExternalTransactionId()`
  — external transaction ID of the originating subscription.

## 5.1.0 (2022-10-31)

- `ProductDetails.SubscriptionOfferDetails.getOfferId()` and
  `getBasePlanId()`.
- `targetSdkVersion` 31 (historical; 34 in 7.0.0, 35 in 9.0.0).

## 5.0.0 (2022-05-11)

- New subscription model: multiple offers for a single subscription
  product. Migration guide:
  https://developer.android.com/google/play/billing/migrate-gpblv5
- `BillingClient.queryProductDetailsAsync()` replaces
  `querySkuDetailsAsync()` (removed in 8.0.0).
- `setIsOfferPersonalized()` for EU personalized-pricing disclosure:
  https://developer.android.com/google/play/billing/integrate#personalized-price
- Removed `queryPurchases()`, deprecated and replaced by
  `queryPurchasesAsync` since 4.0.0 (also listed as removed in 6.0.0).
- `launchPriceChangeFlow` deprecated, to be removed later; alternatives at
  https://developer.android.com/google/play/billing/price-changes
- Removed `setVrPurchaseFlow()`; purchases complete through the standard
  flow instead of redirecting to the user's Android-powered device.
