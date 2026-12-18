"""
Stress and Strain Calculator
Mechanical Engineering Project

Units:
- Force: newtons (N)
- Cross-sectional area: square millimeters (mm^2)
- Original length: millimeters (mm)
- Young's modulus: megapascals (MPa = N/mm^2)

The program calculates:
1. Normal stress: sigma = F / A
2. Normal strain: epsilon = sigma / E
3. Elongation: delta_L = epsilon * L
"""

def get_positive_number(prompt):
    """Read a positive numerical value from the user."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a value greater than zero.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a numerical value.")


def calculate_stress(force, area):
    """Return normal stress in MPa (N/mm^2)."""
    return force / area


def calculate_strain(stress, youngs_modulus):
    """Return dimensionless normal strain."""
    return stress / youngs_modulus


def calculate_elongation(strain, original_length):
    """Return elongation in millimeters."""
    return strain * original_length


def main():
    print("=" * 48)
    print("       STRESS AND STRAIN CALCULATOR")
    print("          Mechanical Engineering")
    print("=" * 48)
    print("Enter all values using the units shown.\n")

    force = get_positive_number("Applied tensile force (N): ")
    area = get_positive_number("Cross-sectional area (mm^2): ")
    original_length = get_positive_number("Original length (mm): ")
    youngs_modulus = get_positive_number("Young's modulus (MPa): ")

    stress = calculate_stress(force, area)
    strain = calculate_strain(stress, youngs_modulus)
    elongation = calculate_elongation(strain, original_length)

    print("\n" + "-" * 48)
    print("                 RESULTS")
    print("-" * 48)
    print(f"Normal stress : {stress:.4f} MPa")
    print(f"Normal strain : {strain:.6f} (dimensionless)")
    print(f"Elongation    : {elongation:.4f} mm")
    print("-" * 48)


if __name__ == "__main__":
    main()
