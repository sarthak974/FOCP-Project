# Input–Output and File Handling — Summary

## Input and Output (I/O)
- All programs follow the cycle: **input → processing → output**.
- Basic I/O in Python is done using `input()` and `print()`.
- For larger programs, I/O may involve **files, networks, or GUI systems**, not just users.

## Formatting Output
- Python provides several ways to improve the **format and layout** of output.
- Common formatting approaches include:
  - **Formatted String Literals (f-strings)**
  - **str.format() method**
  - **Manual string formatting**
  - **Old-style %-formatting**

## Formatted String Literals (f-strings)
- Introduced in **Python 3.6**.
- Identified by prefixing strings with **f**.
- Allow expressions inside `{}`.
- Support **format-specifiers** for precision, width, and alignment.
- Most **modern and readable** formatting method.

## str.format() Method
- Uses `{}` as placeholders in strings.
- Values are inserted using the `format()` method.
- Supports positional and keyword arguments.
- Format-specifiers work the same as f-strings.
- Slightly more complex than f-strings but still flexible.

## Manual and Old-Style Formatting
- Manual formatting uses methods like:
  - `ljust()`, `rjust()`, `center()`, `zfill()`
- Old-style **%-formatting** is based on C-style formatting.
- Still works but is **not recommended** for new programs.

## File Handling in Python
- File handling allows programs to **read and write data** to files.
- Files can be treated as:
  - **Text files**
  - **Binary files**
- Python provides built-in functions for file operations.

## Opening Files
- Files are opened using the `open()` function.
- A file must be **closed** after use.
- Common file modes include:
  - `r` – read
  - `w` – write
  - `a` – append
  - `r+` – read and write
  - `b` – binary mode

## Reading from Files
- Files can be read:
  - Entire content using `read()`
  - Line by line using `readline()`
  - All lines as a list using `readlines()`
- Files can be iterated using loops for efficient reading.

## Writing to Files
- Writing is allowed in write or append modes.
- Only strings can be written to files.
- Other data types must be converted to strings before writing.

## File Position Control
- `tell()` returns the current file position.
- `seek()` changes the file position.
- Useful when working with large files or partial reads.

## Handling Exceptions in File Operations
- File operations may cause runtime errors.
- The **try–except–finally** block is used to handle exceptions.
- The **with** statement automatically closes files.
- Using `with` is the **recommended approach**.

## Conclusion
Input and output are essential parts of every program. Python provides flexible and powerful tools for formatting output and handling files. Proper file handling ensures data is stored safely and programs run efficiently, making it a crucial concept in real-world programming.
