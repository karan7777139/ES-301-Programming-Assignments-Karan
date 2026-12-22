
import matplotlib.pyplot as plt

print("RENEWABLE ENERGY ANALYSIS")
print("-" * 40)

# Energy sources
sources = ["Coal", "Petroleum", "Solar", "Wind", "Biomass"]
renewable = ["No", "No", "Yes", "Yes", "Yes"]

energy = []

# Input energy production
for source in sources:
    value = float(input(f"Enter energy produced by {source} (MW): "))
    energy.append(value)

# Total energy
total = sum(energy)

if total <= 0:
    print("Total energy must be greater than zero.")
else:
    print("\nENERGY DISTRIBUTION REPORT")
    print("-" * 65)
    print(f"{'Source':<15}{'Energy':<15}{'Percentage':<15}{'Type'}")

    for i in range(len(sources)):
        percentage = (energy[i] / total) * 100
        category = "Renewable" if renewable[i] == "Yes" else "Non-renewable"

        print(f"{sources[i]:<15}{energy[i]:<15.2f}"
              f"{percentage:<15.2f}{category}")

    # Maximum energy source
    maximum = energy.index(max(energy))
    print("\nTotal Energy:", total, "MW")
    print("Maximum Energy Source:", sources[maximum])

    # Bar graph
    plt.bar(sources, energy)
    plt.title("Energy Production Analysis")
    plt.xlabel("Energy Sources")
    plt.ylabel("Energy Production (MW)")
    plt.tight_layout()
    plt.show()

    # Pie chart
    plt.pie(energy, labels=sources, autopct="%1.1f%%")
    plt.title("Energy Contribution")
    plt.show()
