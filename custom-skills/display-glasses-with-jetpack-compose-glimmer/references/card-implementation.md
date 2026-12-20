# Glimmer Card — implementation internals

Private internals of `Card.kt` (`androidx.xr.glimmer`, Copyright 2025 The Android Open Source Project, Apache License 2.0). Open this only when recreating, debugging layout/focus behavior of, or matching the exact internals of a Glimmer card; for using the components, `card-source.md` is enough.

## Wiring per overload

- Non-clickable `Card`, `ImageCard`, `LeadingImageCard`, `TrailingImageCard`: `internalInteractionSource = interactionSource ?: remember { MutableInteractionSource() }`, then `modifier.surface(shape, color, contentColor, interactionSource = internalInteractionSource).focusable(enabled = focusable, interactionSource = internalInteractionSource)`.
- Clickable overloads: same internal source, then `.surface(...).clickable(interactionSource = internalInteractionSource, onClick = onClick)`.
- `ActionCard`: `modifier.surface(shape, color, contentColor)` only — no interaction source, focus, or click on the card; the embedded `action` takes focus.
- `Card`/`ActionCard`/`ImageCard` delegate to `CardImpl` (with `image = null` except `ImageCard`, `action = null` except `ActionCard`). `LeadingImageCard`/`TrailingImageCard` delegate to `SmallImageCardImpl(isLeading = true/false)`.

## CardImpl

`Column(modifier.defaultMinSize(minHeight = MinimumHeight).padding(contentPadding), verticalArrangement = CardVerticalArrangement, horizontalAlignment = CenterHorizontally)` containing:

- Inner `Column(Modifier.fillMaxWidth(), CenterHorizontally)`:
  - Optional image: `Box(Modifier.constrainHeightToAspectRatio(HeaderImageMaximumAspectRatio).clip(ImageShape), contentAlignment = Center)`.
  - `Row(Modifier.fillMaxWidth().padding(innerPadding), verticalAlignment = CenterVertically)` where `innerPadding = GlimmerTheme.componentSpacingValues.small`:
    - Leading icon (if present): `Box(Modifier.align(Top).padding(end = iconSpacing), TopStart)` with `LocalIconSize provides GlimmerTheme.iconSizes.large`; `iconSpacing = componentSpacingValues.medium`.
    - Text `Column(Modifier.weight(1f), Arrangement.spacedBy(TextVerticalSpacing))`: title in `typography.bodyMedium`, subtitle in `typography.caption`, content in `typography.bodySmall`, each via `LocalTextStyle provides …`.
    - Trailing icon (if present): `Box(Modifier.align(Top).padding(start = iconSpacing), TopEnd)`, also `iconSizes.large`.
- Optional action: `Box(Modifier.fillMaxWidth(), propagateMinConstraints = true)`. Source comment: `b/436852852` — in a list the button won't be focused until it crosses the focus line.

## SmallImageCardImpl (Leading/Trailing)

`Row(modifier.defaultMinSize(minHeight = MinimumHeight).fillMaxWidth().padding(contentPadding), verticalAlignment = CenterVertically)`:

- Image `Box(Modifier.align(Top).weight(ImageWidthFraction).clip(ImageShape), TopStart)`, first if leading, last if trailing.
- Text `Column(Modifier.weight(1f - ImageWidthFraction).padding(start, end), Arrangement.spacedBy(TextVerticalSpacing))` where leading uses `start = imageSpacing` (`componentSpacingValues.medium`), `end = innerPadding` (`small`), and trailing swaps them. Same typography as `CardImpl`: title `bodyMedium`, subtitle `caption`, content `bodySmall`.

## CardVerticalArrangement

Custom `Arrangement.Vertical`: no children → nothing; one child → centered vertically in the card; two children (body + action) → body centered in `totalSize - actionHeight`, action pinned at `totalSize - actionHeight` (bottom edge).

## constrainHeightToAspectRatio(widthToHeightRatio)

Private `Modifier` extension; `require(widthToHeightRatio > 0)`. Constrains height only, from width (unlike `aspectRatio`, content may be smaller, and width is never derived from height). Unbounded width → measure with incoming constraints and place at (0, 0). Otherwise `height = (maxWidth / ratio).roundToInt().coerceAtMost(maxHeight)`, measure with `minHeight = 0`, `maxHeight = height`, then layout height is `placeable.height.coerceIn(constraints.minHeight, constraints.maxHeight)` with the content centered vertically in it.

## Constants

```kotlin
private val MinimumHeight = 80.dp
private val TextVerticalSpacing = 3.dp
private val ImageShape = RoundedCornerShape(24.dp)
private const val HeaderImageMaximumAspectRatio = 1.6f
private const val ImageWidthFraction = 0.3f
```

## Imports in Card.kt

`androidx.compose.foundation.{clickable, focusable}`, `foundation.interaction.MutableInteractionSource`, `foundation.layout.{Arrangement, Box, Column, PaddingValues, Row, defaultMinSize, fillMaxWidth, height, padding}`, `foundation.shape.RoundedCornerShape`, `runtime.{Composable, CompositionLocalProvider, remember}`, `ui.{Alignment, Alignment.Companion.CenterVertically, Modifier}`, `ui.draw.clip`, `ui.graphics.{Color, Shape}`, `ui.layout.layout`, `ui.unit.{Density, dp}`, `kotlin.math.roundToInt`.
