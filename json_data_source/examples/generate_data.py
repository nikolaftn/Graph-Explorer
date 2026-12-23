import json
from pathlib import Path


def generate_employee(employee_id: int, level: int, max_level: int):
    employee = {
        "@id": str(employee_id),
        "name": f"Employee {employee_id}",
        "level": level,
        "age": 20 + employee_id % 40,
        "salary": 1000 + employee_id * 10
    }

    if level < max_level:
        employee["team"] = [
            generate_employee(
                employee_id * 2,
                level + 1,
                max_level
            ),
            generate_employee(
                employee_id * 2 + 1,
                level + 1,
                max_level
            )
        ]

    return employee


def main():
    directory = Path(__file__).resolve().parent
    data = generate_employee(1, 0, 7)

    with (directory / "employees.json").open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
        file.write("\n")

    last_employee = data
    while "team" in last_employee:
        last_employee = last_employee["team"][1]
    last_employee["mentor"] = {"@ref": data["@id"]}

    with (directory / "employees_cyclic.json").open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
        file.write("\n")


if __name__ == "__main__":
    main()
