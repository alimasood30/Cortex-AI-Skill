# Migrate Wear Compose Material 2.5 to Material 3

[Material 3 Expressive](https://developer.android.com/design/ui/wear/guides/get-started) is the next evolution of Material Design, with updated theming, components, and personalization such as dynamic color. This guide migrates apps from Wear Compose Material 2.5 to Wear Compose Material 3.

Abbreviations: **M3** = Material 3 Expressive and its Jetpack library `androidx.wear.compose.material3`. **M2.5** = Material 2.5 and `androidx.wear.compose.material`.

## Approaches

Follow the [Compose Material migration phone guidance](https://developer.android.com/develop/ui/compose/designsystems/material2-material3):

- Do not use M2.5 and M3 in a single app long-term.
- Stop using Horologist Composables, Compose Layout, and Compose Material libraries; use the M3 components instead.
- Adopt a [phased approach](https://developer.android.com/develop/ui/compose/designsystems/material2-material3#phased-approach).

## Dependencies

M3 has a separate package and version from M2.5. Examples from this guide: M2.5 `androidx.wear.compose:compose-material:1.4.0`, M3 `androidx.wear.compose:compose-material3:1.7.1`. These literals are superseded by the skill's latest-stable-version rule; check the [Wear Compose releases page](https://developer.android.com/jetpack/androidx/releases/wear-compose) for current versions.

Wear Compose Foundation 1.7.1 introduced new components designed to work with M3, and `SwipeDismissableNavHost` from Wear Compose Navigation has an updated animation on Wear OS 6 (API level 36) or higher. When updating to M3, also update Foundation and Navigation (guide examples: `compose-foundation:1.7.1`, `compose-navigation:1.7.1`).

## Theme

Both use a `MaterialTheme` composable, but imports and parameters differ: M2.5 `androidx.wear.compose.material.MaterialTheme(colors, typography, shapes)`; M3 renames `colors` to `colorScheme` and adds `motionScheme` for transitions.

```kotlin
import androidx.wear.compose.material3.MaterialTheme

MaterialTheme(
    colorScheme = ColorScheme(),
    typography = Typography(),
    shapes = Shapes(),
    motionScheme = MotionScheme.standard(),
    content = { /* content here */ }
)
```

### Color

The M3 color system differs significantly: parameters are more numerous, renamed, and map differently to components. M2.5 `Colors` (13 colors, `androidx.wear.compose.material.Colors`) becomes M3 `ColorScheme` (29 colors, `androidx.wear.compose.material3.ColorScheme`), adding dynamic color theming and tertiary colors for more expression.

Dynamic color: if the user changes watch face colors, UI colors change to match. Use [`dynamicColorScheme(context)`](https://developer.android.com/reference/kotlin/androidx/wear/compose/material3/package-summary#dynamicColorScheme(android.content.Context)) and provide a `defaultColorScheme` (brand `ColorScheme`) as fallback when dynamic color is unavailable.

```kotlin
@Composable
fun myApp() {
    val dynamicColorScheme = dynamicColorScheme(LocalContext.current)
    MaterialTheme(colorScheme = dynamicColorScheme ?: myBrandColors) {}
}

internal val myBrandColors: ColorScheme = ColorScheme( /* Specify colors here */ )
```

### Typography

M3 typography (`androidx.wear.compose.material3.Typography`, replacing the M2.5 class of the same name) differs from M2.5, with nine new text styles, flex fonts, and `AnimatedText` which uses flex fonts. Flex fonts let designers specify type width and weight for specific sizes, customizing type scales for different weights, widths, and roundness.

M3 text styles, used by default by various M3 components:

- Display: `displayLarge`, `displayMedium`, `displaySmall`
- Title: `titleLarge`, `titleMedium`, `titleSmall`
- Label: `labelLarge`, `labelMedium`, `labelSmall`
- Body: `bodyLarge`, `bodyMedium`, `bodySmall`, `bodyExtraSmall`
- Numeral: `numeralExtraLarge`, `numeralLarge`, `numeralMedium`, `numeralSmall`, `numeralExtraSmall`
- Arc: `arcLarge`, `arcMedium`, `arcSmall`

### Shape and shape morphing

M3 shapes (`androidx.wear.compose.material3.Shapes`, replacing the M2.5 class of the same name) have more parameters, different names, and different component mapping. Sizes: extra-small, small, medium, large, extra-large. Prefer the default M3 Wear shapes, optimized for round devices; use the [phone M2-to-M3 shape mapping](https://developer.android.com/develop/ui/compose/designsystems/material2-material3#shape) as a starting point.

Shape morphing is new: shapes morph in response to interactions, on these round buttons:

- `IconButton` — `IconButtonDefaults.animatedShapes` animates on press.
- `IconToggleButton` — `IconToggleButtonDefaults.animatedShapes` on press; `variantAnimatedShapes` on press and check/uncheck.
- `TextButton` — `TextButtonDefaults.animatedShapes` on press.
- `TextToggleButton` — `TextToggleButtonDefaults.animatedShapes` on press; `variantAnimatedShapes` on press and check/uncheck.

## Components and layout

Most M2.5 components and layouts exist in M3; some M3 components are new and some have more variations. The full official mapping tables, with exact API links and signatures, are in the component-mappings detail file below; use them as the starting point, noting some components need special consideration. Key mappings:

- `dialog.Alert` → `AlertDialog`; `dialog.Confirmation` → `ConfirmationDialog`; `dialog.Dialog` → `Dialog`.
- `Button` (M2.5 round) → `IconButton` or `TextButton`; `ToggleButton` → `IconToggleButton` or `TextToggleButton`.
- `Chip` → `Button`, `OutlinedButton`, `FilledTonalButton` (when a tonal background is required), or `ChildButton` (only when no background is required); `CompactChip` → `CompactButton`.
- `Card`, `TitleCard`, `AppCard` keep their names in M3.
- No direct M3 equivalent for the standalone toggle controls; use the button forms: `Checkbox` → `CheckboxButton` or `SplitCheckboxButton`; `RadioButton` → M3 `RadioButton` or `SplitRadioButton`; `Switch` → `SwitchButton` or `SplitSwitchButton`; `ToggleChip` → `CheckboxButton`, `RadioButton`, or `SwitchButton` matching its toggle control; `SplitToggleChip` → `SplitCheckboxButton`, `SplitSwitchButton`, or `SplitRadioButton`.
- `InlineSlider` → `Slider`; `PositionIndicator` → `ScrollIndicator`; `SwipeToRevealCard` and `SwipeToRevealChip` → `SwipeToReveal`; `Scaffold` → `AppScaffold` plus `ScreenScaffold`.
- Removed with no M3 replacement: `LocalContentAlpha` (not used by M3 `Text`/`Icon`) and `Vignette` (not in Material 3 Expressive design for Wear OS).
- Same-name M3 counterparts: `CircularProgressIndicator`, `curvedText`, `HorizontalPageIndicator`, `Icon`, `ListHeader`, `MaterialTheme`, `Picker`, `PickerGroup`, `scrollAway`, `Stepper`, `SwipeToDismissBox`, `Text`, `TimeText`.
- New in M3: `AnimatedPage`, `AnimatedText`, `ButtonGroup`, `DatePicker`, `EdgeButton`, `FadingExpandingLabel`, `HorizontalPagerScaffold`, `LevelIndicator`, `LinearProgressIndicator`, `ListSubHeader`, `OpenOnPhoneDialog`, `SegmentedCircularProgressIndicator`, `VerticalPagerScaffold`.
- Relevant Foundation 1.7.1 components: `hierarchicalFocusGroup` (annotates composables to track the active part of the composition and coordinate focus), `HorizontalPager`, `VerticalPager` (Wear-enhanced pagers), and `TransformingLazyColumn` (scroll transform effects instead of `ScalingLazyColumn`).

### Buttons

M3 `Button` provides default `Text` `maxLines` and `textAlign`, overridable in the `Text` element; further button variations are in the [M3 API reference](https://developer.android.com/reference/kotlin/androidx/wear/compose/material3/package-summary).

`EdgeButton` comes in extra-small, small, medium, and large sizes, with a size-dependent default `maxLines` that can be customized. With `TransformingLazyColumn` or `ScalingLazyColumn`, pass `EdgeButton` into `ScreenScaffold`'s `edgeButton` slot so it morphs with scrolling, instead of adding it as the final list item; give it a vertical, reverse-direction `Modifier.scrollable` with `rememberOverscrollEffect()` for proper scrolling behavior. Full code is in the examples detail file.

### Scaffold and pager scaffolds

M3 replaces `Scaffold` with `AppScaffold` and `ScreenScaffold`, which lay out the screen structure and coordinate `ScrollIndicator` and `TimeText` transitions. Declare one `AppScaffold` per Activity and a `ScreenScaffold` per screen. `AppScaffold` keeps static elements such as `TimeText` visible during in-app transitions such as swipe-to-dismiss, provides the main content slot (usually a navigation component such as `SwipeDismissableNavHost`), adds a default `TimeText`, and lets you override it via the `timeText` parameter. Horologist `AppScaffold`/`ScreenScaffold` have not been migrated to M3; migrate to the M3 versions to maintain correct scrolling behavior and `TimeText`.

Migrating `HorizontalPager` with `HorizontalPageIndicator`: use `HorizontalPagerScaffold` inside `AppScaffold`. Together they lay out the pager and coordinate `HorizontalPageIndicator` and `TimeText` transitions; the indicator shows at center-end by default, and showing/hiding of `TimeText` and the indicator follows whether the pager is being paged, determined by `PagerState`. `AnimatedPage` animates a pager page with scaling and scrim based on its position. `VerticalPagerScaffold` follows the same pattern for vertical paging. Full horizontal and vertical examples are in the examples detail file.

### Placeholder

M3 provides `Modifier.placeholder`, drawn instead of content not yet loaded, and `Modifier.placeholderShimmer`, a looping shimmer while waiting for data. Removed from M2.5: `PlaceholderState.startPlaceholderAnimation`, `PlaceholderState.placeholderProgression`, `PlaceholderState.isWipeOff`, `PlaceholderDefaults.painterWithPlaceholderOverlayBackgroundBrush`, `PlaceholderDefaults.placeholderBackgroundBrush`, and `PlaceholderDefaults.placeholderChipColors`. `PlaceholderState.isShowContent` is replaced by `PlaceholderState.isVisible` (inverted boolean).

### SwipeDismissableNavHost

`SwipeDismissableNavHost` is part of `wear.compose.navigation`. Used with M3, the M3 `MaterialTheme` updates `LocalSwipeToDismissBackgroundScrimColor` and `LocalSwipeToDismissContentScrimColor`.

### TransformingLazyColumn

`TransformingLazyColumn` (`androidx.wear.compose.foundation.lazy`) adds scaling and morphing animations on list items during scrolling; migrating from `ScalingLazyColumn` is strongly recommended. Create state with `rememberTransformingLazyColumnState()`, remembered across compositions. For each list item add `Modifier.transformedHeight` using a `TransformationSpec` (`rememberTransformationSpec()` unless further customization is needed) and a `SurfaceTransformation`; use `minimumVerticalContentPadding` to verify correct top and bottom padding. Full code is in the examples detail file.

## Useful links

- Samples: [Wear OS samples on GitHub](https://github.com/android/wear-os-samples/), [Compose for Wear OS codelab](https://developer.android.com/codelabs/compose-for-wear-os#0), [Jetcaster sample](https://github.com/android/compose-samples/tree/main/Jetcaster)
- API: [Compose Material 3 API reference](https://developer.android.com/reference/kotlin/androidx/wear/compose/material3/package-summary), [Compose Material 3 samples in source code](https://cs.android.com/androidx/platform/frameworks/support/+/androidx-main:wear/compose/compose-material3/samples/src/main/java/androidx/wear/compose/material3/samples/)
- Design: [Design guidance](https://developer.android.com/design/ui/wear/guides/get-started)

## Detail Files

- `~/workspace/custom-skills/wear-compose-m3/migrate-to-material3-component-mappings.md` — full official M2.5→M3 and M3→M2.5 component mapping tables and the Foundation 1.7.1 list, with exact API-reference links and signatures; open with `muse.read` when migrating a specific component or checking whether an M3 component is new.
- `~/workspace/custom-skills/wear-compose-m3/migrate-to-material3-examples.md` — full code examples for EdgeButton in ScreenScaffold, AppScaffold/SwipeDismissableNavHost navigation, HorizontalPagerScaffold, VerticalPagerScaffold, and TransformingLazyColumn items; open with `muse.read` when implementing any of those.
