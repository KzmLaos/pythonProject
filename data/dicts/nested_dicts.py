def short_pattern():
  pattern = {"sequence": "101", "ocurrences": 5}

  return pattern

def medium_pattern():
    pattern={"sequence": "111000", "ocurrences": 25}

    return pattern

def long_pattern():
    pattern = {"sequence": "110111011101", "ocurrences": 50}
    return pattern

def run():
    print("Analysing patterns...")
    patterns = {"short sequence": short_pattern(),
    "medium sequence": medium_pattern(),
    "long sequence": long_pattern()}
    for key, value in patterns.items():
        print(f"{key}: {value}")

run()






