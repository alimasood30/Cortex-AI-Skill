# Gameplay Shorts from a Long Stream

## Lock the brief before you render

- Confirm the source link, the scene timestamps, the target length and the vertical format before you render anything.

- Confirm the audience and the upload timezone before you choose a slot, then state the slot in both the audience timezone and the user timezone.

- Confirm the budget and the free limit before you start, then stop when the free limit ends and use no paid allowance without approval.

- Confirm the commentary voice, person and pacing before you render.

- Confirm whether profanity stays or gets cleaned before you render, and ask the user to decide when the choice affects more than one clip.

## Cut and finish the clip

- When a source download returns storyboards only or a forbidden response from one client, try another maintained client option before giving up, then verify the downloaded file has real video and audio at a usable resolution. Client behaviour changes often, so treat any one client that worked once as a fallback to test, not a guarantee.

- Cut gameplay only, with no intro, hook text or end card unless the user asks for one.

- Crop to vertical 9:16 at 1080x1920, then check that the full subtitles stay visible after the crop.

- Remove the streamer facecam, then check every corner for a leftover blur patch or cropped caption.

- Add large bold subtitles in the language the user chose, and keep the game dialogue clear under any music.

- Add light royalty free music only when the user wants it, and keep it low enough that dialogue stays clear.

## Write commentary and check profanity in every layer

- Write commentary in the first person as if you are playing, not as if you are watching someone else play, when the user chose that voice.

- Keep each commentary line short and excited or curious, then leave a gap before the next line so the game sound can breathe.

- Never copy or clone another streamer voice, and offer a short voice note from the user as the alternative when they want that exact sound.

- Check profanity in the subtitles, the in-game captions and the audio together before you ask the user to decide.

- Plan cleaning for all three layers at once when the user chooses a clean clip, because cleaning subtitles alone leaves the clip unclean.

- Keep the same profanity choice across every clip in one set, and flag any earlier clip that already uses the other choice.

## Package the upload and warn about reuse

- Name the final file distinctly, list any rejected versions by name, and tell the user which file not to use.

- Prepare one title, one thumbnail idea and the hashtags for the exact clip, then show them with the file and the scheduled time for approval.

- Use vidIQ research to check titles, trends and keywords when the user wants SEO help, and promise no view count or viral result.

- Warn that clipping another streamer's long video is reused content and can draw a copyright claim or a monetization rejection, and say that added commentary and editing help but do not guarantee monetization.

- Never ask for a password in chat, ask only for the email address when a sign in is needed, and use secure sign in for any upload you handle.

- Upload or schedule only the exact file, title, hashtags and time the user approved, then return the live link or the scheduled time with its timezone.

- Re-read the caption and hashtag field in the upload form itself just before you post, especially after the browser was handed back or after the user added hashtags, and do not post until the field shows the exact approved set.

- Open the live link after a post goes live and check the caption and hashtags against the approved set before you tell the user the upload is done, because a TikTok caption cannot be edited after publishing.

- Tell the user the only fix for a live caption that is missing approved hashtags is delete and re-upload, then do that only with their approval.

## Report early reads without claiming a cause

- Report views, likes, comments and subscribers with the age of the post, then compare them only with benchmarks read at about the same age.

- Name every variable that changed together in the set you are reporting, such as clip length, posting slot and source or licence, before you offer any explanation for the numbers.

- Call an explanation a hypothesis while more than one variable changed or the set is still incomplete, and do not present one variable, such as format or licence, as the proven reason the numbers moved.

- Say plainly that an early read can still grow, and reserve the verdict for the full set or the decision point the user set.

## Available connectors

- [Postiz](/opt/hatch/connectors/postiz/CONNECTOR.md) for turning a long video into short captioned clips and for drafting and scheduling posts.

- [vidIQ](/opt/hatch/connectors/vidiq_mcp/CONNECTOR.md) for YouTube research, titles, thumbnails and scripts.

- [Runway](/opt/hatch/connectors/runway_mcp/CONNECTOR.md) for generating and editing video, music, sound effects and speech.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube Studio](https://studio.youtube.com/) for uploading and scheduling videos. Carry the exact approved text, media files and publication time into `browser.browse`, then verify the live link or the scheduled time.

## Alternatives for better results

- Pick the next scene from the account's own analytics or vidIQ trends rather than from a generic best time list.

- Change one thing at a time across clips, such as the opening line, the format or the posting time, so the results show what made the difference.
