# agent-skills

Personal-agent skills built and tested in real daily use, published as a small open-source collection. Each skill is a short, opinionated playbook (plus a script where one earns its place) that fixes a concrete failure mode of a personal AI agent: acting without asking, repeating known mistakes, bloating memory, leaking context, or sounding like a press release.

These are not a framework and not a giant library. They are nine narrow tools, each adopted only after auditing the upstream project it came from, cutting it down to the part that solved a real problem, and testing it against that problem. Several skills exist specifically to stop the agent from installing more skills carelessly.

## The skills

| Skill | Problem it solves |
|---|---|
| [`action_preflight`](skills/action_preflight/SKILL.md) | The agent sends, books or pays without really being asked. A pre-flight checklist covering authorization, recipients and copy fields, complete totals, exact times, reversibility, and reporting only with confirmation in hand. |
| [`anti_repeat_mistakes`](skills/anti_repeat_mistakes/SKILL.md) | Viral tip lists and miracle tools get installed on hype. An audit protocol that judges code instead of stars, plus email sweeps that state their real coverage instead of claiming completeness. |
| [`active_learning`](skills/active_learning/SKILL.md) | The agent retries the same failed approach or researches from scratch every time. Validated methods are recorded, reused, and only promoted to skills after repeated verified success and user approval. |
| [`memory_governance`](skills/memory_governance/SKILL.md) | Agent memory grows until it crowds out every conversation. Two-layer memory with a read-only audit script and garbage collection that only proposes, never deletes without a yes. |
| [`side_chat_rotation`](skills/side_chat_rotation/SKILL.md) | Long topic conversations re-read their whole history on every message. A safe rotation procedure: close, summarize, repoint scheduled jobs, archive, never delete. |
| [`x_post_reading`](skills/x_post_reading/SKILL.md) | Reading a public X post should not need a login, a screenshot or an API key. A standard-library-only reader with honest limits, including saying when a long-form article body cannot be read. |
| [`context_tools`](skills/context_tools/SKILL.md) | Raw HTML and video pages burn context. Light local extraction (trafilatura) and public-caption transcription, with heavy alternatives evaluated and rejected on measured weight. |
| [`humanizer_ptbr`](skills/humanizer_ptbr/SKILL.md) | AI text in Brazilian Portuguese has its own tells, including European Portuguese leaking into a Brazilian register. A cut list that preserves facts, quotes, numbers and the author's conclusion strength. |
| [`design_reference`](skills/design_reference/SKILL.md) | Generated interfaces default to a generic AI look. A local, offline, searchable reference of styles, palettes, typography and UX guidelines, treated as reference rather than taste. |

## Principles

- **Audit before adoption.** Every upstream project here was read before use. Tools that asked for logins, cookies or broad access were rejected, however popular.
- **Narrow beats complete.** When the useful part of a project was small, only that part was kept.
- **The user approves.** Nothing here authorizes an agent to install, pay, send or delete on its own. Several skills exist to enforce exactly that.
- **Honest limits.** Each skill states what it cannot do. A failed read is reported as failed, not summarized as if it worked.
- **No personal data.** These files were scrubbed before publication: no names, accounts, addresses or values from the daily use they came from.

## Layout

```
skills/
  action_preflight/SKILL.md
  active_learning/SKILL.md, methods.md
  anti_repeat_mistakes/SKILL.md
  context_tools/SKILL.md
  design_reference/SKILL.md, data/, scripts/
  humanizer_ptbr/SKILL.md
  memory_governance/SKILL.md, scripts/memory_audit.py
  side_chat_rotation/SKILL.md
  x_post_reading/SKILL.md, scripts/xkit.py
```

Each `SKILL.md` is self-contained: trigger conditions, procedure, and limits. Scripts are Python and run locally.

## License and attribution

MIT, see [LICENSE](LICENSE). Several skills are adapted from MIT-licensed upstream projects; original copyright notices are kept in place and listed in [ATTRIBUTIONS.md](ATTRIBUTIONS.md). Adaptations were cut down, translated and rewritten for daily personal-agent use; errors in adaptation are mine, not the upstream authors'.
