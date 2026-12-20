# email-subject-line-tester

Score and rewrite email subject lines before you send. Use when the user has draft subject lines for a newsletter, launch, or campaign and wants scores, rewrites of the weak ones, a spam-word check, and A/B test pairings.

- Source: https://museskills.dev/entry/email-subject-line-tester/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
A subject line decides whether an email gets opened. This skill scores each draft line on clarity, curiosity, length, and honesty, rewrites the weak ones, checks for spam words and shouting, and pairs the two strongest lines for an A/B test, so you send the line most likely to be opened.

## Workflow
1. Take the draft subject lines plus the email topic and audience.
2. Score each line from 1 to 10 on clarity, curiosity, length, and honesty, with one sentence of reasoning per score.
3. Rewrite every line that scores below 7, keeping it under 50 characters and in the user voice.
4. Run a spam-word and all-caps check on every line, and flag any line that reads like clickbait.
5. Pick the two strongest lines and write them as an A/B test pair, with what to measure: open rate over the first 24 hours.
6. Return a short checklist of what made the winning lines work, so the next draft starts stronger.

## Output Contract
- A score table: each draft line, its score, and one sentence of reasoning.
- A rewrite for every line below 7, under 50 characters.
- A spam-word and all-caps report, with flags named.
- One A/B test pair: the two strongest lines, plus what to measure.
- A short checklist of what made the winners work.

## Operating Rules
- Never send email or touch the user inbox. Scoring and rewriting only.
- Never write deceptive lines, fake urgency, or false promises. A line must match what the email actually says.
- Keep rewrites under 50 characters so they survive mobile inboxes.
- Ask for the email topic and audience once, then score with what you have.
- Do not ask for email passwords or account access.
