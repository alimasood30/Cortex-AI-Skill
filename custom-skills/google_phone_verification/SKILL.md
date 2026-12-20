# Google Phone Verification

## Prepare the sign in before you ask for a code

- Close extra browser tabs and stale sign in banners before you start, then keep the one sign in window open until the sign in finishes.

- Tell the user which account and which service you are signing in to, then ask only for the email address when a sign in is needed.

- Plan a re-sign in ahead of a scheduled upload when the Google app is in Testing mode, because that sign in expires after 7 days.

## Match instructions to the challenge actually shown

- Do not tell the user to tap Yes and a matching number, enter a code or use any other specific step until the sign in page actually shows that challenge, because Google may show a password page or another method instead.

- Say that sign in is starting and that the exact step will follow what Google shows when the challenge is not visible yet, rather than predicting the prompt.

- Stop repeating the same automated sign in advance after it fails, and offer the live browser for takeover or the secure entry card instead, explaining that a password goes only in that browser or card and never in chat.

- Resume the original authorization, upload or scheduling step after the user hands the browser back, without asking them to approve the same unchanged work again.

## Use the phone generated code correctly

- Wait until the sign in prompt asks for a code, then ask the user to open the code on their phone at Settings, Google, Manage your Google Account, Security, Security code.

- Ask the user to enter the code directly in the sign in prompt on their phone or browser when that is possible, rather than sending it in chat.

- Read the number of digits the prompt asks for and count the code before you enter it, then enter the exact digits with no spaces.

- Never assume the code has 6 digits or 8 digits, because the prompt and the code can differ and a wrong length wastes the attempt.

- Enter a fresh code at once, because a code expires in seconds.

- Request a fresh code when the first code expires or the tab closes, then enter the new code without reusing the old one.

- Do not switch apps in the middle of entering a code, because switching can close the sign in tab.

## Fall back in order when a code fails

- Use the phone prompt on the signed in phone when the sign in offers it and the phone is nearby.

- Use SMS to the recovery number only when the sign in offers it and the phone generated code did not arrive.

- Do not retry a passkey when the browser runs in the cloud and is not physically near the phone, because that passkey attempt fails for lack of proximity.

- Stop after one failed method and move to the next offered method, rather than repeating the same failed method.

## Confirm the sign in before you continue

- Check the signed in account name and the channel or profile handle after the sign in succeeds, then state them before you upload or schedule anything.

- Record which method worked for that service, so the next sign in starts with the method that worked.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Start the sign in from the phone itself when the browser tab keeps closing on app switches, then continue the upload or scheduling step in the browser.

- Ask the user to keep the phone unlocked and the code screen open until the sign in confirms, rather than asking for a code early and holding it while you prepare other steps.
