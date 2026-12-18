# Stress and Strain Calculator

## Project overview
This Python program is a simple mechanical engineering calculator. It calculates the normal stress, normal strain, and elongation of a straight member subjected to an axial tensile force, assuming linear-elastic material behavior and a uniform cross-section.

## Engineering problem
A straight member is subjected to an axial tensile force. Given the applied force, cross-sectional area, original length, and Young's modulus, calculate:

1. Normal stress.
2. Normal strain.
3. Change in length (elongation).

## Equations used

- **Normal stress:** `sigma = F / A`
- **Normal strain:** `epsilon = sigma / E`
- **Elongation:** `delta_L = epsilon * L`

Where:
- `F` = applied tensile force (N)
- `A` = cross-sectional area (mm^2)
- `E` = Young's modulus (MPa, equivalent to N/mm^2)
- `L` = original length (mm)
- `sigma` = normal stress (MPa)
- `epsilon` = normal strain (dimensionless)
- `delta_L` = elongation (mm)

## Requirements
- Python 3
- No external libraries are required.

## How to run
1. Make sure Python 3 is installed.
2. Open a terminal in the project folder.
3. Run:

```bash
python stress_strain_calculator.py
```

## Example run

```text
================================================
       STRESS AND STRAIN CALCULATOR
          Mechanical Engineering
================================================
Enter all values using the units shown.

Applied tensile force (N): 10000
Cross-sectional area (mm^2): 200
Original length (mm): 1000
Young's modulus (MPa): 200000

------------------------------------------------
                 RESULTS
------------------------------------------------
Normal stress : 50.0000 MPa
Normal strain : 0.000250 (dimensionless)
Elongation    : 0.2500 mm
------------------------------------------------
```

## Input validation
- All four inputs must be numerical values greater than zero.
- If the user enters text or a non-positive value, the program displays an error message and asks again.

## Assumptions and limitations
- The member is straight and has a uniform cross-sectional area.
- The force is axial and tensile.
- The material is homogeneous and behaves linearly elastically.
- Young's modulus is constant.
- The calculated elongation is based on the elementary axial deformation equation. The program does not check yielding, buckling, or failure.

## Files
- `stress_strain_calculator.py` — the Python source code.
- `README.md` — project explanation, equations, units, assumptions, and example output.
