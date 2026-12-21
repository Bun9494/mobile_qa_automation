#!/bin/bash
# Starts the Appium server on 127.0.0.1:4723. Leave it running in its own terminal.
# Usage: ./scripts/start_appium.sh              tests only
#        ./scripts/start_appium.sh --inspector  also serves Appium Inspector at http://127.0.0.1:4723/inspector
cd "$(dirname "$0")/.."

# Android Studio's default locations; set these yourself to override
export ANDROID_HOME="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
export JAVA_HOME="${JAVA_HOME:-/Applications/Android Studio.app/Contents/jbr/Contents/Home}"

if [ "$1" = "--inspector" ]; then
  npm run appium:inspector
else
  npm run appium
fi
