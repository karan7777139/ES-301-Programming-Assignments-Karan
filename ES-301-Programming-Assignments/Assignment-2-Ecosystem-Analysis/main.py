
import matplotlib.pyplot as plt

print("ECOSYSTEM ANALYSIS - ENERGY FLOW")
print("-" * 45)

ecosystems = {}

for name in ["Forest", "Grassland"]:
    print(f"\nEnter details for {name} Ecosystem")
    producer = float(input("Enter initial producer energy (kJ): "))

    if producer <= 0:
        print("Energy must be greater than zero.")
        continue

    primary = producer * 0.10
    secondary = primary * 0.10
    tertiary = secondary * 0.10

    ecosystems[name] = [
        producer, primary, secondary, tertiary
    ]

    print("\nEnergy Distribution")
    print("Producer:", producer, "kJ")
    print("Primary Consumer:", primary, "kJ")
    print("Secondary Consumer:", secondary, "kJ")
    print("Tertiary Consumer:", tertiary, "kJ")

    print("\nEnergy Lost")
    print("Producer to Primary:", producer - primary, "kJ")
    print("Primary to Secondary:", primary - secondary, "kJ")
    print("Secondary to Tertiary:", secondary - tertiary, "kJ")

if ecosystems:
    levels = [
        "Producer", "Primary",
        "Secondary", "Tertiary"
    ]

    for name, values in ecosystems.items():
        plt.plot(levels, values, marker="o", label=name)

    plt.title("Energy Flow in Ecosystems")
    plt.xlabel("Trophic Levels")
    plt.ylabel("Energy (kJ)")
    plt.legend()
    plt.grid(True)
    plt.show()
