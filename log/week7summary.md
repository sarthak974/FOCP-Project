# Sets and Dictionaries — Summary

## Sets in Python
- A **set** is an unordered collection of values.
- Sets **do not allow duplicate elements**.
- All elements in a set must be **immutable**.
- Sets do **not support indexing or slicing**.
- Sets are mainly used for **membership testing** and **set operations**.

### Creating Sets
- Created using curly braces `{ }` or the `set()` constructor.
- Duplicate values are automatically removed.
- An empty set must be created using `set()`.

### Set Features
- Sets are **mutable**, meaning elements can be added or removed.
- An **immutable set** called a **frozenset** also exists.
- Support common operations:
  - **Union ( | )**
  - **Intersection ( & )**
  - **Difference ( - )**
  - **Symmetric difference ( ^ )**

## Dictionaries in Python
- A **dictionary** stores data in **key : value** pairs.
- Keys must be **unique and immutable**.
- Values can be duplicated.
- Dictionaries are **mutable**.
- Dictionary elements are **ordered by insertion** (Python 3.7+).

### Creating Dictionaries
- Created using curly braces with key-value pairs.
- Can also be created using the `dict()` constructor.
- Dictionary comprehensions allow creating dictionaries programmatically.

### Dictionary Features
- Values are accessed using **keys**, not index positions.
- Common operations include:
  - Adding and updating values
  - Removing key-value pairs
- Useful methods include:
  - **keys()**, **values()**, **items()**
  - **get()**, **update()**, **pop()**, **clear()**

## Using Dictionaries
- Dictionaries can be iterated:
  - Over **keys**
  - Over **values**
  - Over **key-value pairs**
- Dictionaries are often used in functions:
  - To pass **arbitrary keyword arguments (`**kwargs`)**
  - To unpack values into function calls

## Comparing Collection Types
- **Lists** → Ordered, mutable, allow duplicates
- **Tuples** → Ordered, immutable, fixed data
- **Sets** → Unordered, no duplicates
- **Dictionaries** → Key-value pairs, fast lookup

## Conclusion
Sets are ideal when unique values and fast membership testing are required. Dictionaries are best used when values need to be associated with unique keys. Choosing the correct data structure improves efficiency, readability, and program design.
