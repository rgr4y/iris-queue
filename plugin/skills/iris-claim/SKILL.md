---
name: iris-claim
description: Claim a task from a shared SQLite work queue, report progress, and submit the result for independent review.
---

Use the bundled `scripts/work_queue.py`. Resolve `QUEUE_CLI` to its absolute path by going up two directories from this skill's directory to the plugin root, then appending `scripts/work_queue.py`. Set `QUEUE_DB` to the coordinator's absolute database path. Every participant must use the same local database. Use a stable, unique agent name when claiming work.

1. Run `python3 "$QUEUE_CLI" --db "$QUEUE_DB" claim --agent NAME`. Add `--id TASK_ID` when asked to claim a specific task. Stop if the CLI returns `null`.
2. Run `python3 "$QUEUE_CLI" --db "$QUEUE_DB" history TASK_ID`. Read the task brief referenced by the task’s `source` field and stay within the claimed scope.
3. Keep the returned lease token private. Run `python3 "$QUEUE_CLI" --db "$QUEUE_DB" report TASK_ID TOKEN 'Progress and next steps'` before editing and regularly during work. The lease expires after 30 minutes without a report. If a command reports an expired or replaced claim, stop work under that lease.
4. Run the relevant checks and compute a SHA-256 digest of the reviewable artifact using the workspace's agreed method. Include the artifact reference, digest method, and check results in the handoff. Submit with `python3 "$QUEUE_CLI" --db "$QUEUE_DB" finish TASK_ID TOKEN 'Artifact reference and verification evidence' --digest SHA256`.
