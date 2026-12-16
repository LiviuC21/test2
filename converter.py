def celsius_to_fahrenheit(celsius: float) -> float:
    if not isinstance(celsius, (int, float)):
        raise TypeError("Input must be an integer or float")
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit: float) -> float:
    if not isinstance(fahrenheit, (int, float)):
        raise TypeError("Input must be an integer or float")
    return (fahrenheit - 32) * 5/9
