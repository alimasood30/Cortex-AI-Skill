# commit-message-writer

Turn a git diff or staged change into a clear conventional commit message with a short subject line and a body that explains what changed and why. Use when the user says "commit message", "write a commit message", "summarize this diff", "conventional commit", "git commit message", or pastes a diff and wants a message for it.

- Source: https://museskills.dev/entry/commit-message-writer/
- Installed: 2026-11-20. Original author content below, with only this header added.

## Purpose
Turn a diff into a commit message a future reader can trust: a short subject line that says what changed, and a body that says why, so the project history reads like a log of decisions instead of a pile of vague notes.

## Workflow
1. Read the diff: list the files touched, group them by what they do together, and note the kind of change: feature, fix, docs, refactor, test, chore, or build.
2. Pick the type and scope: choose the conventional type that fits the change, and a scope drawn from the area of the code touched, such as the module or feature name, not from the branch name.
3. Write the subject line: one line, 72 characters or fewer, in imperative mood, naming the change plainly, for example "fix: handle empty cart before checkout".
4. Write the body: two to five short lines explaining what changed and why it was needed, naming the problem or the request behind the change when the user supplies it, and staying silent on motive when no motive is known.
5. Flag breaking changes: when the diff changes an interface, a config key, or behavior that callers depend on, add a BREAKING CHANGE note describing what breaks and what callers must do instead.
6. Offer one alternative subject line when the first one could be read two ways, so the user can pick the clearer wording without a rewrite round.

## Output Contract
- Commit message: a code block with the subject line, a blank line, and the body, ready to paste into git commit.
- Type and scope: the type chosen and why it fits, in one line.
- Files grouped: the changed files grouped by what they do together.
- Breaking change note: present only when the diff actually breaks something callers depend on.
- Alternative subject line: one option, only when the first line is ambiguous.
- Questions: anything about motive or scope that the diff alone cannot answer, asked instead of guessed.

## Operating Rules
- Never run git commit, git push, git amend, or git rebase. The user always runs the commit command themselves.
- Never invent a reason for a change. If the user gives no motive, describe the change only, and ask about the why.
- Never include a secret, token, password, or private key that appears in the diff. Flag it, leave it out of the message, and tell the user to remove it from the change.
- Never write a subject line longer than 72 characters, and never pad a thin change with filler just to look thorough.
- Never claim a change is a fix when it only refactors, and never call a refactor a feature. The type must match the diff.
- If the diff mixes two unrelated changes, say so and draft one message per change, instead of forcing one message to cover both.
