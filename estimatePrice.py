import json
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_FILE = BASE_DIR / "model.json"

def load_model(filename):
    if not os.path.isfile(filename):
        return 0, 0
    with open(filename, "r") as f:
        model = json.load(f)
        return model["theta0"], model["theta1"]

def estimatePrice(theta0, theta1, mileage):
    estimatePrice = theta0 + (theta1 * float(mileage))
    return (estimatePrice)

if __name__ == "__main__":
    theta0, theta1 = load_model(MODEL_FILE)
    try:
        input_user = float(input("Give me a km value to predict the price: "))
        if input_user < 0:
            raise ValueError("Mileage cannot be negative.")

        estimated_price = estimatePrice(theta0, theta1, input_user)
        print(f"The value of the car is approximately {estimated_price:.0f} €")
    except ValueError as error:
        print(f"Error: {error}")
