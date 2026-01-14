import json
import os

def load_json_data(file_path, case_key=None):
    """
    Load data from a JSON file.
    - If index is given, return data[index]
    - If key is given, return data[key]
    - Else return full data list
    """
    full_path = os.path.join(os.path.dirname(__file__), "..", file_path)
    with open(full_path) as f:
        data = json.load(f)
        if case_key:
            return data[case_key]
        return data

