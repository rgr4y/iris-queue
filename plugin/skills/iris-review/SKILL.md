---
name: iris-review
description: Independently verify a submission in a shared SQLite work queue and record approval or changes required.
---

Use the bundled `scripts/work_queue.py`. Resolve `QUEUE_CLI` to its absolute path by going up two directories from this skill's directory to the plugin root, then appending `scripts/work_queue.py`. Set `QUEUE_DB` to the coordinator's absolute database path. Every participant must use the same local database. Use a stable, unique agent name when claiming work.

1. Run `python3 "$QUEUE_CLI" --db "$QUEUE_DB" review-claim --agent NAME`. Add `--id TASK_ID` to review a specific task. Stop if the CLI returns `null`. Review only work you did not contribute to.
2. Run `python3 "$QUEUE_CLI" --db "$QUEUE_DB" history TASK_ID` and read the task brief and worker handoff. Inspect the exact submission, independently recompute its digest using the agreed method, and run the checks needed to verify the result.
3. Keep the review token private. Refresh the 30-minute lease with `python3 "$QUEUE_CLI" --db "$QUEUE_DB" review-report TASK_ID REVIEW_TOKEN SHA256 'Review progress'` using the queued submission digest. Stop if the lease expires or the CLI rejects the token.
4. Recompute the digest before deciding. If it matches the queued digest and the work meets the brief, run `python3 "$QUEUE_CLI" --db "$QUEUE_DB" approve TASK_ID REVIEW_TOKEN SHA256 'Review evidence'`. For changes required, run `python3 "$QUEUE_CLI" --db "$QUEUE_DB" reject TASK_ID REVIEW_TOKEN SHA256 'Findings and required changes'` with the queued digest. If the submitted artifact cannot be reproduced or its digest differs, document that in the rejection.
