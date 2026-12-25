
from datetime import date

import pytest

from database import get_employee
from rules import check_leave

AS_OF = date(2026, 12, 23)


@pytest.mark.parametrize("employee_id, tenure, eligible", [
    ("E001", 347, True),
    ("E002", 38, False),
    ("E003", 540, False),
    ("E004", 90, True),
])
def test_leave_eligibility(employee_id, tenure, eligible):
    result = check_leave(get_employee(employee_id), AS_OF)
    assert result["tenure"] == tenure
    assert result["eligible"] is eligible


def test_unknown_employee():
    assert get_employee("E999") is None
