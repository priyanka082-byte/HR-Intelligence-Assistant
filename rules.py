
import re
from datetime import date

MIN_DAYS = 90
MIN_BALANCE = 1


def check_leave(employee, as_of):
    joined = date.fromisoformat(employee["joining_date"])
    balance = employee["leave_balance"]

    tenure = (as_of - joined).days

    if tenure >= MIN_DAYS and balance >= MIN_BALANCE:
        eligible = True
        reason = "Eligible for paid leave"

    elif tenure < MIN_DAYS:
        eligible = False
        reason = f"Minimum {MIN_DAYS} days not completed"

    else:
        eligible = False
        reason = "No leave balance available"

    return {
        "eligible": eligible,
        "tenure": tenure,
        "balance": balance,
        "reason": reason
    }


def mentions_other_employee(question, employee_id):
    found = re.findall(r"\bE[\s-]?(\d{3})\b", question.upper())
    return any("E" + number != employee_id for number in found)
