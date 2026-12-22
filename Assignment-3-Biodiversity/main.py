
import matplotlib.pyplot as plt

print("BIODIVERSITY ASSESSMENT AND CONSERVATION")
print("-" * 50)

species = ["Tiger", "Elephant", "Peacock", "Deer", "Red Panda"]
status = ["Endangered", "Endangered", "Common", "Common", "Endemic"]

population = []

for name in species:
    count = int(input(f"Enter population of {name}: "))
    population.append(count)

total_species = len(species)
total_population = sum(population)

print("\nBIODIVERSITY REPORT")
print("-" * 60)
print(f"{'Species':<15}{'Population':<15}{'Status'}")

for i in range(total_species):
    print(f"{species[i]:<15}{population[i]:<15}{status[i]}")

lowest = population.index(min(population))
endangered_count = status.count("Endangered")
endangered_percentage = (endangered_count / total_species) * 100

print("\nTotal Species:", total_species)
print("Total Population:", total_population)
print("Lowest Population Species:", species[lowest])
print("Endangered Species Percentage:", endangered_percentage, "%")

print("\nCONSERVATION MEASURES")
print("1. Protect natural habitats.")
print("2. Stop illegal hunting.")
print("3. Create wildlife sanctuaries.")
print("4. Spread environmental awareness.")

plt.bar(species, population)
plt.title("Species Population Analysis")
plt.xlabel("Species")
plt.ylabel("Population")
plt.tight_layout()
plt.show()
