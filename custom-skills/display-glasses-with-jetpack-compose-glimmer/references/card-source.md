# Glimmer Card components (`Card.kt`)

API reference for `Card.kt` in `androidx.xr.glimmer` (Copyright 2025 The Android Open Source Project, Apache License 2.0). All components and defaults objects below are `public` and `@Composable` where shown. When creating a Glimmer card, use the signatures and rules here; private layout internals are in the detail file below.

A card groups related information into a single digestible unit, from a simple text blurb to a complex summary. It fills the maximum width available by default, and its `content` is recommended to be limited to 10 lines of text. Cards can also be combined with a `TitleChip` (see the `TitleChip` documentation/samples for that combination).

## Choosing a variant

- `Card` — text content, optional `title`, `subtitle`, `leadingIcon`, `trailingIcon`. Non-clickable overload is focusable by default; clickable overload takes `onClick`.
- `ActionCard` — one primary `action` (should be a `Button`) inside the card along its bottom edge, filling the card width. The card itself is not focusable; the action takes focus. For more than one action, combine an unfocusable `Card(focusable = false)` with a `ButtonGroup` instead.
- `ImageCard` — primary `image` at the top, text below it; focusable or clickable overloads, with icon slots.
- `LeadingImageCard` / `TrailingImageCard` — `image` before/after the text, allocated 30% of the card width; `title`/`subtitle`/`content` only, no icon slots; focusable or clickable overloads.

In every variant, `title` sits above `subtitle`, which sits above `content` (in `ImageCard`, all three sit below `image`). Setting `focusable = false` on a non-clickable overload removes it from focus and focus navigation, e.g. when a `ButtonGroup` handles focus instead.

## Shared parameters

All parameters below appear in every overload unless a signature shows otherwise:

- `modifier: Modifier = Modifier` — applied to the card; for `ActionCard`, to the outer layout containing the card and action.
- `title`, `subtitle`: `@Composable (() -> Unit)? = null`
- `leadingIcon`, `trailingIcon`: `@Composable (() -> Unit)? = null` — placed before/after the content; typically an `Icon`, tinted with `contentColor` by default. Absent from `LeadingImageCard`/`TrailingImageCard`.
- `shape: Shape` — clips the card and draws its background and border.
- `color: Color` — background color.
- `contentColor: Color` — color for `content`, `title`, `subtitle`, and icons where present.
- `contentPadding: PaddingValues` — outermost padding only; additional padding is applied inside around the content/text/icons (and image).
- `interactionSource: MutableInteractionSource? = null` — optional hoisted source for observing/emitting interactions and previewing states; interactions still happen internally when `null`. Absent from `ActionCard`.
- `content: @Composable () -> Unit` — main body, last parameter.

Defaults for `shape`/`color`/`contentColor`/`contentPadding` come from the variant's defaults object: `CardDefaults`, `ActionCardDefaults`, `ImageCardDefaults`, `LeadingImageCardDefaults`, or `TrailingImageCardDefaults` (see Defaults).

## Signatures

Parameter order matters for positional calls; defaults are the variant's defaults object values.

```kotlin
// Focusable (default) or unfocusable, non-clickable
@Composable fun Card(
    modifier: Modifier = Modifier,
    focusable: Boolean = true,
    title: @Composable (() -> Unit)? = null,
    subtitle: @Composable (() -> Unit)? = null,
    leadingIcon: @Composable (() -> Unit)? = null,
    trailingIcon: @Composable (() -> Unit)? = null,
    shape: Shape = CardDefaults.shape,
    color: Color = CardDefaults.color,
    contentColor: Color = CardDefaults.contentColor(color),
    contentPadding: PaddingValues = CardDefaults.contentPadding,
    interactionSource: MutableInteractionSource? = null,
    content: @Composable () -> Unit,
)

// Focusable and clickable: same as above, but onClick first and no focusable
@Composable fun Card(
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    title, subtitle, leadingIcon, trailingIcon, // as above
    shape = CardDefaults.shape, color = CardDefaults.color,
    contentColor = CardDefaults.contentColor(color),
    contentPadding = CardDefaults.contentPadding,
    interactionSource: MutableInteractionSource? = null,
    content: @Composable () -> Unit,
)

// Single bottom action; no focusable, no interactionSource
@Composable fun ActionCard(
    action: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    title, subtitle, leadingIcon, trailingIcon, // as above
    shape = ActionCardDefaults.shape, color = ActionCardDefaults.color,
    contentColor = ActionCardDefaults.contentColor(color),
    contentPadding = ActionCardDefaults.contentPadding,
    content: @Composable () -> Unit,
)

// Header image; focusable overload, then clickable overload
@Composable fun ImageCard(
    image: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    focusable: Boolean = true,
    title, subtitle, leadingIcon, trailingIcon, // as above
    shape = ImageCardDefaults.shape, color = ImageCardDefaults.color,
    contentColor = ImageCardDefaults.contentColor(color),
    contentPadding = ImageCardDefaults.contentPadding,
    interactionSource: MutableInteractionSource? = null,
    content: @Composable () -> Unit,
)
@Composable fun ImageCard(
    onClick: () -> Unit,
    image: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    // title…content as in the focusable overload, minus focusable
)

// Side image, no icon slots; same pattern for TrailingImageCard
// with TrailingImageCardDefaults
@Composable fun LeadingImageCard(
    image: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    focusable: Boolean = true,
    title: @Composable (() -> Unit)? = null,
    subtitle: @Composable (() -> Unit)? = null,
    shape = LeadingImageCardDefaults.shape,
    color = LeadingImageCardDefaults.color,
    contentColor = LeadingImageCardDefaults.contentColor(color),
    contentPadding = LeadingImageCardDefaults.contentPadding,
    interactionSource: MutableInteractionSource? = null,
    content: @Composable () -> Unit,
)
@Composable fun LeadingImageCard(
    onClick: () -> Unit,
    image: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    // title…content as above, minus focusable
)
@Composable fun TrailingImageCard(/* image, modifier, focusable, title, subtitle,
    TrailingImageCardDefaults…, interactionSource, content */)
@Composable fun TrailingImageCard(/* onClick, image, modifier, title, subtitle,
    TrailingImageCardDefaults…, interactionSource, content */)
```

`ImageCard`'s `image` should typically fill the max width, e.g. `ContentScale.FillWidth`. Images are constrained to a maximum width/height aspect ratio of 1.6 to limit vertical space, so `Modifier.fillMaxSize()` yields an image at that maximum ratio.

## Defaults

`CardDefaults` (all `@Composable`):

- `contentPadding = PaddingValues(GlimmerTheme.componentSpacingValues.medium)`
- `shape = GlimmerTheme.shapes.medium`
- `color = GlimmerTheme.colors.surface`
- `contentColor(color: Color = CardDefaults.color) = calculateContentColor(color)`

`ActionCardDefaults`, `ImageCardDefaults`, `LeadingImageCardDefaults`, and `TrailingImageCardDefaults` each delegate to `CardDefaults` for `contentPadding`, `shape`, and `color`, and their `contentColor(color = <Own>Defaults.color)` returns `CardDefaults.contentColor(color)`.

## Samples

In `androidx.xr.glimmer.samples`: `CardSample`, `CardWithTrailingIconSample`, `CardWithTitleAndSubtitleAndLeadingIconSample`, `NonFocusableCardWithButtonGroupSample`, `ClickableCardSample`, `ClickableCardWithTrailingIconSample`, `ClickableCardWithTitleAndSubtitleAndLeadingIconSample`, `ActionCardWithTitleSample`, `ImageCardSample`, `ImageCardWithTitleAndSubtitleAndLeadingIconSample`, `ClickableImageCardSample`, `ClickableImageCardWithTitleAndSubtitleAndLeadingIconSample`, `LeadingImageCardSample`, `TrailingImageCardSample`.

## Detail Files

- `~/workspace/custom-skills/display-glasses-with-jetpack-compose-glimmer/references/card-implementation.md` — private internals of `Card.kt`: surface/focus/click wiring per overload, `CardImpl` and `SmallImageCardImpl` layout, `CardVerticalArrangement`, `constrainHeightToAspectRatio`, constants, and imports. Open with `muse.read` only when recreating a card, debugging its layout/focus behavior, or matching exact internals.
