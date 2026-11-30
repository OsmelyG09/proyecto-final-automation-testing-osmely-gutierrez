import csv
import json
import os

# JSON para casos de login (positivos y negativos) y un CSV para datos de checkout, demostrando manejo de ambos formatos externos.
def load_json_data(file_path):
    abs_path = os.path.abspath(file_path)
    with open(abs_path, mode="r", encoding="utf-8") as file:
        return json.load(file)

def load_csv_data(file_path):
    abs_path = os.path.abspath(file_path)
    with open(abs_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)