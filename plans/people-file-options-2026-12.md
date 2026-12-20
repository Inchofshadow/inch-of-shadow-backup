# People file + pre-draft check: options (2026-12-15, gate fixes 2026-12-16)

For ⚙️ System 116 (People file + send log) and ⚙️ System 117 (Pre-draft check script).
Options and picks only. Nothing is built, no data file was changed.
Written by Fable from the files on disk. No Chrome, no API call, no Gmail. Hypotheses are marked [H].
Source of the two lessons: `plans/strategy/htn-ep-deep-review-2026-12-15.md`, sections 6 to 10.
The figures "about 170 messages", "about 60 personal DMs" and "7 cases" are the review's. They were not re-counted here.
Second-model read: Opus, 16 Dec, "approve with fixes" (`plans/strategy/gates/2026-12-16-people-file-options.md`). Its fixes are in this file, marked "Gate".

## Amir's picks (2026-12-15, in this side chat: "Yes, all three")
- ⚙️ System 116: Option B, people file + send log in `scene_intelligence/people/`.
- This EP: (b), the personal DMs only are filled in from the logs on disk, each line marked "from the log, not checked live".
- ⚙️ System 117: Option 2, lists first, Chrome only for the thread. Option 3 (by hand) is the written fallback.
- The picks cover the choice of option. They do not start the build.
- Gate: the picks hold. The build details in sections 2 to 4 were tightened after the read.

## 1. What exists today (read only, 15 Dec)

| File | Who is in it | Sends and replies in it | Last changed |
|---|---|---|---|
| `scene_intelligence/enriched_contacts.json` | 1,336 contacts, the Scene Intelligence master | `promo_latest_status` on 76 rows (46 sent, 5 replied, 1 played, 2 rejected, 22 not sent), latest state only | 12 Dec |
| `scene_intelligence/promotion_log.json` | 2 campaigns: Farewell (72 targets) and The Deceiver (57), labels and press by email | status, send date and the full mail text per target. Nothing for Half the Night | 1 Sep |
| `scene_intelligence/dj_promo_targets.json` | 29 DJs, one status per release | Farewell and The Deceiver only. Two handles known wrong (Transgression, Carmilla Sioux: `htn-dj-promo.md`) | 10 Oct |
| `scene_intelligence/booking_targets.json` | 204 booking targets + 10 excluded: clubs, promoters, mix series, radio. Amir's own list, its contacts win | a `status` per target, no send log | 21 Oct |
| `plans/outreach-batches.json` | 148 booking cards, every card name is also in `booking_targets.json` | status per card (9 passed, 0 sent, 0 replied), drafts, prior contact notes | 1 Dec (uncommitted edits) |
| `plans/booking-people/people.json` | 65 network people (DM counts, who follows whom), 134 club people, 3 contacts from his list | none | 30 Nov |
| `scene_intelligence/contact_index.json` | read-only join of the files above, 1,343 rows (`contact_index.py`, tests exist) | none | built field 3 Nov, file 12 Dec |
| `scene_intelligence/own_lists/` | his live Instagram lists, pulled through HikerAPI. Last complete pull 11 Dec: 1,059 followers, 865 following, 49 calls | none | 14 Dec |
| `scene_intelligence/ig_personal_network.json` | 36 personal accounts (never pitch) | none | 23 Nov |
| `scene_intelligence/playlist_curator_targets.json` | 53 curators + 14 set aside | none | 15 Jun |

Where the Half the Night sends live: only in prose.
- `plans/handovers/booking/htn-dj-promo.md` (1,063 lines), `plans/htn-dj-wave-2026-12-14.md` (29 drafts: 25 Instagram, 4 SoundCloud, plus the day log), `plans/handovers/release/half-the-night-ep.md`, `plans/htn-plays-push-ig-2026-12-11.md`, `plans/sc-inbox-htn-release-2026-12-11.md`, `plans/htn-show-hosts-post-release-2026-12-11.md`, the label draft files, `plans/handovers/socials/sc-agent.md`.
- Bandcamp codes given: a log line in `htn-dj-promo.md`.

Overlap (rough match on handle or name). Gate: corrected, the first count had taken 8 email domains for handles.
- `htn-dj-promo.md` holds 51 different @handles. 35 are in the contact index, about 13 to 15 in the DJ pool, 7 in the promotion log.
- At least 9 of them also appear on the booking cards (for example `sharlese_m`, `counterterraism`, `franzscala`). So one person can sit in both the release lists and the booking lists.
- Of the 29 wave drafts: 6 names are in the DJ pool, 14 in the contact index.
- No file has one key that joins a person across all of them.

Scripts that already touch sends, or read the files above:
- The promotion agent's prompt (`.claude/agents/promotion-expert.md`) says "Outcome capture": write the DJ status into `dj_promo_targets.json` and the latest status into the master. It is a habit in a prompt, not a tool. The files show no entry for this EP. (Gate: the prompt does not write the promotion log; it only reads it to avoid doubles.)
- `plans/outreach-page/history.py` and `prior_contact.py` read past contact into the booking cards.
- `plans/outreach-page/htn_dj_handle_check.py` checked a handle with 1 HikerAPI call and read the day's call count first. It is a one-off with 2 handles written into it, not a tool.
- `scene_intelligence/si_follow_flags.py --fetch` pulls his two Instagram lists (budget 50 calls). Gate: `own_lists/` holds 23 pulls from 10 Nov to 14 Dec. 2 are complete. 21 are named `failed-`, mostly because the followers side stopped early; the following side is complete in 18 of the 21. The 14 Dec pull has both sides incomplete. No pull is dated 15 or 16 Dec.
- `scene_intelligence/check_sc_follows.py` pulls his SoundCloud following list (its own description; not run here).
- Instagram DM exports hold threads only up to 30 Aug. Newer threads are only visible live in his Chrome.

## 2. ⚙️ System 116: the people file

Fields are the same in every option.
- Person: a fixed id, name, greeting name and where it comes from, handle per channel (Instagram, SoundCloud), role (DJ, host, label, curator, uploader, venue, friend), lane (electronic, songs, both), City, Country, a link to his booking list where the person is on it.
- Send line: date, who, channel, release, kind (pitch, release day, thank-you, code, booking), text style (a short label plus "his edit: yes or no"), pointer to the draft, who sent it, Bandcamp code if one was given.
- Reply: date, outcome (none, thanks, will listen, played, added, promise, gig lead, pass), one short note in our own words.
- No message text is stored, his or theirs: only a style label, a pointer to the draft and our own short note. Gate: the backup already sends everything under `scene_intelligence/` up encrypted (`plans/cleanup/backup_snapshot.py`), which is its class for contact data and DM-related notes. Real DM text is the class that never leaves the Mac, so it stays out of this file.

### Option A: send log only
- Where: one new file, `scene_intelligence/send_log.jsonl`, one line per send.
- Join: nothing is replaced. `contact_index.py` reads the log as one more source.
- Who writes, when: the chat that holds the draft runs one command the moment Amir says "sent". A reply is one more command.
- Cost to keep: one command per send or reply.
- Weak point: no person record. A wrong handle, a greeting name or a "never email" rule has no home.

### Option B: people file + send log (picked)
- Where: one new folder, `scene_intelligence/people/`.
  - `persons.json`: one record per person we have written to. (Gate: not named `people.json`, so it is never mixed up with `plans/booking-people/people.json`. That older file stays as it is, read only.)
  - `sends.jsonl`: one line per send. Lines are only ever added. A reply is a new line that points to its send. (Gate: the first version said the reply is written onto the same line; that would rewrite the file and lose the safety of add-only lines.)
  - One small tool writes both (`tools/people.py`), with a lock and safe writes.
- The key (Gate): every person gets a fixed id. Handles are stored in lower case without the @. A handle change keeps the id. The tool refuses a handle that another person already has. An act with several accounts (Local Suicide) is one person with several handles, or several linked persons; the build says which.
- Email (Gate): no email address is stored in the people file. Booking and label people point to their entry in `booking_targets.json` or `promotion_log.json` by exact name; his list wins. An email send is logged like any send. An email reply is logged only on Amir's word, or in a task where he asked for a Gmail read.
- His rules for a person: for booking people they stay in `booking_targets.json` (his notes and the excluded list) and are linked, not copied. Other people get them in their record.
- Join with the files we have:
  - `dj_promo_targets.json`: its 29 DJs are imported once. The file stays on disk as history and is not written again.
  - `promotion_log.json`: stays as the Farewell and The Deceiver history. Read for "earlier contact", not written again.
  - `booking_targets.json` and `outreach-batches.json`: stay the booking source. A booking send points to the target by its exact name, the same key the cards use.
  - `enriched_contacts.json`: not written by this tool. Its promo status fields stop being updated.
- Readers of the old files (Gate: every one needs a line in the build, "reads the people file too" or "stays on the old file"):
  - `scene_intelligence/contact_index.py`: reads the people file too.
  - `plans/outreach-page/prior_contact.py` and `history.py`: read the people file too, so a booking card shows release sends.
  - `scene_intelligence/promo_dj_shortlist.py`: reads the DJ pool. Moves to the people file.
  - `scene_intelligence/curator_check_adds.py`: finds curators by `promo_latest_status` in the master. Stays on the old file until curators are pitched through the new tool, then moves.
  - `scene_intelligence/release_weekly_health.py`: counts promo statuses from the promotion log. Moves to the send log.
  - `plans/ig-sweep-3-2026-12/cross_check.py`: protects pitched people from the unfollow sweep by reading the promotion log, the DJ pool and `plans/handovers/booking/*.md`. Once sends live only in the people file, newly pitched people would lose that protection. This is the 🎬 Instagram chat's file: it is handed over to that chat before the next sweep, not edited from here.
- Who writes, when: the chat that holds the draft, the moment Amir says "sent". A person record is made the first time someone is checked (System 117) or sent to. "All sent" from Amir = one command with the names.
- Where it is written and who commits (Gate): the data files are tracked in git like the other contact files. The tool always writes to the main checkout and refuses to run inside a worktree (there are 2 today). After each write it commits only its own two files. Open for Amir if he prefers the other way: keep the two files out of git and rely on the weekly encrypted backup.
- Cost to keep: one command per send or reply. A handle fix is one edit in one place.
- The build changes a rule: the promotion agent's "Outcome capture" points to the new tool. That needs the second-model read.

### Option C: use the files we have
- Where: no new file. Sends go into a new campaign in `promotion_log.json`, DJ statuses into `dj_promo_targets.json`, latest status into the master.
- Cost to build: lowest. Cost to keep: highest. Three files with three shapes, hand edits in a 2.5 MB master, only the latest status per person, no thread history.
- Weak point: 16 of the 51 EP handles are not in the contact index. It also writes into files the automation scripts read (by a file name search: the master and the promotion log).

### Why Option B
- The review's lessons are about people, not only counts: names, handles, "he does not follow them", what happened last time. Those need a person record.
- The log only ever gets new lines, so two chats writing at once cannot break each other's lines.
- Nothing of his is moved, renamed or deleted. Old files stay as history.

### Filling in this EP (picked: b)
- (a) No. The file starts empty with the first single.
- (b) The personal DMs only (the review says about 60), from the prose logs on disk, no Chrome. Each line is marked "from the log, not checked live".
- (c) Everything, labels included (about 170).
- Gate, for (b): the sources are the files listed in section 1 under "Where the Half the Night sends live". The lines are shown to Amir as a dry run list first, then written.

## 3. ⚙️ System 117: the pre-draft check

Three results per recipient: live thread read, Amir follows the account or not, the handle exists.
What the files say about each read:
- Live thread: only his logged-in Chrome can read it (exports stop at 30 Aug; HikerAPI never touches his account). Or Amir tells us by hand.
- He follows them: the following side of that day's list pull, or the Following / Follow button on the profile in Chrome (read that way on 14 Dec, per the wave log), or by hand. In Chrome the button is only read, never clicked (a second click once landed on "Add to close friends").
- Handle exists: on his own lists = yes; otherwise 1 HikerAPI call per handle, or the profile opens in Chrome. SoundCloud: the public page answers without an API call.
- The check is for DM drafts. Email threads are not part of it.
- Gate: the check covers some of the review's 7 cases, not all. A wrong route (the "Groover" case) or a wrong fact about a person passes all three results. The person record and the source rule cover those.

### Option 1: everything in his Chrome
- One Chrome visit per recipient, through the Chrome queue: open the thread, read the last lines, read the Follow button, the page loading proves the handle.
- HikerAPI calls: 0.
- Cost: the most Chrome time. Chrome is one shared browser and already clashed with the Instagram session (review section 4). [H] Many profile opens in a row from his account are activity on his account.

### Option 2: lists first, Chrome only for the thread (picked)
- Step 1, no Chrome, and no list pull of its own (Gate: the first version let the check pull the lists itself; with pulls failing this often it would pull twice on the same day).
  - It reads that day's file in `own_lists/`, also a `failed-` one, and uses the following side only when that side is marked complete.
  - No usable following list that day: no fetch. Follow state comes from the Chrome button in step 2, or from Amir's word.
  - A handle on his lists exists. For a handle on neither list: 1 HikerAPI call each, only after the day's count is read (automation first in line), with the number of calls stated and Amir's go for that run.
- Step 2, Chrome through the queue: the thread is read only for recipients who passed step 1. "Handle not found" and "he does not follow them" go to Amir as a question before any Chrome time is spent (his rule of 14 Dec: not followed = ask first. He said "paste it anyway" twice that week, so it is a stop with his answer recorded, not a refusal).
- Chrome queue: the first Chrome call claims the queue for the chat; the claim is released before any other task starts.
- SoundCloud recipients: public page for the handle; thread in Chrome. Follow state in Chrome, or from one run of `check_sc_follows.py` (announce and go; 100 reads an hour).

### Option 3: by hand (the written fallback)
- The script prints the recipients with three blanks. Amir fills them in: follows yes or no, last thread lines or "empty", handle ok.
- Cost: 0 calls, 0 Chrome time, all of it his time. Used only when Chrome is held and there is no list for the day.

### Where the results are stored
- In the person record, under `checks`: thread (read time, how, who wrote last, date, state: empty / he wrote, no reply / they replied), follows (yes or no, read time, source), handle (ok or not, read time, source).
- The last thread lines are read live and printed on the brief sheet. They are not saved.

### How the drafting step refuses
- The draft is written from one sheet only: `predraft brief <names>` prints, per recipient, the three results, the last thread lines and the rules for that person.
- A missing or too old result prints REFUSED with the name and the reason. No draft is written for that person.
- How old is too old (Gate: "same day" was too loose; numbers are the build default, Amir can change them): thread read at most 3 hours before the paste, and the last lines are looked at again in the thread at paste time. Follow state and handle at most 24 hours.
- Every draft block carries one stamp line (person, thread read time, follows, handle). The stamp sits outside the message text. `predraft verify <draft file>` compares each stamp with the stored check and fails on a missing stamp, a stamp that does not match, or a stamp inside the message text. (Gate: a stamp alone proves nothing, a model can type one.)
- The draft and its stamp are shown together in the main chat, where Amir approves the text. That human step is the gate that holds; the script makes it hard to skip the reads before it.
- A harder lock exists: a hook that blocks a paste into an Instagram thread without a passed verify. It is a settings change, so it is an offer for later, not part of the build.
- The rule goes into the promotion and Instagram agent prompts and the hard rules. That is a rule change, so it needs the second-model read.
- Limits: the script reads only. It never clicks, follows, pastes or sends. It edits no engagement code.

## 4. For the build (later)
- Order: System 116 first, then System 117, because the results live in the people file.
- Hand-overs to the 🎬 Instagram chat, with Amir's OK, before the System 117 build: the per-handle HikerAPI call uses the provider and the day ledger as they are and adds its own claim to that shared ledger; and the sweep's `cross_check.py` should read the people file.
- The new files need a line in the backup map and in the owner handovers (environment change checklist).
- Ticket wording to change (the ⚙️ System chat writes it): System 116 "a reply updates that line" becomes "a reply adds a line tied to that send".
- Tests, then the second model reads the build.

## 5. Not checked
- The review's three figures (about 170, about 60, 7).
- The outreach page ticks in the page's own database (no API call). Local tick exports exist (21 Oct, 5 Nov) and were not opened.
- Engagement code was not opened. Which automation scripts read the master and the promotion log comes from a file name search.
- Whether the thread and the Follow button read cleanly in Chrome today: taken from the 14 Dec log, not tested.
- Today's HikerAPI call count, and on which days the list pull runs (seen only from the file dates in `own_lists/`).
- Noticed, not fixed: `releases/pinocchio-single.json` still shows empty `outcomes`, while the review says they were filled on 15 Dec.
