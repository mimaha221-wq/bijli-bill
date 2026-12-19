print("=== BIJLI BILL CALCULATOR ===")
print("=" * 40)

while True:
    previous = int(input("Previous Units batao: "))
    current = int(input("Current Units batao: "))
    
    units = current - previous
    print("\n--- RESULT ---")
    print(f"Units Used: {units}")
    
    if units <= 100:
        bill = units * 10
        print("Slab: 1-100 @ Rs 10")
    elif units <= 300:
        bill = units * 20
        print("Slab: 101-300 @ Rs 20")
    else:
        bill = units * 30
        print("Slab: 301+ @ Rs 30")
    
    print(f"TOTAL BILL: Rs {bill}")
    print("=" * 40)
    
    again = input("\nAgain? (y/n): ")
    if again.lower() != "y":
        break

print("Shukriya!")

