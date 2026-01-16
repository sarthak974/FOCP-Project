# Lists and Tuples — Summary
## Lists in Python
- A **list** is an ordered collection of values.
- Lists are **mutable**, meaning elements can be added, removed, or modified.
- They support **indexing, slicing, concatenation, and iteration**.
- Lists are useful when data needs to change during program execution.

### List Features
- Provide built-in methods such as:
  - **append()**, **insert()** – add elements
  - **remove()**, **pop()**, **clear()** – remove elements
  - **sort()**, **reverse()** – reorder elements
- **List comprehensions** allow lists to be created in a short and readable way using expressions and loops.

---

## Tuples in Python
- A **tuple** is an ordered collection of values.
- Tuples are **immutable**, meaning values cannot be changed after creation.
- Commonly used to store **fixed or related data**.
- Support **indexing, slicing, and unpacking**.

### Tuple Features
- Values can be **unpacked** into variables.
- Frequently used in **functions**:
  - Returning multiple values
  - Handling variable-length arguments
- More secure than lists because data cannot be modified.

---

## Lists vs Tuples
- **Lists** are mutable and used for dynamic data.
- **Tuples** are immutable and used for fixed data.
- Lists usually store **same-type values**.
- Tuples often store **different types of values**.

---

## Conclusion
Lists and tuples are important sequence data types in Python. Lists are best when data needs to change, while tuples are preferred when data should remain constant. Using the right type improves code clarity, safety, and performance.
