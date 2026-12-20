"""Behave hooks: a fresh app for every scenario, a video of each one, and a screenshot when a step fails."""
import base64
import logging
import re

import allure

from config import settings
from core.context import AppContext
from core.driver import create_driver
from pages.app_pages import AppPages

REPORTS = settings.ROOT / "reports"
logger = logging.getLogger(__name__)
# Small videos: the report stays light and a 6-step test is still easy to follow.
VIDEO_OPTIONS = {
    "android": {"videoSize": "540x1200", "bitRate": 600000, "timeLimit": 600},
    "ios": {"videoQuality": "low", "timeLimit": 600},
}


def before_all(context: AppContext):
    REPORTS.mkdir(exist_ok=True)
    logging.basicConfig(
        filename=REPORTS / "test.log",
        filemode="w",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    context.platform = settings.get_platform()


def before_scenario(context: AppContext, scenario):
    # A scenario runs only on the platforms it is tagged with: @android, @ios or both.
    if context.platform not in scenario.effective_tags:
        scenario.skip(f"Not tagged @{context.platform}")
        return
    logger.info("Scenario: %s", scenario.name)
    context.driver = create_driver(context.platform)
    context.pages = AppPages(context.driver, context.platform)
    context.pages.products.wait_until_app_is_ready()
    context.recording = False
    if settings.RECORD_VIDEO:
        try:
            context.driver.start_recording_screen(**VIDEO_OPTIONS.get(context.platform, {}))
            context.recording = True
        except Exception as error:  # a missing video must not fail the test
            logger.warning("Screen recording did not start: %s", error)


def after_step(context: AppContext, step):
    if step.status.name in ("failed", "error") and getattr(context, "driver", None):
        logger.error("Failed step: %s", step.name)
        folder = REPORTS / "screenshots"
        folder.mkdir(parents=True, exist_ok=True)
        name = re.sub(r"\W+", "_", f"{context.scenario.name}_{step.name}")[:120]
        path = folder / f"{name}.png"
        context.driver.save_screenshot(str(path))
        allure.attach.file(str(path), name="Screen at failure", attachment_type=allure.attachment_type.PNG)


def _save_video(context: AppContext, scenario):
    try:
        video = context.driver.stop_recording_screen()
    except Exception as error:
        logger.warning("Screen recording was not saved: %s", error)
        return
    folder = REPORTS / "videos"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (re.sub(r"\W+", "_", scenario.name)[:120] + ".mp4")
    path.write_bytes(base64.b64decode(video))
    allure.attach.file(str(path), name="Screen recording", attachment_type=allure.attachment_type.MP4)


def after_scenario(context: AppContext, scenario):
    if getattr(context, "driver", None):
        if getattr(context, "recording", False):
            _save_video(context, scenario)
        context.driver.quit()
        context.driver = None
