# main.py
# Purpose: Demonstrate temperature conversions with formatted output.

# R1: Import celsius_to_fahrenheit and fahrenheit_to_celsius from converter.py.
from converter import celsius_to_fahrenheit, fahrenheit_to_celsius

# R4: Encapsulate execution logic inside if __name__ == '__main__': block.
if __name__ == '__main__':
    # R2: Test celsius_to_fahrenheit with sample values (0°C, 25°C, 100°C) and display formatted results.
    celsius_values = [0, 25, 100]
    print("Celsius to Fahrenheit Conversions:")
    for celsius in celsius_values:
        fahrenheit = celsius_to_fahrenheit(celsius)
        print(f"{celsius}°C is {fahrenheit:.2f}°F")

    # R3: Test fahrenheit_to_celsius with sample values (32°F, 77°F, 212°F) and display formatted results.
    fahrenheit_values = [32, 77, 212]
    print("\nFahrenheit to Celsius Conversions:")
    for fahrenheit in fahrenheit_values:
        celsius = fahrenheit_to_celsius(fahrenheit)
        print(f"{fahrenheit}°F is {celsius:.2f}°C")
