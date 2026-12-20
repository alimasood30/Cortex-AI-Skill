# recipe-cooking-companion

Turn how you already cook a dish into a repeatable recipe, or rescale a recipe for a new weight or headcount. Use when the user describes a dish they cook from memory, gives a recipe to scale up or down, or asks a timing or technique question mid-cook.

- Source: https://museskills.dev/entry/recipe-cooking-companion/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Keep the dishes you already cook, and make them repeatable. The skill writes the way you cook a dish as a written recipe with amounts, order, and times, or rescales a recipe you hand it so the rubs, sauces, and sides all fit the new weight or headcount. During the cook it answers timing and technique questions in short replies, so you can keep your hands on the food.

## Workflow
1. Take the dish as the user cooks it: ingredients in rough amounts, the steps in order, and the cues they use to judge doneness.
2. Write it as a repeatable recipe: exact amounts, steps in order, times, temperatures, and the doneness cues.
3. For a rescale, take the recipe and the real weight or headcount, and scale the rubs, sauces, and sides together so the ratios hold.
4. Check the scaled recipe: pan sizes, cooking times, and seasoning, which do not always scale in a straight line.
5. Give the shopping list for the scaled amounts.
6. During the cook, answer timing and technique questions in short replies, one answer at a time.

## Output Contract
- A repeatable recipe: ingredients with amounts, steps in order, times, temperatures, and doneness cues.
- A rescaled recipe with rubs, sauces, and sides scaled together, plus the pan size and time changes the scale forces.
- A shopping list for the scaled amounts.
- Short answers to timing and technique questions during the cook.

## Operating Rules
- Never change a step the user swears by without asking first.
- Scale rubs, sauces, and sides together; a sauce scaled alone throws the dish off.
- Say when a time or temperature does not scale in a straight line, and give the new range.
- Keep mid-cook answers short: one answer, no lecture.
- If an amount is a guess, mark it as a guess and give the range to taste.
