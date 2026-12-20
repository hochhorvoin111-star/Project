"""
Practice 5: Temperature Converter
Goal: practice static methods and math operations in OOP.
Formulas:
  F = (9/5) x C + 32
  C = (5/9) x (F - 32)
  K = C + 273.15
"""

class Temperature:
    """A class with utility methods to convert temperatures."""

    @staticmethod
    def celsius_to_fahrenheit(celsius):
        """Convert Celsius to Fahrenheit."""
        return (9 / 5) * celsius + 32

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        """Convert Fahrenheit to Celsius."""
        return (5 / 9) * (fahrenheit - 32)

    @staticmethod
    def celsius_to_kelvin(celsius):
        """Convert Celsius to Kelvin (rounded to 2 decimals)."""
        return round(celsius + 273.15, 2)


# Test with different temperatures
# We call the static methods directly from the class (no object needed)
for c in (25, 0, 100, -40):
    print(f"Celsius : {c}")
    print(f"Fahrenheit : {Temperature.celsius_to_fahrenheit(c)}")
    print(f"Kelvin : {Temperature.celsius_to_kelvin(c)}")
    print()

# Test Fahrenheit -> Celsius
print(f"77 F in Celsius : {Temperature.fahrenheit_to_celsius(77)}")