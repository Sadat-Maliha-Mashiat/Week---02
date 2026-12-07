name = input("Enter your name:")
total_units = int(input("Enter the total number of units consumed:"))

unit_cost = 0

if total_units < 0:
    print("Invalid input! Total units consumed cannot be negative.")

else:
    if total_units >= 1 and total_units <= 75:
        unit_cost = total_units * 5

    elif total_units >= 76 and total_units <= 200:
        unit_cost = (75 * 5) + ((total_units - 75) * 7)

    elif total_units >= 201 and total_units <= 300:
        unit_cost = (75 * 5) + (125 * 7) + ((total_units - 200) * 8)

    elif total_units > 300:
        unit_cost = (75 * 5) + (125 * 7) + (100 * 8) + ((total_units - 300) * 10)

    demand_charge = 50
    vat = (unit_cost + demand_charge) * 0.05
    total_bill = unit_cost + demand_charge + vat

    print(f"Name: {name}")
    print(f"Total Units Consumed: {total_units}")
    print(f"Unit Cost: {unit_cost:.2f}")
    print(f"Demand Charge: {demand_charge}")
    print(f"VAT: {vat:.2f}")
    print(f"Total Bill: {total_bill:.2f}")
