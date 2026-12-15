"""
unit_converter_pedant.py
Converts units correctly, then immediately questions why you need to know.
"""

CONVERSIONS = {
    ("km", "miles"): 0.621371,
    ("miles", "km"): 1.60934,
    ("kg", "lbs"): 2.20462,
    ("lbs", "kg"): 0.453592,
    ("celsius", "fahrenheit"): lambda c: (c * 9/5) + 32,
    ("fahrenheit", "celsius"): lambda f: (f - 32) * 5/9,
    ("cups", "liters"): 0.236588,
    ("liters", "cups"): 4.22675,
    ("furlongs", "meters"): 201.168,
    ("meters", "furlongs"): 0.00497097,
}

UNSOLICITED_OPINIONS = {
    "km": "A perfectly rational unit that the entire world uses.",
    "miles": "A unit kept alive purely by stubbornness and road signs.",
    "celsius": "Based on water. Sensible. Zero is cold, 100 is boiling. Elegant.",
    "fahrenheit": "Based on... brine and armpit temperature? Bold choice.",
    "furlongs": "Ah, you're measuring something important, like horse racing distances.",
    "liters": "Excellent. Hydration unit of champions.",
    "cups": "Technically a volume, primarily a vibe.",
}

def convert(value: float, from_unit: str, to_unit: str) -> str:
    key = (from_unit.lower(), to_unit.lower())
    if key not in CONVERSIONS:
        return f"I don't know how to convert {from_unit} to {to_unit}. Consider using a system where this matters."
    
    conv = CONVERSIONS[key]
    result = conv(value) if callable(conv) else value * conv
    
    opinion = UNSOLICITED_OPINIONS.get(from_unit.lower(), "")
    return f"{value} {from_unit} = {result:.4f} {to_unit}. {opinion}"


if __name__ == "__main__":
    tests = [
        (100, "km", "miles"),
        (70, "kg", "lbs"),
        (100, "celsius", "fahrenheit"),
        (5, "furlongs", "meters"),
        (2, "cups", "liters"),
    ]
    for val, f, t in tests:
        print(convert(val, f, t))
        print()
