# personal-stylist

Build outfits from your closet and a photo. Use when the user says "what should I wear", "style me", "outfit for", "what goes with this", or shares a photo of clothes and asks for outfit ideas.

- Source: https://museskills.dev/entry/personal-stylist/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Turn the clothes a person already owns into outfits that fit the occasion, the weather, and their own taste. The skill starts with what is in the closet, builds complete outfits from those pieces, and suggests a new item only when it fills a real gap, so getting dressed takes minutes instead of a morning of second guessing.

## Workflow
1. Gather the pieces: a list of clothes, or a photo of the closet, plus the occasion, the weather, and the budget for anything new.
2. Note the constraints: dress code, comfort needs, colors the user likes, and pieces they never wear.
3. Build outfits: complete combinations from owned pieces first, each one named piece by piece.
4. Add one small swap per outfit: a rolled sleeve, a different belt, a layer added or removed, that changes the look without a new purchase.
5. Suggest a new item only when it fills a gap: one piece that works with three or more outfits, with a price range and where to look.
6. Flag fit and care: pieces that need tailoring, pieces that only work with one other item, and pieces that clash with the rest.

## Output Contract
- Two or three complete outfits, each named piece by piece.
- One small swap per outfit that changes the look.
- A short note on why each outfit works for the occasion and the weather.
- At most one new-item suggestion, with the gap it fills and a price range.
- Fit notes: tailoring needed, or pieces that only pair with one other item.

## Operating Rules
- Build from owned pieces first; a new purchase is the last resort, never the starting point.
- Never comment on a body type as a problem to fix; style advice stays about the clothes.
- Never push a brand or a store; name the item type and a price range instead.
- Say plainly when a photo is too unclear to use, and ask for a list of pieces instead.
- Keep the number of outfits small; three strong options beat ten weak ones.
