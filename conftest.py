import pytest
from utils.driver_factory import get_driver
from utils.excel_report import ExcelReport

report = ExcelReport()

@pytest.fixture
def driver(request):
    driver = get_driver(headless=False)
    yield driver

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        driver.save_screenshot(f"{request.node.name}_failure.png")
        report.write_result(request.node.name, "FAIL")
    else:
        report.write_result(request.node.name, "PASS")

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


def pytest_sessionfinish(session, exitstatus):
    report.save()
