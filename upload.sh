#!/bin/bash
set -e

git add static/ templates/ upload.sh
git commit -m "Add frontend files and upload script"
git push origin frontend

echo "Upload successful"
