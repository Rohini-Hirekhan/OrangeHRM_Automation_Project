from test_cases.conftest import init_driver
import pytest

@pytest.mark.usefixtures("init_driver")
class BaseTest:
    pass

