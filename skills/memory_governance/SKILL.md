---
name: memory_governance
description: Two-layer memory governance, read-only audit, and garbage collection that only proposes. Use in memory reviews, when context gets heavy, or monthly.
---

# Memory governance

Adapted from Sacred-Essence-Muse and muse-tuning-guide (MIT), cut down: no parallel node store, no editing derived files, nothing deleted without the user confirming.

## The two layers

- The always-injected memory file: one sentence per fact, with a pointer to the detail. Safety lines live here (payment, data, exact times, email copies). Reference target about 8 KB; an entry over roughly 600 characters is a candidate to compress or move.
- Topic files read on demand: current state at the top, evidence and safety notes, history compressed into conclusions. Target about 10 KB per file; above that, compress superseded sections or split by subtopic.
- Narrative detail lives in daily logs, which are searched, not injected.

## Audit (read-only)

Run `scripts/memory_audit.py`. It measures sizes, long entries, cited expired deadlines and coarse duplicates. It edits nothing.

## GC that only proposes

1. Measure first, with the script.
2. Propose a short list: compress, move to a topic file, retire a closed or expired item, resolve a contradiction naming which source wins (the user's most recent statement beats an old note).
3. Never delete, move or rewrite memory without a yes for that specific proposal. A closed item becomes a 1-to-3 sentence conclusion before it leaves.
4. Do not hand-edit derived projections. An old rule that keeps coming back comes from an upstream producer: a tracked goal, a cron job or an old claim. Treat the source, not just the symptom.
5. A temporary instruction ("do not start now") does not become a permanent rule. If a one-off pause shows up as a permanent gate, flag it.
