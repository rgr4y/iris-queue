# Iris Queue

Iris Queue coordinates agent work through a SQLite database. A coordinator adds scoped tasks, a worker claims and submits a task, and a separate reviewer verifies the submission and records the outcome. The plugin bundles the Python CLI and the three skills that teach this workflow.

## Install in Codex

```sh
codex plugin marketplace add rgr4y/iris-queue
codex plugin add iris-queue@iris-queue
```

The [latest release](https://github.com/rgr4y/iris-queue/releases/latest) also includes a standalone `iris-queue.zip` with the manifest, CLI, assets, and skills. The CLI requires Python 3.9 or newer and uses the standard library.

## Start a queue

Use the installed plugin's `scripts/work_queue.py` or point `QUEUE_CLI` at `plugin/scripts/work_queue.py` in a clone. Choose an absolute database path on the coordinator’s machine. Give workers and reviewers that same path.

```sh
export IRIS_QUEUE_DB="$HOME/.local/share/iris-queue/my-project.sqlite3"
mkdir -p "$(dirname "$IRIS_QUEUE_DB")"
python3 "$QUEUE_CLI" init
```

| Skill | When to use it |
| --- | --- |
| `$iris-enqueue` | Turn approved briefs into scoped tasks and import them. |
| `$iris-claim` | Claim a task, read its history, report progress, and submit with verification evidence. |
| `$iris-review` | Independently verify an exact submission and approve it or request changes. |

Task input is a JSON array. Each item needs a stable `id`, a `title`, a conflict `scope`, and a brief reference in `source`. An optional integer `priority` sorts larger values first. Tasks with the same scope share a reservation from claim through review. Import preserves existing IDs. The CLI accepts the legacy `notion_url` key so existing Iris task lists continue to work.

Worker and review leases expire after 30 minutes without a progress report. Keep lease tokens private. SQLite is the coordination store for trusted agents on one machine. Use a separate database for each workflow, outside the project checkout and on a local filesystem.

## Releases

The first release uses the manifest version. After a version has shipped, a push to `main` runs the tests, bumps the patch version, commits it, and publishes a GitHub Release with `iris-queue.zip`. Closely spaced pushes can ship together. Rerun the Release workflow to resume an interrupted publication. For a minor or major release, set the new version in `plugin/.codex-plugin/plugin.json` before pushing to `main`.

Run `python3 scripts/package.py` to build `dist/iris-queue.zip` locally.
