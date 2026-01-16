# Control Statements – Summary

## Overview
Control statements allow a program to make decisions and repeat actions.
They are essential for implementing algorithms and program logic.


## Algorithms and Control Flow
All programs are built using three basic structures:
- **Sequence**: instructions execute one after another
- **Selection**: choosing which code to execute
- **Iteration**: repeating code using loops

Selection and iteration depend on **Boolean expressions**.


## Boolean Expressions
- Evaluate to either `True` or `False`
- Use **relational operators** such as:
  - `<`, `>`, `<=`, `>=`, `==`, `!=`
- Form the basis of decision making and loops


## Selection Statements

### if Statement
- Executes code only if a condition is `True`

### if–else Statement
- Executes one block if the condition is `True`
- Executes another block if the condition is `False`

### if–elif–else
- Used when multiple conditions must be checked
- Python does not support `switch/case`

## Logical Operators
Logical operators combine multiple conditions:
- **and** → True if all conditions are True
- **or** → True if at least one condition is True
- **not** → Reverses the condition

Parentheses should be used to avoid logic errors

## Relational Operator Chaining
- Python allows multiple comparisons in one expression  
- Example: `99 < x <= 1000`
- Equivalent to using `and`


## Membership Testing
- Used to check if a value exists in a sequence
- Operators:
  - `in`
  - `not in`
- Works with strings, lists, and other sequences


## Truthy and Falsy Values
- `0` evaluates to `False`
- Any non-zero value evaluates to `True`
- Empty sequences are `False`
- Non-empty sequences are `True`

## Ternary Operator
- A compact alternative to `if–else`
- Returns one of two values based on a condition
- Must include both `if` and `else`
- Used only when exactly one value is returned


## Iteration

### while Loop
- Repeats a block of code while a condition remains `True`
- Condition is checked before each iteration

### for Loop
- Iterates over a sequence (list, string, range)
- Executes once for each element

## range() Function
- Generates a sequence of numbers
- Upper limit is excluded
- Can include:
  - start value
  - stop value
  - step value (can be negative)

## Loop Control Keywords

### break
- Immediately exits the loop

### continue
- Skips the remaining code and starts the next iteration

### else with Loops
- Executes only if the loop finishes normally
- Does not execute if `break` is use

## Nested Control Statements
- Control statements can exist inside other control statements
- Common in complex algorithms
- Too much nesting reduces readability and performance


## Key Takeaways
- Programs rely on sequence, selection, and iteration
- `if`, `while`, and `for` are core control statements
- Boolean expressions drive decisions and loops
- Logical and relational operators build conditions
- Control statements can be nested to implement complex logic
