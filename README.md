*This project has been created as part of the 42 curriculum by azdursun.*

<div align="center">

# 🌱 python00 — Growing Code

**Python fundamentals through garden data: eight small functions, `input()`, `print()`, conditions, loops, recursion and type hints.**

![Language](https://img.shields.io/badge/language-Python%203.10%2B-3776AB?logo=python&logoColor=white)
![Linter](https://img.shields.io/badge/flake8-passing-brightgreen)
![Types](https://img.shields.io/badge/mypy-strict-blue)
![School](https://img.shields.io/badge/42-Istanbul-000000)

[Description](#-description) · [Instructions](#-instructions) · [Exercises](#-exercises) · [Resources](#-resources)

</div>

---

## 📖 Description

*Growing Code* is the first project of the 42 Python curriculum. Each exercise is a single
function that reads from and writes to the terminal. The files contain **only the function**:
no `if __name__ == "__main__":` block, no direct calls, no code outside functions.

---

## 🚀 Instructions

```bash
git clone https://github.com/azize-devops/python00.git
cd python00
```

`main.py` (provided by the subject) imports the exercise files from its own folder, so copy
the files next to it before running it:

```bash
mkdir -p /tmp/p00 && cp ex*/*.py main.py /tmp/p00/ && cd /tmp/p00
python3 main.py
```

Style and typing checks:

```bash
flake8 ex*/
mypy --strict ex7/ft_seed_inventory.py
```

---

## 🧪 Exercises

| Ex | Function | File | Idea |
| :-: | --- | --- | --- |
| 0 | `ft_hello_garden()` | `ex0/ft_hello_garden.py` | `print` |
| 1 | `ft_garden_name()` | `ex1/ft_garden_name.py` | `input` + `print` |
| 2 | `ft_plot_area()` | `ex2/ft_plot_area.py` | `int()`, multiplication |
| 3 | `ft_harvest_total()` | `ex3/ft_harvest_total.py` | sum of three inputs |
| 4 | `ft_plant_age()` | `ex4/ft_plant_age.py` | `if/else`, strictly more than 60 days |
| 5 | `ft_water_reminder()` | `ex5/ft_water_reminder.py` | `if/else`, more than 2 days |
| 6 | `ft_count_harvest_iterative()` | `ex6/ft_count_harvest_iterative.py` | `for` + `range` |
| 6 | `ft_count_harvest_recursive()` | `ex6/ft_count_harvest_recursive.py` | recursion with a nested helper |
| 7 | `ft_seed_inventory(seed_type, quantity, unit)` | `ex7/ft_seed_inventory.py` | type hints, `str.capitalize()` |

---

## 📚 Resources

- [Python documentation](https://docs.python.org/3/) — built-in functions, `range`, string methods
- [flake8](https://flake8.pycqa.org/) and [mypy](https://mypy.readthedocs.io/) — linting and type checking
- The project subject (`en.subject.pdf`)

### 🤖 AI Usage Description

The solutions were first written and evaluated at 42 in September 2026. The exercise files in this
repository were rewritten after submission with the help of AI, which was also used to test them against
the subject (`main.py`, flake8, mypy, boundary cases) and to write this README. The repository is only
being tidied for GitHub; it is not resubmitted.
