#!/bin/bash
# Runs test suites in order and stops at the first suite that fails.
# Usage: ./scripts/ci_tests.sh smoke e2e
set -e

# start Appium and wait until it answers
npm run appium > appium.log 2>&1 &
timeout=60
until curl -fs http://127.0.0.1:4723/status > /dev/null; do
  sleep 1
  timeout=$((timeout - 1))
  if [ $timeout -eq 0 ]; then echo "Appium did not start"; cat appium.log; exit 1; fi
done

mkdir -p results
for suite in "$@"; do
  case "$suite" in
    smoke)      tags="@smoke" ;;
    e2e)        tags="@e2e" ;;
    regression) tags="@regression and not @smoke" ;;  # smoke has already run
    *)          echo "Unknown suite: $suite"; exit 1 ;;
  esac

  echo "=== $suite: $tags"
  status=0
  behave --tags="$tags" || status=$?
  mv reports "results/$suite"   # keep one report for each suite

  if [ $status -ne 0 ]; then
    echo "=== $suite failed, the next suites do not run"
    exit $status
  fi
done
