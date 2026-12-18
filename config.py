base_url = "https://restful-booker.herokuapp.com"
import json

def read_json(file_name):
    with open(file_name) as json_file:
        data = json.load(json_file)
        return data