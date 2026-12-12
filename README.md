# CS-4450 Python Parser Project

A simple Python Parser made with Antlr4

## Getting Started
- Ensure that `antlr4` is installed on the system PATH
- Generate a lexer/parse from `PythonParser.g4`

```bash
antlr4 -v 4.13.2 -Dlanguage=Python3 PythonParser.g4 
```

- Parse a python file

```bash
python3 parser.py project_deliberable_3.py
```
