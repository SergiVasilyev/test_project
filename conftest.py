##############################################################################
# *Copyright*(c):: 2026 by Serhii Vasilev
#   Contains Confidential Information - All Rights Reserved
#
# *Filename*:  conftest.py
# *Product*:   Favqs API
# *Author*:    Serhii Vasilev
#
# *Description*:
#    Pytest configuration file containing global hooks and fixtures.
#
#    This module is responsible for:
#      - Initializing per-test logging
#      - Creating log files for each test module
#      - Measuring test execution time
#      - Tracking PASS / FAIL assertion statistics
#      - Writing structured execution information into log files
#
#    NOTE:
#      This configuration applies automatically to all tests within
#      the project without explicit import.
#
##############################################################################

import pytest
import logging
import os
import time
import platform
import sys
import requests

from datetime import datetime
from helpers.helper_methods import assertion_stats



# def pytest_configure(config):
#     pass





def pytest_sessionstart(session):
    assertion_stats["total"] = 0
    assertion_stats["passed"] = 0
    assertion_stats["failed"] = 0

    session.start_time = time.time()

    test_path = session.config.args[0]
    test_file = os.path.basename(test_path)
    log_name = test_file.replace(".py", ".log")
    log_path = os.path.join(os.path.dirname(test_path), log_name)

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    logger.handlers.clear()

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    file_handler = logging.FileHandler(log_path, mode="w")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    now = datetime.now()

    device = f"{platform.node()} | {platform.system()} {platform.release()}"
    software = (
        f"Python {sys.version.split()[0]}, "
        f"pytest {pytest.__version__}, "
        f"requests {requests.__version__}"
    )

    logger.info(f"Test suite started {now.strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info(f"Device : {device}")
    logger.info(f"Software versions : {software}")
    logger.info("Starting test from file:")
    logger.info(test_path)


def pytest_runtest_call(item):
    item.start_time = time.time()
    assertion_stats["failed"] = 0


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        start = getattr(item, "start_time", time.time())
        duration = time.time() - start


        if assertion_stats["failed"] > 0:
            logging.getLogger().error("TEST RESULT: FAILED")
        else:
            logging.getLogger().info("TEST RESULT: PASSED")

        logging.getLogger().info(f"Execution time: {duration:.3f} sec")
        logging.getLogger().info("=" * 70)


def pytest_sessionfinish(session, exitstatus):
    logger = logging.getLogger()

    duration = time.time() - session.start_time
    now = datetime.now()

    logger.info("")
    logger.info("=" * 70)
    logger.info("SESSION SUMMARY")
    logger.info(f"Total assertions   = {assertion_stats['total']}")
    logger.info(f"Passed assertions  = {assertion_stats['passed']}")
    logger.info(f"Failed assertions  = {assertion_stats['failed']}")
    logger.info("=" * 70)

    logger.info("")
    logger.info("=" * 70)
    logger.info(f"Test suite duration = {duration:.6f} seconds")
    logger.info(f"Test suite ended {now.strftime('%Y-%m-%d %H:%M:%S')}")

