#!/usr/bin/env bash
set -euo pipefail

manifest=plugin/.codex-plugin/plugin.json
version=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$manifest")
tag="v$version"

if git show-ref --verify --quiet "refs/tags/$tag"; then
  tagged_commit=$(git rev-list -n 1 "$tag")
  if [[ "$tagged_commit" == "$(git rev-parse HEAD)" ]]; then
    if gh release view "$tag" --json isDraft --jq '.isDraft == false' | grep -qx true; then
      echo "$tag is already published."
      exit 0
    fi
  else
    version=$(python3 - "$manifest" <<'PY'
import json
import sys
from pathlib import Path

path = Path(sys.argv[1])
manifest = json.loads(path.read_text())
major, minor, patch = map(int, manifest["version"].split("."))
version = f"{major}.{minor}.{patch + 1}"
manifest["version"] = version
path.write_text(json.dumps(manifest, indent=2) + "\n")
print(version)
PY
    )
    tag="v$version"
    git add -- "$manifest"
    git -c user.name='github-actions[bot]' \
        -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
        commit -m "Release $tag"
    git push origin HEAD:main
  fi
fi

commit=$(git rev-parse HEAD)
python3 scripts/package.py dist/iris-queue.zip

if ! gh release view "$tag" >/dev/null 2>&1; then
  gh release create "$tag" --draft --target "$commit" --title "$tag" --generate-notes
fi
gh release upload "$tag" dist/iris-queue.zip --clobber
gh release edit "$tag" --draft=false
