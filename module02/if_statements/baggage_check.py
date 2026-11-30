"""Airport baggage check-in.

- Over 32 kg or over 203 cm (L+W+H): refused, goes as cargo.
- Allowance: economy 23 kg, business 32 kg. Over it: +50 EUR.
- Over 158 cm: +75 EUR. Both fees can apply.

economy, 27 kg, 170 cm -> Accepted. Extra fee: 125 EUR
business, 35 kg        -> Refused: this bag has to travel as cargo.
"""

ticket_class = input("Ticket class (economy/business): ").strip().lower()
weight_kg = float(input("Bag weight, kg: "))
length_cm = int(input("Length, cm: "))
width_cm = int(input("Width, cm: "))
height_cm = int(input("Height, cm: "))
size_cm = length_cm + width_cm + height_cm

MAX_WEIGHT_KG = 32
MAX_SIZE_CM = 203
STANDARD_SIZE_CM = 158
OVERWEIGHT_FEE = 50  # EUR
OVERSIZE_FEE = 75  # EUR

if ticket_class not in ("economy", "business"):
    print("Unknown ticket class.")
elif weight_kg > MAX_WEIGHT_KG or size_cm > MAX_SIZE_CM:
    print("Refused: this bag has to travel as cargo.")
else:
    allowance_kg = 32 if ticket_class == "business" else 23
    fee = 0

    # Two independent `if`s: a bag can be both too heavy AND too big.
    # With `elif` the second fee would silently be skipped.
    if weight_kg > allowance_kg:
        fee += OVERWEIGHT_FEE
        print(f"Overweight: {round(weight_kg - allowance_kg, 1)} kg over the {allowance_kg} kg allowance (+{OVERWEIGHT_FEE} EUR)")
    if size_cm > STANDARD_SIZE_CM:
        fee += OVERSIZE_FEE
        print(f"Oversize: {size_cm} cm, the standard is {STANDARD_SIZE_CM} cm (+{OVERSIZE_FEE} EUR)")

    if fee == 0:
        print("Accepted. No extra fees.")
    else:
        print(f"Accepted. Extra fee: {fee} EUR")
