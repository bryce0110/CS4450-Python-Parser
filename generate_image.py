#!/usr/bin/env python3
import sys
import os
import subprocess
from antlr4 import FileStream, CommonTokenStream
from PythonParserLexer import PythonParserLexer
from PythonParserParser import PythonParserParser
from antlr4.tree.Tree import TerminalNodeImpl


def node_label(node, parser):
    if hasattr(node, 'getSymbol') and node.getSymbol() is not None:
        sym = node.getSymbol()
        ttype = sym.type
        name = parser.symbolicNames[ttype] if ttype >= 0 and ttype < len(parser.symbolicNames) else str(ttype)
        text = node.getText().replace('"', '\\"')
        return f"{text}\\n({name})"
    else:
        node_name = type(node).__name__.replace('Context', '')
        node_name = node_name[0].lower() + node_name[1:] if node_name else node_name
        return node_name


def traverse(node, parser, dot_lines, parent_id=None, id_counter=[0]):
    my_id = id_counter[0]
    id_counter[0] += 1
    label = node_label(node, parser)
    # escape
    label = label.replace('\n', '\\n')
    dot_lines.append(f'  node{my_id} [label="{label}"];')
    if parent_id is not None:
        dot_lines.append(f'  node{parent_id} -> node{my_id};')
    # children
    for i in range(0, node.getChildCount()):
        child = node.getChild(i)
        traverse(child, parser, dot_lines, my_id, id_counter)
    return my_id


def main():
    if len(sys.argv) < 3:
        print("Usage: generate_parse_tree_image.py <input.py> <output.png>")
        sys.exit(2)

    infile = sys.argv[1]
    outpng = sys.argv[2]

    if not os.path.exists(infile):
        print(f"Input file not found: {infile}")
        sys.exit(1)

    stream = FileStream(infile)
    lexer = PythonParserLexer(stream)
    tokens = CommonTokenStream(lexer)
    parser = PythonParserParser(tokens)
    tree = parser.program()

    dot_lines = ['digraph ParseTree {', '  node [shape=box, fontsize=10];']
    traverse(tree, parser, dot_lines)
    dot_lines.append('}')

    dotfile = outpng + '.dot'
    with open(dotfile, 'w', encoding='utf-8') as f:
        f.write('\n'.join(dot_lines))

    # try to run dot
    dot_cmd = ['dot', '-Tpng', dotfile, '-o', outpng]
    try:
        subprocess.check_call(dot_cmd)
        print(f'Generated image: {outpng}')
    except FileNotFoundError:
        print('Graphviz `dot` not found. DOT file written to', dotfile)
        print('Install Graphviz and run: dot -Tpng', dotfile, '-o', outpng)
    except subprocess.CalledProcessError as e:
        print('dot failed with return code', e.returncode)
        print('DOT file remains at', dotfile)


if __name__ == '__main__':
    main()
