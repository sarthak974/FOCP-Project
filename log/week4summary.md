# Python Functions,— Summary

## 1. Functions in Python

### Built-in and External Functions
- Python provides **many built-in functions** like `print()`, `input()`, `range()`, `type()`.
- Additional functions are available through **modules** in the Python Standard Library.
- Modules must be **imported** before use.
- Example:
  ```python
  import math
  math.sqrt(25)

### Importing Functions
- Import entire module:
- Import specific functions:
### Importing Data Types
- Some data types are provided via modules.
- Example: Decimal type for accurate monetary calculations.
## Defining Functions
### Function Definition
- Functions are defined using the def keyword.
- They may accept parameters and return values.
### docstring
- A docstring explains what a function does.
- Written using triple quotes.
- Used for documentation.

## function arguments
### Default Arguments
- Allow parameters to have default values.
### Keyword Arguments
- Arguments can be passed by name.
- Order does not matter.
### Variable-Length Arguments
- **args** allows multiple positional arguments.
### Arbitrary Keyword Arguments
- **kwargs accepts extra keyword arguments.
### Lambda Expressions
- Anonymous one-line functions.
- Useful for short operations.
- Commonly used with functions like sorted():
## conclusion
Functions are used to organize code, avoid repetition, and make programs easier to understand and maintain. They help break big problems into smaller, manageable parts and improve code reusability.