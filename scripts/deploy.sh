#!/bin/sh
set -eu

deploy_root="${DEPLOY_ROOT:-${HOME}/jenkins_deployments/lab10-karim-assi}"
mkdir -p "$deploy_root"
cp app.py "$deploy_root/app.py"

actual="$(python3 "$deploy_root/app.py")"
expected='Hello, World from Karim Assi!'
if [ "$actual" != "$expected" ]; then
    echo "Deployment smoke test failed: $actual" >&2
    exit 1
fi

echo "Deployed to $deploy_root"
echo "Deployment smoke test passed: $actual"
