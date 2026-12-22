#!/bin/bash
# Usage: ./upload.sh "commit message" file_or_folder...
# Commits the given files and pushes them to the current branch.
set -e

if [ $# -lt 2 ]; then
    echo "Usage: $0 \"commit message\" file_or_folder..."
    exit 1
fi

message="$1"
shift
branch=$(git branch --show-current)

git add -- "$@"

if git diff --cached --quiet; then
    echo "No new changes to commit"
else
    git commit -m "$message"
fi

git push -u origin "$branch"

echo "Upload successful: $branch"
