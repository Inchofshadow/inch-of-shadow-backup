# Who gets told what (draft 1, 2026-12-09, ⚙️ System 114)

**Status: DRAFT. Not in force.** Written by Fable. It counts as ready only after the Opus read and Amir's yes.

## The idea

- When something happens that other chats need, the chat where it happened tells them in the same turn.
- Which chats: the table below decides, not a guess.
- Every update is also written into one shared file, so a chat that was closed finds it when it starts.

## The table

| # | When this happens | Tell these chats | Also written in |
|---|---|---|---|
| 1 | Something goes live in public: reel, trial reel, post, story, video, track, mix | 🎬 Socials · that platform's chat (Instagram, SoundCloud, YouTube or Bandcamp) · the release's main chat, when it belongs to a release · the chat that built the file | Instagram posts: `plans/ig-content-performance-log.md` (rule we already have) |
| 2 | A release step happens: submitted, approved, pre-order live, links live, date set or moved | 🎵 Release · 🎬 Socials · 🎧 Booking | Release Manager checklist, same turn (rule we already have: "Sync RM") |
| 3 | A file other chats use becomes final or is replaced: cover, video, banner, press photo, approved text | the chat that uploads or posts it · the parent chat of its area | the file path goes into the update line |
| 4 | A person answers (DJ, venue, label, curator, press) in a chat that does not own that contact | 🎧 Booking for DJs and venues · 🎵 Release for labels, curators and press | nothing extra |
| 5 | A ticket changes: done, new, blocked, other bucket | ⚙️ System | "Ticket updates" in the sender's handover (rule we already have) |
| 6 | A shared tool or account breaks or hits a limit: his Chrome, a token, an API cap, Release Manager | ⚙️ System · the chats that use that tool | nothing extra |

Example, row 1: trial reel E for Half the Night is posted. Told: 🎬 Socials, 🎬 Instagram, 🎵 Half the Night EP, the chat that built the video.

## The rules

1. **Same turn, one short message per chat.** It says: what happened, when, where (link or file path), and what it means for the receiver (for example "do not re-render this file").
2. **Check before "cannot reach".** Run the live chat list first. A chat counts as not reached only when it is not in that list and not in the sender's family.
3. **Always write it down too.** One line in a new shared file, `plans/handovers/UPDATES.md`, newest on top: date and time, what happened, who was told, who was not reached. Every chat reads the newest lines of this file when it starts. This is what covers a closed chat.
4. **A message is news, not permission.** It is never Amir's approval. The receiver checks the fact in the files before acting on it.
5. **What Amir sees.** The sender shows one line: "📨 Told: Socials, Instagram, Half the Night EP". The receivers say nothing to him about it; they update their own files.
6. **Not in the table, not sent.** Other news stays in its own chat. New rows are added only through the ⚙️ System chat.

## How it fits the rules we already have

- **"No relaying side-chat updates"** stays as it is. That rule is about Amir reading the same news twice. This rule is chat to chat. Rule 5 above keeps the receivers silent to him, so nothing shows up twice.
- **"Always surface in the main chat"** (the nine things) stays as it is.
- **Only ⚙️ System writes tickets.json** stays as it is (row 5).
- **Text in his voice** is never sent around for use; it is approved by him in the main chat first (hard rule 13).

## Where it would live

- The table and the six rules: a new section "Who gets told what" in `plans/AREAS.md` (it already holds the rules for chats and handovers).
- One pointer line in the project instructions (`CLAUDE.md`, "Where things live").
- One memory line pointing to it.
- A new, empty `plans/handovers/UPDATES.md`.

## Limits to know

Reported by the ⬆ UPLOADS Half the Night trial reels chat on 2026-12-08, not re-tested here:

- A message waits in the receiver's inbox until that chat's next turn. In a chat with a different permission mode it waits for Amir's approval there. Delivered does not mean read.
- A closed chat outside the sender's family cannot be messaged. Only the shared file reaches it.

Not measured:

- Cost. Each message wakes a chat for a short turn. Row 1 is about four messages per post.
- Whether the tickets page script reads a file placed directly in `plans/handovers/`. Check before the file is created.

## Two picks (defaults taken in this draft)

1. **Where the update is written.** Taken: one shared file, `UPDATES.md`, because a closed chat reads its own area's files, not the sender's. Other way: only the sender's handover (what the UPLOADS chat proposed); simpler, but a closed chat in another area never sees it.
2. **The rows.** Taken: the six above. Rows 4 and 6 are my additions; the UPLOADS chat proposed only the idea of row 1.
