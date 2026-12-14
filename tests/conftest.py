import shutil
import subprocess
from pathlib import Path

import pytest


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    if session.config.option.collectonly:
        return

    report_dir = session.config.option.allure_report_dir
    if not report_dir:
        return
    results = Path(report_dir)
    if not results.is_absolute():
        results = session.config.rootpath / results
    if not any(results.glob("*-result.json")):
        return

    allure = shutil.which("allure")
    if allure is None:
        for path in ("/opt/homebrew/bin/allure", "/usr/local/bin/allure"):
            if Path(path).is_file():
                allure = path
                break
    if allure is None:
        print("Allure CLI не найден. Установите его: brew install allure")
        return

    report = session.config.rootpath / "allure-report"
    result = subprocess.run(
        [allure, "generate", str(results), "-o", str(report), "--clean"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        print(f"Не удалось создать Allure-отчёт: {result.stderr.strip()}")
    else:
        print(f"Allure-отчёт: {report}")
