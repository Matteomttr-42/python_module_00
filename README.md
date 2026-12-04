*This project has been created as part of the curriculum by `mamatter`.*

# Growing Code

**Python Fundamentals Through Garden Data**

## Description

Growing Code is an introductory Python project (version 3.0). Its goal is to
teach the fundamental syntax and semantics of Python through small,
real-world scenarios based on community garden data.

The project is made of eight exercises (0 to 7). Each exercise builds on the
previous one and introduces a new core concept: output, input, arithmetic,
conditions, loops, recursion, and type annotations.

## Requirements

- Python 3.10 or higher
- `flake8` (code style linter)
- `mypy` (static type checker, required for exercise 7)

Install the tools with:

```bash
pip install flake8 mypy
```

## Project Structure

```
.
├── README.md
├── main.py                 # Helper tool provided with the subject
├── ex0/
│   └── ft_hello_garden.py
├── ex1/
│   └── ft_garden_name.py
├── ex2/
│   └── ft_plot_area.py
├── ex3/
│   └── ft_harvest_total.py
├── ex4/
│   └── ft_plant_age.py
├── ex5/
│   └── ft_water_reminder.py
├── ex6/
│   ├── ft_count_harvest_iterative.py
│   └── ft_count_harvest_recursive.py
└── ex7/
    └── ft_seed_inventory.py
```

## Exercises Overview

| Ex. | Function | Concept Practiced | Authorized |
|-----|----------|-------------------|------------|
| 0 | `ft_hello_garden` | Defining a function, displaying output | `print()` |
| 1 | `ft_garden_name` | Reading user input, string output | `input()`, `print()` |
| 2 | `ft_plot_area` | Type conversion, arithmetic expressions | `input()`, `int()`, `print()` |
| 3 | `ft_harvest_total` | Variables and addition | `input()`, `int()`, `print()` |
| 4 | `ft_plant_age` | Conditions (`if` / `else`), strict comparison | `input()`, `int()`, `print()` |
| 5 | `ft_water_reminder` | Conditions with a threshold | `input()`, `int()`, `print()` |
| 6 | `ft_count_harvest_iterative`, `ft_count_harvest_recursive` | Loops and recursion | `input()`, `int()`, `print()`, `range()`, helper functions |
| 7 | `ft_seed_inventory` | Type hints, string methods, multiple branches | `print()`, string methods |

## Usage

Copy `main.py` into the folder that contains the exercise file you want to
test, then run:

```bash
python3 main.py
```

The helper imports your functions automatically and lets you test one
exercise or all of them. Make sure the exercise files are in the same folder
as `main.py`.

## Coding Standards

- Python 3.10+ only.
- The code must respect the `flake8` standards.
- One exercise per file, and only the requested function(s) in each file.
- Function names must match the subject exactly.
- No `if __name__ == "__main__":` block and no code outside functions.
- No input validation is required unless the subject says so. Behavior for
  negative or invalid values is undefined.
- Type hints are optional (but recommended) for exercises 0 to 6, and
  **required** for exercise 7.

## Checking Your Work

Run the linter on all files:

```bash
flake8 .
```

Run the type checker on exercise 7:

```bash
mypy ex7/ft_seed_inventory.py
```

## Resources

- [Python official tutorial](https://docs.python.org/3/tutorial/)
- [Python built-in functions](https://docs.python.org/3/library/functions.html)
- [Python string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 484 – Type Hints](https://peps.python.org/pep-0484/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI was used as a learning assistant only, for explanations and examples of
concepts. All code was written, tested, and reviewed by the author, who is
able to explain every line during the evaluation.

## Author

`Matteo` – `mamatter`
