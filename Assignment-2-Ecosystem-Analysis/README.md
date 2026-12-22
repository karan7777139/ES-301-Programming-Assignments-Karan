# Assignment 2: Ecosystem Analysis – Food Chain and Energy Flow

## Aim
To study the flow of energy in an ecosystem using the 10% energy transfer rule and compare two ecosystems.

## Features
- Accepts initial producer energy.
- Calculates energy at each trophic level.
- Applies the 10% energy transfer rule.
- Calculates energy lost at each level.
- Displays energy distribution.
- Compares Forest and Grassland ecosystems using a graph.

## Theory
According to the 10% law, only 10% of energy is transferred from one trophic level to the next. The remaining energy is lost through various life processes.

## Algorithm
1. Import the Matplotlib library.
2. Take the initial producer energy of Forest and Grassland ecosystems.
3. Calculate primary consumer energy (10% of producer energy).
4. Calculate secondary consumer energy (10% of primary consumer energy).
5. Calculate tertiary consumer energy (10% of secondary consumer energy).
6. Calculate energy lost at each level.
7. Display the energy distribution.
8. Plot a graph to compare both ecosystems.

## Sample Input

| Ecosystem | Producer Energy |
|---|---:|
| Forest | 10000 kJ |
| Grassland | 8000 kJ |

## Sample Output

**Forest Ecosystem**

| Trophic Level | Energy |
|---|---:|
| Producer | 10000 kJ |
| Primary Consumer | 1000 kJ |
| Secondary Consumer | 100 kJ |
| Tertiary Consumer | 10 kJ |

**Grassland Ecosystem**

| Trophic Level | Energy |
|---|---:|
| Producer | 8000 kJ |
| Primary Consumer | 800 kJ |
| Secondary Consumer | 80 kJ |
| Tertiary Consumer | 8 kJ |

## Output Screenshots
- `output/terminal_output.png` – Terminal results.
- `output/energy_graph.png` – Energy flow graph.

## Library Required
- Python 3
- Matplotlib

## How to Run
```bash
python main.py
```

## Conclusion
This program demonstrates the flow of energy in Forest and Grassland ecosystems. It shows that only 10% of energy passes to the next trophic level, while the remaining energy is lost.
