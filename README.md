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

- Generate an image of the parse tree using Graphviz

```bash
python3 generate_image.py project_deliverable_3.py parse_tree.png
```

## Requirements
- [antlr4](https://www.antlr.org/download.html)
- [Graphviz](https://graphviz.org/download/) (Optional)

## Demo
https://github.com/user-attachments/assets/911e80a7-d373-40a1-a79b-154ca293d657

