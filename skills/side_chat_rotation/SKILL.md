---
name: side_chat_rotation
description: Rotate a long or finished side conversation to save context, archiving the old one with a date and opening a new one with the same name and role. Use when a lane gets heavy or the user asks.
---

# Side chat rotation

Adapted from kahao84/muse-token-saver (MIT). A long conversation re-reads its whole history on every message; compaction only swaps old turns for a summary that stays in context. A new chat starts near zero, the archived one keeps history for lookup.

## Red lines

- Never rotate automatically or on a schedule. Confirm with the user first, naming the conversation.
- Never rotate the main chat, nor a conversation mid-task, with a pending approval or work running.
- Archive, never delete. Native side chats only; groups and external messaging are out of scope.
- Keep the existing naming convention for the new chat.

## Procedure

1. Close the old one: read the end, write a closing summary (decisions, open items, what was already delivered) and confirm nothing is owed.
2. Record what points at it: scheduled jobs that deliver there, including ones with no explicit destination.
3. Create the new chat with the same name and clean context, inheriting no history.
4. Carry identity and rules: the lane's role, applicable permanent rules and a handover section. Never copy credentials or unnecessary personal data.
5. A self-sufficient opening message: role, current state, open items, where the archived history lives.
6. Repoint jobs to the new chat and verify, before archiving (archiving redirects jobs to the main chat).
7. Rename the old one with `(archived YYYY-MM-DD)` and archive it.
8. Report briefly: what rotated, what stayed open, where to consult the history.

Natural candidates when they get heavy: any long-running topic lane. The decision to rotate is always the user's.
