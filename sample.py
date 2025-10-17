import csv
import random

# Open CSV file to write
with open("expense_data.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["id", "food", "transport", "shopping", "bills", "total"])  # headers

    transport = 200  # starting value for transport

    for i in range(1, 201):  # generate 200 samples
        # Food is either 100 or 120
        food = random.choice([100, 120])
        
        # Transport decreases slightly or fluctuates
        transport_change = random.choice([-5, -2, 0, 2])
        transport = max(100, min(200, transport + transport_change))  # keep within range 100–200

        # Shopping is usually 0, sometimes between 100–200
        shopping = 0 if random.random() < 0.8 else random.randint(100, 200)  # 80% chance of being 0

        bills = 0  # always 0
        total = food + transport + shopping + bills

        writer.writerow([i, food, transport, shopping, bills, total])

print("✅ Generated 200 realistic expense samples in expense_data.csv")
