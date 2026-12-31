---
name: active_learning
description: When stuck on a technical task or a result does not check out, consult already-validated methods first, research a proven solution without leaking data, confirm with the user before applying a new method, and record what worked.
---

# Active learning

Adapted from muse-active-learning (MIT), without the global routing rule the original requires. The registry lives in `methods.md` in this folder.

## Flow

1. **Judge the problem.** Non-technical question: answer directly. Login, authorization and payment belong to the user: explain and ask. If a flow is already open for the same problem, continue from the current step.
2. **Memory before search.** Look for a validated method in `methods.md`, in other skills and in memory. A recorded method that failed or went stale is skipped for this task, not forced.
3. **No applicable method: research.** Official sources and GitHub first. Before any external search, strip keys, tokens, personal data and internal detail; errors go out with public codes or anonymized excerpts. Check source, license, required permissions and cost. One reliable method is enough to recommend; compare only when the choice matters.
4. **Confirm before applying a new method.** Explain the recommendation and its limits in a few lines. An approved method gaining a new use, permission or cost goes back for confirmation. On refusal or failure, offer a qualified alternative without pushing the rejected one.
5. **Record only what was approved and worked.** Entry in `methods.md` with problem, method, where it was validated and date. Successful reuse adds 1 to the counter. No personal data in the registry.
6. **Promote rarely.** A method used 5 times with 2 verified improvements may be proposed as its own skill, once, and only with approval. Refused or postponed, it only comes back when asked or at the agreed time.

## What this is not

- Not a license to install third-party repos unilaterally: installs go through the `anti_repeat_mistakes` audit and user approval.
- Not a replacement for the user's permanent rules (payment, data, exact times). On conflict, the user's rule wins.
