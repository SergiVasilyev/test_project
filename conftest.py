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
##############################################################################
# Pytest configuration with structured logging
##############################################################################

import pytest
import logging
import os
import time


def _create_logger(test_file_path):
    # Creates a logger for a specific test file.
    # Log file is created in the same directory as the test file.

    log_file_path = os.path.splitext(test_file_path)[0] + ".log"

    logger = logging.getLogger(test_file_path)
    logger.setLevel(logging.INFO)

    if logger.hasHandlers():
        logger.handlers.clear()

    file_handler = logging.FileHandler(log_file_path)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


def pytest_runtest_setup(item):
    # Called before each test starts.
    # Initializes logger and timing.

    test_file_path = str(item.fspath)
    logger = _create_logger(test_file_path)

    item.logger = logger
    item.start_time = time.time()

    logger.info("=" * 70)
    logger.info(f"START TEST: {item.name}")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Called after each test phase.
    # Captures test result and execution time.

    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        duration = time.time() - item.start_time

        if report.passed:
            item.logger.info("TEST RESULT: PASSED")
        elif report.failed:
            item.logger.error("TEST RESULT: FAILED")
        elif report.skipped:
            item.logger.warning("TEST RESULT: SKIPPED")

        item.logger.info(f"Execution time: {duration:.3f} sec")
        item.logger.info("=" * 70 + "\n")
