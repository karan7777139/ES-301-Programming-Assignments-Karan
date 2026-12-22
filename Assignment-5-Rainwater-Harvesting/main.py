
print("RAINWATER HARVESTING AND WATER CONSERVATION")
print("-" * 50)

area = float(input("Enter rooftop area (m²): "))
rainfall = float(input("Enter annual rainfall (mm): "))
efficiency = float(input("Enter collection efficiency (%): "))

people = int(input("Enter number of family members: "))
daily_use = float(input("Enter daily water consumption per person (litres): "))

# Calculate harvested rainwater
harvested = (area * rainfall * (efficiency / 100)) / 1000

# Convert cubic metres into litres
harvested_litres = harvested * 1000

# Calculate annual water demand
annual_demand = people * daily_use * 365

# Calculate demand fulfilled
if annual_demand > 0:
    percentage = (harvested_litres / annual_demand) * 100
else:
    percentage = 0

print("\nRAINWATER HARVESTING REPORT")
print("-" * 45)

print("Harvested Water:", round(harvested, 2), "m³")
print("Harvested Water:", round(harvested_litres, 2), "litres")
print("Annual Water Demand:", round(annual_demand, 2), "litres")
print("Demand Fulfilled:", round(percentage, 2), "%")

print("\nWATER CONSERVATION MEASURES")
print("1. Install rooftop rainwater collection systems.")
print("2. Store rainwater in tanks.")
print("3. Reuse water for gardening.")
print("4. Repair leaking taps and pipes.")

print("\nThank you for using the calculator!")

import matplotlib.pyplot as plt

labels = ["Annual Demand", "Harvested Water"]
values = [annual_demand, harvested_litres]

plt.bar(labels, values)
plt.title("Rainwater Harvesting Analysis")
plt.xlabel("Water Categories")
plt.ylabel("Water (Litres)")
plt.tight_layout()
plt.show()
