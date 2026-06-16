from datetime import datetime

def get_weather(city: str) -> str:
    # Mock weather data
    weather_data = {
        "Hyderabad": "34°C Sunny",
        "Delhi": "38°C Hot",
        "Mumbai": "30°C Humid",
        "Bangalore": "28°C Cloudy",
        "Chennai": "35°C Rainy"
    }
    
    # Return weather if city exists, else default message
    return weather_data.get(city, "Weather data not available")

# Example usage
print(get_weather("Hyderabad"))  # Output: 34°C Sunny


def get_current_time() -> str:
    # Get current date and time
    now = datetime.now()
    # Format output
    return now.strftime("Current Date and Time: %Y-%m-%d %H:%M:%S")

# Example usage
print(get_current_time())

def unit_converter(value: float, from_unit: str, to_unit: str) -> str:
    # Conversion factors
    conversions = {
        ("km", "m"): 1000,
        ("m", "km"): 0.001,
        ("kg", "g"): 1000,
        ("g", "kg"): 0.001
    }
    
    # Perform conversion if available
    factor = conversions.get((from_unit, to_unit))
    if factor:
        result = value * factor
        return f"{value} {from_unit} = {result} {to_unit}"
    else:
        return "Conversion not supported"

# Example usage
print(unit_converter(10, "km", "m"))   # Output: 10 km = 10000 m
print(unit_converter(5000, "m", "km")) # Output: 5000 m = 5 km
print(unit_converter(2, "kg", "g"))    # Output: 2 kg = 2000 g


def calculate_bmi(weight: float, height: float) -> str:
    # BMI formula: weight (kg) / height^2 (m^2)
    bmi = weight / (height ** 2)
    
    # Determine category
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 24.9:
        category = "Normal weight"
    elif 25 <= bmi < 29.9:
        category = "Overweight"
    else:
        category = "Obese"
    
    return f"BMI: {bmi:.2f}, Category: {category}"

# Example usage
print(calculate_bmi(70, 1.75))  
# Output: BMI: 22.86, Category: Normal weight

