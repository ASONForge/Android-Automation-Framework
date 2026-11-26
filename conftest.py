
import pytest
from utilities.driver_factory import create_driver


@pytest.fixture
def driver():
    driver = create_driver()
    # driver.activate_app("com.crrepa.band.zerofit")

    yield driver

    driver.quit()


# Runs after each successful BDD step
def pytest_bdd_after_step(request, feature, scenario, step, step_func, step_func_args):
    print(f"\n[PASS] {step.keyword} {step.name}")


# Runs when a BDD step fails
def pytest_bdd_step_error(request, feature, scenario, step, step_func, step_func_args, exception):
    print(f"\n[FAIL] {step.keyword} {step.name}")
    print(f"Reason: {exception}")


# Runs after the scenario
def pytest_bdd_after_scenario(request, feature, scenario):
    print(f"\nSCENARIO COMPLETED: {scenario.name}")
