# Wear Compose M2.5 to M3 — component mappings

Short-name form of the official mapping tables for the migration guide in `references/android/training/wearables/compose/migrate-to-material3.md`. Open this when migrating a specific component or checking whether an M3 component is new. Exact API-reference links and signatures are in the detail files below — do not infer a signature from a short name here, as the two official tables do not always list identical parameter sets for the same component.

Packages: M2.5 names are in `androidx.wear.compose.material` (dialogs in its `dialog` subpackage, shown as `material.dialog.*`); M3 names are in `androidx.wear.compose.material3`. Names below omit the `androidx.wear.compose.` prefix.

## M2.5 to M3

| Material 2.5 | Material 3 |
|---|---|
| `material.dialog.Alert` | `material3.AlertDialog` |
| `material.Button` | `material3.IconButton` or `material3.TextButton` |
| `material.Card` | `material3.Card` |
| `material.TitleCard` | `material3.TitleCard` |
| `material.AppCard` | `material3.AppCard` |
| `material.Checkbox` | No M3 equivalent; migrate to `material3.CheckboxButton` or `material3.SplitCheckboxButton` |
| `material.Chip` | `material3.Button`, `material3.OutlinedButton`, `material3.FilledTonalButton`, or `material3.ChildButton` |
| `material.CompactChip` | `material3.CompactButton` |
| `material.InlineSlider` | `material3.Slider` |
| `material.LocalContentAlpha()` | Removed — not used by `Text` or `Icon` in Material 3 |
| `material.PositionIndicator` | `material3.ScrollIndicator` |
| `material.RadioButton` | No M3 equivalent; migrate to `material3.RadioButton` or `material3.SplitRadioButton` |
| `material.SwipeToRevealCard` | `material3.SwipeToReveal` |
| `material.SwipeToRevealChip` | `material3.SwipeToReveal` |
| `material.Scaffold` | `material3.AppScaffold` and `material3.ScreenScaffold` together |
| `material.SplitToggleChip` | No M3 equivalent; migrate to `material3.SplitCheckboxButton`, `material3.SplitSwitchButton`, or `material3.SplitRadioButton` |
| `material.Switch` | No M3 equivalent; migrate to `material3.SwitchButton` or `material3.SplitSwitchButton` |
| `material.ToggleButton` | `material3.IconToggleButton` or `material3.TextToggleButton` |
| `material.ToggleChip` | `material3.CheckboxButton`, `material3.RadioButton`, or `material3.SwitchButton` |
| `material.Vignette` | Removed — not included in Material 3 Expressive design for Wear OS |

## M3 components not covered above

These M3 components have an M2.5 equivalent of the same short name (`material3.X` ← `material.X`): `CircularProgressIndicator`, `curvedText`, `HorizontalPageIndicator`, `Icon`, `ListHeader`, `MaterialTheme`, `Picker`, `PickerGroup`, `scrollAway`, `Stepper`, `SwipeToDismissBox`, `Text`, `TimeText`. Two more differ in name or package: `material3.ConfirmationDialog` ← `material.dialog.Confirmation`, and `material3.Dialog` ← `material.dialog.Dialog`.

Qualifiers from the reverse table, for components already listed above:

- `material3.CheckboxButton`, `material3.RadioButton`, and `material3.SwitchButton` each correspond to `material.ToggleChip` with a checkbox, radio-button, or switch toggle control respectively.
- `material3.ChildButton` corresponds to `material.Chip` only when no background is required; `material3.FilledTonalButton` corresponds to `material.Chip` when a tonal button background is required.

New in M3, with no M2.5 equivalent: `AnimatedPage`, `AnimatedText`, `ButtonGroup`, `DatePicker`, `EdgeButton`, `FadingExpandingLabel`, `HorizontalPagerScaffold`, `LevelIndicator`, `LinearProgressIndicator`, `ListSubHeader`, `OpenOnPhoneDialog`, `SegmentedCircularProgressIndicator`, `VerticalPagerScaffold` (all `material3.*`).

## Wear Compose Foundation 1.7.1

Relevant components, all under `androidx.wear.compose.foundation`:

- `hierarchicalFocusGroup` — annotates composables to keep track of the active part of the composition and coordinate focus.
- `pager.HorizontalPager` / `pager.VerticalPager` — horizontally / vertically scrolling pagers built on Compose Foundation with Wear-specific enhancements for performance and Wear OS guidelines.
- `lazy.TransformingLazyColumn` — can be used instead of `lazy.ScalingLazyColumn` to add scroll transform effects to each item.

## Detail Files

- `~/workspace/custom-skills/wear-compose-m3/migrate-to-material3-component-mappings-m25-to-m3.md` — full official M2.5→M3 table with exact API-reference links and signatures; open with `muse.read` when migrating a specific M2.5 component and the exact signature or link matters.
- `~/workspace/custom-skills/wear-compose-m3/migrate-to-material3-component-mappings-m3-to-m25.md` — full official M3→M2.5 table with exact API-reference links and signatures; open with `muse.read` when checking an M3 component's equivalent or new-in-M3 status against the source table, or for its exact signature or link.
- `~/workspace/custom-skills/wear-compose-m3/migrate-to-material3-foundation-1-7-1.md` — Foundation 1.7.1 list with exact API-reference links and signatures; open with `muse.read` when using `hierarchicalFocusGroup`, either pager, or `TransformingLazyColumn` and the exact signature or link matters.
