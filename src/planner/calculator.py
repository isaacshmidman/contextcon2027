"""The money math. Agents call these functions instead of doing arithmetic themselves."""


def left_to_assign(household):
    """Monthly money left after spending and minimum debt payments."""
    income = sum(household["monthly_income"].values())
    spending = sum(household["monthly_spending"].values())
    minimums = sum(debt["minimum_payment"] for debt in household["debts"].values())
    return income - spending - minimums


def months_to_pay_off(balance, annual_rate, monthly_payment):
    """Number of payments needed to clear a debt, with interest added monthly."""
    if balance <= 0:
        return 0
    if monthly_payment <= balance * annual_rate / 12:
        raise ValueError("The payment does not cover the interest, so the debt never ends")
    months = 0
    while round(balance, 2) > 0:
        balance += balance * annual_rate / 12
        balance -= min(monthly_payment, balance)
        months += 1
    return months


def income_lost(monthly_income, months):
    return monthly_income * months


def fund_after(starting_balance, monthly_deposits):
    """Fund balance after a list of monthly deposits. Interest is ignored."""
    return starting_balance + sum(monthly_deposits)
