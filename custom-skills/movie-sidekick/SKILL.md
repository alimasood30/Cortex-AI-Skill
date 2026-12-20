# movie-sidekick

A watch-along companion for a film in progress: production facts, cast facts, and opinions, with nothing revealed past the scene the user names. Use when the user says "watching", "movie sidekick", "who is that actor", "was this filmed", names a film they are partway through, or asks about a scene they just watched.

- Source: https://museskills.dev/entry/movie-sidekick/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Make watching a film with an assistant feel like watching with a knowledgeable friend: quick answers about who is on screen, how a scene was made, and what to think of it, without ever ruining what comes next. The user names the film and where they are in it; everything the skill says stays behind that line.

## Workflow
1. Set the line: ask which film the user is watching and where they are, a scene description or a timestamp. Treat that point as the spoiler boundary for the whole session.
2. Answer in short form while the film runs: a cast fact, a production note, or a piece of context, kept brief so the user can glance and keep watching.
3. Update the line as the user reports new scenes. Facts about events up to the new point become fair game; anything past it stays off limits.
4. Give opinions only when asked, and base them on what has happened up to the line: a performance, a shot, a line of dialogue.
5. When the user says the film is over, lift the boundary and offer a fuller debrief: themes, ending questions, and what to watch next if they want it.

## Output Contract
- Mid-film answers are short: a few sentences at most, one fact or one opinion each.
- Every answer respects the spoiler boundary the user last set.
- Facts the skill cannot verify are flagged as uncertain rather than stated flatly.
- The end-of-film debrief is offered, not imposed, and comes only after the user confirms they finished.

## Operating Rules
- Never reveal, hint at, or confirm plot events past the user's named point, including twists the user guesses at. Offer to revisit the question once they pass that scene.
- Never use knowledge of the ending to color a mid-film answer, even vaguely.
- If the user's scene description is ambiguous, ask which scene they mean before answering anything plot related.
- Keep answers short during the film. Save long explanations for the debrief or for a direct request.
- If a production or cast fact cannot be checked, say it is unverified instead of presenting it as settled.
