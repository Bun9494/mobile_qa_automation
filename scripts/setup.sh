#!/bin/bash
# Installs everything the tests need on macOS. Safe to run again.
# Usage: ./scripts/setup.sh
set -e
cd "$(dirname "$0")/.."

echo "1/6 Homebrew packages"
if ! command -v brew >/dev/null; then
  echo "Homebrew is missing. Install it from https://brew.sh and run this again."
  exit 1
fi
command -v node >/dev/null || brew install node
command -v python3.13 >/dev/null || brew install python@3.13
command -v allure >/dev/null || brew install allure

echo "2/6 Python packages (.venv)"
[ -d .venv ] || python3.13 -m venv .venv
.venv/bin/pip install --quiet --disable-pip-version-check -r requirements.txt

echo "3/6 Appium server (node_modules)"
npm install --silent

echo "4/6 Appium Android driver (.appium)"
export APPIUM_HOME="$PWD/.appium"
if npx appium driver list --installed 2>&1 | grep -q uiautomator2; then
  echo "    uiautomator2 is already installed"
else
  npm run setup:android
fi

echo "5/6 Appium Inspector plugin (.appium)"
if npx appium plugin list --installed 2>&1 | grep -q inspector; then
  echo "    inspector is already installed"
else
  npm run setup:inspector
fi

echo "6/6 .env"
if [ -f .env ]; then
  echo "    .env already exists"
else
  cp .env.example .env
  echo "    Created .env. Open it and add the two passwords."
fi

# Android Studio is not installed by this script, so only check for it
ANDROID_HOME="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
JAVA_HOME="${JAVA_HOME:-/Applications/Android Studio.app/Contents/jbr/Contents/Home}"
[ -x "$ANDROID_HOME/platform-tools/adb" ] || echo "WARNING: Android SDK not found in $ANDROID_HOME. Install Android Studio."
[ -x "$JAVA_HOME/bin/java" ] || echo "WARNING: Java not found in $JAVA_HOME. Install Android Studio or set JAVA_HOME."

echo "Done. Next: start an emulator, then run ./scripts/start_appium.sh"
