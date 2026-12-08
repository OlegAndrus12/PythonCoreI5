"""Monthly utility bill from meter readings.

consumption(previous, current)       -> used units; ValueError if current < previous
service_cost(previous, current, rate) -> cost, 2 decimals
monthly_bill(readings, rates)        -> prints each service and returns the total
"""

# Example rates for the exercise, not current official tariffs.
RATES = {
    "electricity": 4.32,  # UAH per kWh
    "water": 30.00,  # UAH per m³
    "gas": 7.96,  # UAH per m³
}
UNITS = {"electricity": "kWh", "water": "m³", "gas": "m³"}


def consumption(previous, current):
    """How much was used between two meter readings."""
    if current < previous:
        # A meter never goes backwards: this is a typo, not a refund.
        raise ValueError(f"current reading {current} is less than previous {previous}")
    return current - previous


def service_cost(previous, current, rate):
    return round(consumption(previous, current) * rate, 2)


def monthly_bill(readings, rates):
    """Print one line per service and return the total."""
    total = 0
    for service, (previous, current) in readings.items():
        used = consumption(previous, current)
        cost = service_cost(previous, current, rates[service])
        total += cost
        print(f"{service}: {used} {UNITS[service]} x {rates[service]} = {cost:.2f} UAH")
    total = round(total, 2)
    print(f"TOTAL: {total:.2f} UAH")
    return total


november = {
    "electricity": (10250, 10437),
    "water": (512, 519),
    "gas": (3301, 3342),
}
monthly_bill(november, RATES)