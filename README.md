# Thinking in Python

Code from a Python course I taught between September 2025 and June 2026. It starts with a first `print` and ends with object-oriented design, unit testing and regular expressions.

The examples are short, so each file shows one idea. Some comments are in Arabic.

## Lessons

Lessons 7 and 25 have no code here.

### First steps

| Lesson | Topics |
| --- | --- |
| [1](Lesson_1) | Input and output, data types, type conversion |
| [2](Lesson_2) | f-strings, arithmetic, operator precedence |
| [3](Lesson_3) | Conditions, in and is, string formatting |
| [4](lesson_4) | if, elif and else, lists, the random module |
| [5](lesson_5) | for loops, range, working through lists |
| [6](lesson_6) | Functions, pure and impure functions, recursion |
| [8](lesson_8) | Dictionaries, 2D lists, sorting, default parameters |

### Objects and functions

| Lesson | Topics |
| --- | --- |
| [9](lesson_9) | Classes and objects, modules, drawing with turtle |
| [10](lesson_10) | Getters, setters and magic methods, tuples |
| [11](lesson_11) | Abstraction, encapsulation, higher-order functions |
| [12](lesson_12) | Lambdas, nested functions, ternary expressions, while loops |
| [13](lesson_13) | Functions as objects, min and max with a key |
| [14](lesson_14) | Inheritance, polymorphism, multiple inheritance and the MRO |
| [15](lesson_15) | Decorators |
| [16](lesson_16) | Abstract classes, duck typing |
| [17](lesson_17) | Association, aggregation, composition, interfaces |
| [18](lesson_18) | Instance, class and static methods |

### Writing reliable code

| Lesson | Topics |
| --- | --- |
| [19](lesson_19) | List comprehensions, map and filter, first exceptions |
| [20](lesson_20) | Exceptions in depth, introduction to unit testing |
| [21](lesson_21) | Unit testing a calculator with unittest |
| [22](lesson_22) | Importing and testing your own module |
| [23](lesson_23) | Testing with pytest |
| [24](lesson_24) | Docstrings, introduction to regular expressions |
| [26](lesson_26) | Regular expressions: finding email addresses |

## How to run the code

You need Python 3. Run any file from inside its lesson folder:

```bash
cd lesson_9
python classes_and_objects.py
```

To run the tests:

```bash
cd lesson_21
python -m unittest -v
```

Lesson 23 uses pytest instead:

```bash
pip install pytest
cd lesson_23
python -m pytest
```

The `integrate.sh` files in lessons 21 and 22 run the tests and then commit and push, so don't run them just to test.

## Related

- [Blender-Python-Scripts](https://github.com/aminabuzahra/Blender-Python-Scripts): small Python scripts for Blender
- [C-Sharp-Course](https://github.com/aminabuzahra/C-Sharp-Course): C# fundamentals inside Unity

By [Amin Abu-Zahra](https://github.com/aminabuzahra)
