
import matplotlib.pyplot as plt

print("ENVIRONMENTAL POLLUTION MONITORING")
print("-" * 45)

aqi = float(input("Enter Air Quality Index (AQI): "))
ph = float(input("Enter Water pH: "))
turbidity = float(input("Enter Water Turbidity (NTU): "))
oxygen = float(input("Enter Dissolved Oxygen (mg/L): "))
noise = float(input("Enter Noise Level (dB): "))

# AQI Classification
if aqi <= 50:
    aqi_status = "Good"
elif aqi <= 100:
    aqi_status = "Satisfactory"
elif aqi <= 200:
    aqi_status = "Moderate"
elif aqi <= 300:
    aqi_status = "Poor"
elif aqi <= 400:
    aqi_status = "Very Poor"
else:
    aqi_status = "Severe"

# Water pH Analysis
if 6.5 <= ph <= 8.5:
    ph_status = "Normal"
else:
    ph_status = "Outside Normal Range"

print("\nPOLLUTION REPORT")
print("-" * 45)
print("AQI Status:", aqi_status)
print("Water pH Status:", ph_status)
print("Turbidity:", turbidity, "NTU")
print("Dissolved Oxygen:", oxygen, "mg/L")
print("Noise Level:", noise, "dB")

# Basic parameter checks
print("\nPARAMETER ANALYSIS")
print("Water Turbidity:", "High" if turbidity > 5 else "Normal")
print("Dissolved Oxygen:", "Low" if oxygen < 5 else "Normal")
print("Noise Level:", "High" if noise > 55 else "Within entered limit")

# Identify highest normalized pollution indicator
scores = {
    "AQI": aqi / 500,
    "Turbidity": turbidity / 10,
    "Low Dissolved Oxygen": max(0, (5 - oxygen) / 5),
    "Noise": noise / 100
}

most_polluted = max(scores, key=scores.get)
print("\nMost Critical Parameter:", most_polluted)

print("\nPOLLUTION CONTROL MEASURES")
print("1. Plant more trees.")
print("2. Treat wastewater before discharge.")
print("3. Reduce vehicle emissions.")
print("4. Avoid unnecessary honking.")

# Graph
parameters = ["AQI", "Turbidity", "Dissolved Oxygen", "Noise"]
values = [aqi, turbidity, oxygen, noise]

plt.bar(parameters, values)
plt.title("Environmental Pollution Monitoring")
plt.xlabel("Parameters")
plt.ylabel("Measured Values")
plt.tight_layout()
plt.show()
