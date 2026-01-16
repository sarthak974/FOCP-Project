# Scripts and modules- Summary
### Scripts
- Python code stored in .py files.
### Command Line Arguments
- Accessed using sys.argv.
## Modules 
### What is a Module?
- Any .py file containing Python code.
- Can define functions, variables, and classes.
- Can be imported into other programs.
### Importing modules
- Imported modules have their own symbol table
- Importing a whole module allows access to all definitions included in that module, but accesses must be prefixed with the module name.
### Module Search Path
Python searches for modules in:
- Built-in modules
- Current directory
- Paths in sys.path
- PYTHONPATH environment variable
### name Variable
__name__ tells whether a file is:
- Run as a script → __main__
- Imported as a module
## Conclusion
- Scripts allow programs to be executed.
- Modules enable code reuse across programs.
- Proper use of imports and arguments improves code readability and flexibility.
