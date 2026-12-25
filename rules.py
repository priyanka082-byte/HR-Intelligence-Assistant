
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
        reason = "Minimum 90 days not completed"

    else:
        eligible = False
        reason = "No leave balance available"

    return {
        "eligible": eligible,
        "tenure": tenure,
        "balance": balance,
        "reason": reason
    }
