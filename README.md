<div align="center">

# 🏛️ Error Museum

**Nine common Python errors, each with code that breaks, the reason, and code that works.**

<a href="https://github.com/fifthdivisionghost/error-museum/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/error-museum/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-f97316?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-f97316?style=flat-square">

<img src="assets/demo.svg" alt="Error Museum running in a terminal">

</div>

## ✨ Features

- Raises each error for real and shows the name Python gives it
- Says whether Python finds the problem before or during the run
- Shows the family of each error, such as KeyError inside LookupError

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/error-museum.git
cd error-museum
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`Syntax and runtime errors` · `try / except / else` · `Exception families` · `Type conversion` · `raise`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`museum.py`](museum.py) | The exhibits, and code that runs them |
| [`test_museum.py`](test_museum.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
