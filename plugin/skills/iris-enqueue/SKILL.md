---
name: iris-enqueue
description: Turn an approved work brief into one or more tasks in the shared SQLite queue and verify they were added.
---

Use the bundled `scripts/work_queue.py`. Resolve `QUEUE_CLI` to its absolute path by going up two directories from this skill's directory to the plugin root, then appending `scripts/work_queue.py`. Set `QUEUE_DB` to the coordinator's absolute database path. Every participant must use the same local database. Use a stable, unique agent name when claiming work.

1. Identify the requested tasks and where workers can read each brief and its acceptance criteria. Check the current queue with `python3 "$QUEUE_CLI" --db "$QUEUE_DB" export`. Use stable, unused IDs. Give tasks that could conflict the same exact scope string. Use integer priority only when needed. Higher integers are claimed first.
2. Write a temporary JSON array with an `id`, `title`, `scope`, and `source` for each task. Use a brief reference workers can open, such as a ticket URL or a path relative to the workspace root.

   ```json
   [
     {
       "id": "docs-42",
       "title": "Document the queue workflow",
       "scope": "queue-docs",
       "source": "docs/work/docs-42.md"
     }
   ]
   ```

3. Run `python3 "$QUEUE_CLI" --db "$QUEUE_DB" import TASKS_JSON`, then run `export` again. The CLI lists added and existing IDs separately. Confirm the intended tasks in the export. Report any collisions and remove the temporary JSON file when finished.
