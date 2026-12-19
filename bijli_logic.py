# appliance: watts
APPLIANCES = {"AC": 1500, "Fan": 75, "Fridge": 150, "Bulbs": 60, "TV": 100}
SLABS = [(100, 10), (100, 15), (100, 20)]
ABOVE_RATE = 28
FIXED = 150
TAX_RATE = 0.17

def monthly_units(watts, hours, days=30):
    return round(watts * hours * days / 1000)

def usage_level(units):
    if units <= 100:
        return "Light user - well done!"
    elif units <= 200:
        return "Normal home"
    elif units <= 300:
        return "Heavy - switch off the AC!"
    else:
        return "Bill bomb! Check the AC"

def breakdown(units):
    rows = []
    left = units
    for size, rate in SLABS:
        used = min(left, size)
        rows.append((rate, used, used * rate))
        left -= used
    rows.append((ABOVE_RATE, left, left * ABOVE_RATE))
    return rows

def total_bill(units):
    energy = 0
    for rate, used, cost in breakdown(units):
        energy += cost
    tax = (energy + FIXED) * TAX_RATE
    return {"energy": energy, "fixed": FIXED, "tax": round(tax), "total": round(energy + FIXED + tax)}
