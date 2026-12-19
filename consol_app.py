from bijli_logic import *

print("=== BIJLI BILL CALCULATOR ===")
while True:
    units = 0
    for name, watts in APPLIANCES.items():
        hours = float(input(f"{name} hours per day: "))
        units += monthly_units(watts, hours)
    bill = total_bill(units)
    print("Units this month:", units)
    print(usage_level(units))
    for rate, used, cost in breakdown(units):
        if used > 0:
            print(f" {used} units x Rs {rate} = Rs {cost}")
    print("Fixed charge: Rs", bill["fixed"])
    print("Tax: Rs", bill["tax"])
    print("TOTAL BILL: Rs", bill["total"])
    if input("Again? (y/n): ") != "y":
        break
