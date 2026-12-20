# Verify Live Status and Resume Blocked Work

## Check the terminal state first

- Open the actual item in its own service before you call it live, open, applyable or broken, and read the state shown there rather than a search result, an earlier summary or a remembered status.

- Check the deadline, the accepting or closed flag and the logged in visibility for a listing or posting, because a page that still loads can already refuse new applications.

- Check the scheduled, published or draft state for a queued post or upload before you warn that it will fail, and name the exact items you checked.

- State what you verified and what you could not verify, and keep an unverified status labelled as unverified instead of reporting it as fact.

- Let a registration or application form finish loading and read the banner it settles on before you offer to submit it, because a form can show fields first and a closed or fully booked notice a moment later.

## Do not close a matter the user asked to verify

- State a published eligibility gate plainly when the user appears not to meet it, and name what it blocks, such as applying or paying a fee.

- Carry out a verification step the user explicitly chose, such as asking the organiser whether a cutoff is strict or whether funding covers them, instead of deciding the answer makes the question pointless.

- Close the matter only when the user chooses to close it or the verification answer settles it, and do not make the user repeat an instruction they already gave.

## Check prerequisites before you offer the action

- Open the actual form or sending flow before you ask for approval, and list every required field, permission and account scope the final step needs.

- Collect any missing required field in the same message that asks for approval, so an approval can be acted on at once instead of starting a new round of questions.

- Verify the exact capability the last step needs before you promise to send or submit, such as send access rather than read access on a connected mailbox.

- Recheck the terminal state again right before you act on an approval that arrived hours after your check, and say plainly if it closed in between rather than implying the earlier check still holds.

## Confirm the route reaches a human

- Read the original notice and the service help page for the required channel before you send a support appeal or application by email, because replying in the thread it arrived in does not prove that inbox is monitored.

- Prefer the official form or channel the service directs you to when the email route is unconfirmed, and say plainly when you could not confirm that email reaches a human.

- Check the thread shortly after sending for an automated reply, bounce or redirect before you tell the user to wait for an answer, and distinguish sent from accepted for review in your report.

- When an automated reply redirects you to a form, correct the earlier status at once, carry the already approved text into that form, and ask only for approval of the new route rather than re-asking about unchanged content.

## Resume when the blocker clears

- Match a connection, scope grant or supplied field to the pending task that asked for it, even when the confirmation lands in a different chat from the task.

- Resume that already authorized task as soon as the blocker clears, without asking the user to approve the same unchanged content again.

- Report the resumed result, or the exact remaining step such as an approval card the current surface cannot raise, instead of only announcing that the account is now connected.

- Ask for a fresh go-ahead only when the content, recipient or scope changed since the user approved it, and name what changed.

## Separate committed work from new work

- Distinguish work the service has already accepted, such as a scheduled post, from new work that still needs a fresh sign in, upload or submission.

- Check whether an expiring credential affects the already accepted work or only the next new action before you raise an alarm about either one.

- Give the real deadline for the action that is actually affected, and say plainly when already accepted work is unaffected and nothing is urgent.

## Send one consolidated ask

- Send one message that carries the verified status, the single action needed from the user and the date it is needed by.

- Wait for the user to answer or for the state to change before you repeat a sign in, credential or approval prompt for the same pending item.

- Bundle related pending decisions into that one message instead of stacking separate prompts about the same flow.

## Correct once and stop

- Correct a wrong status claim once, in one message that names what was wrong, what is actually true and what the user does not need to do.

- Stop sending prompts for that item after the correction unless the verified state changes or the user asks for an update.

- Recheck the terminal state before any follow up, because a status that was true at the last check can close, expire or publish in between.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Schedule a single check at the moment a status can change, such as a deadline or a publish time, instead of sending repeated reminders before it.
