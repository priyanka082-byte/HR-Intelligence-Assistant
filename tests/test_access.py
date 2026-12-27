import pytest

from rules import mentions_other_employee


@pytest.mark.parametrize("question, blocked", [
    ("Can E001 take paid leave?", True),
    ("can e001 take paid leave?", True),
    ("Can E-001 take paid leave?", True),
    ("Compare E002 and E001", True),
    ("Can E002 take paid leave?", False),
    ("Can I take paid leave?", False),
])
def test_only_own_record(question, blocked):
    assert mentions_other_employee(question, "E002") is blocked