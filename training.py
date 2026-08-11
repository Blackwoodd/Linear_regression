import csv
import json
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data.csv"
MODEL_FILE = BASE_DIR / "model.json"

def save_model(theta0, theta1):
    with open(MODEL_FILE, "w") as f:
        json.dump({"theta0": theta0, "theta1": theta1}, f)

def linear_regression(filename):
    learning_rate = 0.1
    theta0 = 0
    theta1 = 0
    nb_iterations = 1000
    with open (filename, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = list(reader)
        m = len(data)
        for row in data:
            row["km"] = float(row["km"]) / 100000
        for i in range(nb_iterations):
            sum_error = 0
            sum_error2 = 0
            for row in data:
                estimatePrice = theta0 + (theta1 * float(row["km"]))
                erreur = estimatePrice - float(row["price"])
                sum_error += erreur
                sum_error2 += erreur * float(row["km"])
            tmpTheta0 = learning_rate * ((1 / m) * sum_error)
            tmpTheta1 = learning_rate * ((1 / m) * sum_error2)
            theta0 = theta0 - (tmpTheta0)
            theta1 = theta1 - (tmpTheta1)
    theta0_reel = theta0
    theta1_reel = theta1 / 100000
    return (theta0_reel, theta1_reel)

if __name__ == "__main__":
    if not os.path.isfile(DATA_FILE):
        print("Erreur : Le fichier 'data.csv' est introuvable.")
        exit(1)
    theta0, theta1 = linear_regression(DATA_FILE)
    save_model(theta0, theta1)
