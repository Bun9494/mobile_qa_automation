"""Behave hooks: start the app per scenario, record it, screenshot failed steps, write the report."""
import base64
import logging
import re
from datetime import datetime

import allure

from config import settings
from core.context import AppContext
from core.driver import create_driver
from core.report import scenario_result, write_report
from pages.app_pages import AppPages

REPORTS = settings.ROOT / "reports"
logger = logging.getLogger(__name__)
# small videos keep the report light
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
    # filled in during the run, written to reports/report.html at the end
    context.report = {"results": [], "device": context.platform, "started": datetime.now()}


def before_scenario(context: AppContext, scenario):
    context.failure = None
    # skip scenarios not tagged for this platform (@android / @ios)
    if context.platform not in scenario.effective_tags:
        scenario.skip(f"Not tagged @{context.platform}")
        return
    logger.info("Scenario: %s", scenario.name)
    context.driver = create_driver(context.platform)
    context.pages = AppPages(context.driver, context.platform)
    context.report["device"] = device_name(context.driver)
    context.pages.products.wait_for_products_screen()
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
        context.failure = {"step": f"{step.keyword} {step.name}", "error": str(step.exception), "screenshot": path}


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
    context.report["results"].append(scenario_result(scenario, context.failure))


def after_all(context: AppContext):
    report = context.report
    if not report["results"]:
        return  # nothing ran (for example a dry run), keep the last report
    write_report(REPORTS / "report.html", report["results"], report["device"], report["started"])


def device_name(driver):
    # e.g. "Android 17, sdk_gphone64_arm64"
    capabilities = driver.capabilities
    name = capabilities.get("deviceModel") or capabilities.get("deviceName") or ""
    return f"{capabilities.get('platformName', '').capitalize()} {capabilities.get('platformVersion', '')}, {name}"
