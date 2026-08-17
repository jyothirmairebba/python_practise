import json


def read_json_file(filename):
    with open(filename, "r") as file:
        data = json.load(file)

    print(data)


read_json_file("employees.json")