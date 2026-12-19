"""Reads device settings, test users and test data. Nothing secret is stored here."""
import json
import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


@dataclass(frozen=True)
class User:
    username: str
    password: str = field(repr=False)  # keeps the password out of logs


def _read_json(path):
    return json.loads((ROOT / path).read_text())


def _required(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"{name} is not set. Copy .env.example to .env and fill it in.")
    return value


def get_user(kind):
    """kind is 'normal' or 'locked-out'."""
    prefix = {"normal": "NORMAL", "locked-out": "LOCKED"}[kind]
    return User(_required(f"{prefix}_USERNAME"), _required(f"{prefix}_PASSWORD"))


def get_platform():
    platform = os.getenv("PLATFORM", "android").lower()
    if platform not in ("android", "ios"):
        raise RuntimeError(f"PLATFORM must be 'android' or 'ios', not '{platform}'")
    return platform


def get_capabilities(platform):
    capabilities = dict(_read_json("config/capabilities.json")[platform])
    if os.getenv("DEVICE_UDID"):
        capabilities["appium:udid"] = os.environ["DEVICE_UDID"]
    if os.getenv("APP_PATH"):
        capabilities["appium:app"] = str(Path(os.environ["APP_PATH"]).expanduser().resolve())
    return capabilities


APPIUM_URL = os.getenv("APPIUM_URL", "http://127.0.0.1:4723")
TEST_DATA = _read_json("config/test_data.json")
RECORD_VIDEO = os.getenv("RECORD_VIDEO", "true").lower() == "true"
