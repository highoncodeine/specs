#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
project=App/macOS/specs.xcodeproj
if [[ ! -d "$project" ]]; then
  echo "Xcode project not created; macOS checks are not available yet." >&2
  exit 1
fi
xcodebuild -version
xcodebuild -project "$project" -scheme specs -destination 'platform=macOS' -configuration Debug CODE_SIGNING_ALLOWED=NO test
