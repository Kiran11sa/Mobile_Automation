
import argparse
import datetime
import os
import shutil
import subprocess
import sys

from pathlib import Path

import pytest


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent

REPORTS_DIR = PROJECT_ROOT / "reports"


# --------------------------------------------------
# ARGUMENT PARSER
# --------------------------------------------------

def parse_arguments():

    parser = argparse.ArgumentParser(
        description="Mobile Automation Framework Runner"
    )

    parser.add_argument(
        "--platform",
        default="android",
        choices=["android", "ios"],
        help="Select execution platform"
    )

    parser.add_argument(
        "--marker",
        default=None,
        help="Run tests using marker: smoke, regression, sanity"
    )

    parser.add_argument(
        "--app",
        default=None,
        help="Custom application path"
    )

    parser.add_argument(
        "--tests",
        default="tests",
        help="Test directory or specific test file"
    )

    return parser.parse_args()


# --------------------------------------------------
# CREATE REPORT DIRECTORY
# --------------------------------------------------

def create_report_directory():

    timestamp = datetime.datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    report_dir = REPORTS_DIR / f"report_{timestamp}"

    allure_results_dir = report_dir / "allure-results"
    allure_report_dir = report_dir / "allure-report"
    screenshots_dir = report_dir / "screenshots"

    for directory in [
        allure_results_dir,
        allure_report_dir,
        screenshots_dir
    ]:
        directory.mkdir(parents=True, exist_ok=True)

    return {
        "report_dir": report_dir,
        "allure_results": allure_results_dir,
        "allure_report": allure_report_dir,
        "screenshots": screenshots_dir,
        "pytest_html": report_dir / "pytest-report.html"
    }


# --------------------------------------------------
# BUILD PYTEST COMMAND
# --------------------------------------------------

def build_pytest_arguments(args, report_paths):

    pytest_args = [
        str(args.tests),
        "-v",
        "-s",
        "--strict-markers",
        "--tb=short",

        f"--platform={args.platform}",

        f"--alluredir={report_paths['allure_results']}",

        f"--html={report_paths['pytest_html']}",
        "--self-contained-html",

        f"--screenshot-dir={report_paths['screenshots']}"
    ]

    if args.app:
        pytest_args.append(f"--app={args.app}")

    if args.marker:
        pytest_args.extend([
            "-m",
            args.marker
        ])

    return pytest_args


# --------------------------------------------------
# GENERATE ALLURE REPORT
# --------------------------------------------------

def generate_allure_report(report_paths):

    allure_executable = shutil.which("allure")

    if not allure_executable:

        print(
            "\nAllure CLI not found. "
            "Allure result files are available, "
            "but the HTML Allure report was not generated."
        )

        return False

    command = [
        allure_executable,
        "generate",
        str(report_paths["allure_results"]),
        "-o",
        str(report_paths["allure_report"]),
        "--clean"
    ]

    print("\nGenerating Allure HTML report...")

    try:

        result = subprocess.run(
            command,
            cwd=PROJECT_ROOT,
            check=False
        )

        if result.returncode == 0:
            print("Allure HTML report generated successfully.")
            return True

        print("Allure report generation failed.")
        return False

    except OSError as error:

        print(f"Unable to execute Allure CLI: {error}")
        return False


# --------------------------------------------------
# RUN TESTS
# --------------------------------------------------

def run_tests():

    args = parse_arguments()

    report_paths = create_report_directory()

    os.chdir(PROJECT_ROOT)

    print("\n======================================")
    print(" MOBILE AUTOMATION TEST EXECUTION")
    print("======================================")

    print(f"Project Root : {PROJECT_ROOT}")
    print(f"Platform     : {args.platform}")
    print(f"Test Target  : {args.tests}")
    print(f"Report Dir   : {report_paths['report_dir']}")

    if args.marker:
        print(f"Test Marker  : {args.marker}")

    pytest_args = build_pytest_arguments(
        args,
        report_paths
    )

    print("\nExecuting Pytest...")
    print("Arguments:", pytest_args)

    # Pass screenshot directory to conftest.py
    exit_code = pytest.main(pytest_args)

    # Generate Allure HTML report
    generate_allure_report(report_paths)

    print("\n======================================")
    print(" EXECUTION SUMMARY")
    print("======================================")

    print(f"Pytest Exit Code : {exit_code}")
    print(f"Report Directory : {report_paths['report_dir']}")
    print(f"Pytest HTML      : {report_paths['pytest_html']}")
    print(f"Allure Results   : {report_paths['allure_results']}")
    print(f"Allure Report    : {report_paths['allure_report']}")

    if exit_code == pytest.ExitCode.OK:
        print("\nExecution completed successfully.")

    else:
        print("\nExecution completed with failures or errors.")

    return int(exit_code)


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":

    sys.exit(run_tests())
