# Assignment 5: Rainwater Harvesting and Water Conservation Calculator

## Aim
To develop a Python program that calculates the amount of rainwater that can be harvested from a rooftop and determines how much of the annual water demand can be fulfilled.

## Features
- Takes rooftop area as input.
- Takes annual rainfall and collection efficiency.
- Calculates the total harvested rainwater.
- Calculates annual water demand based on family size.
- Determines the percentage of water demand fulfilled.
- Displays water conservation measures.
- Generates a bar graph comparing annual water demand and harvested rainwater.

## Formula Used

**1. Harvested Rainwater:**

V = (A × R × C) / 1000

Where:
- A = Rooftop Area (m²)
- R = Annual Rainfall (mm)
- C = Collection Efficiency (decimal value)

**2. Annual Water Demand:**

Annual Demand = Number of People × Daily Consumption × 365

**3. Demand Fulfilled:**

Percentage = (Harvested Water / Annual Demand) × 100

## Algorithm
1. Start the program.
2. Input rooftop area, annual rainfall and collection efficiency.
3. Input the number of family members and daily water consumption.
4. Calculate harvested rainwater.
5. Calculate annual water demand.
6. Calculate the percentage of demand fulfilled.
7. Display the results and conservation measures.
8. Generate a bar graph using Matplotlib.

## Sample Input

| Parameter | Value |
|---|---:|
| Rooftop Area | 100 m² |
| Annual Rainfall | 800 mm |
| Collection Efficiency | 80% |
| Family Members | 4 |
| Daily Consumption | 100 litres |

## Sample Output
- Harvested Water: 64 m³
- Harvested Water: 64,000 litres
- Annual Water Demand: 146,000 litres
- Demand Fulfilled: 43.84%

## Requirements
- Python 3
- Matplotlib

## How to Run
```bash
python main.py
```

## Output Screenshots
The output folder contains:
- `terminal_output.png` – Rainwater calculation report.
- `rainwater_graph.png` – Water demand comparison graph.

## Conclusion
The program calculates rainwater harvesting potential and compares it with annual water demand. It helps understand the importance of rainwater harvesting and water conservation.