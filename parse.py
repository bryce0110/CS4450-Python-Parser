import sys
from antlr4 import FileStream, InputStream, CommonTokenStream
from PythonParserLexer import PythonParserLexer
from PythonParserParser import PythonParserParser

# Pretty print tree parser to make things look nice and easier to read!
# Adapted from https://gist.github.com/bkiers/13f72ef15d8353814cc7cbb93e9cc742
def to_string_tree(tree, parser):
    tree_list = [[tree]]
    build = []

    while len(tree_list) > 0:
        current = tree_list[-1]

        if len(current) == 0:
            tree_list.pop()
        else:
            tree = current.pop(0)
            node = str(type(tree).__name__).replace('Context', '')
            node = f'{node[0].lower()}{node[1:]}'

            indent = []

            for i in range(0, len(tree_list) - 1):
                indent.append("   " if len(tree_list[i]) == 0 else "│  ")

            token = ''
            token_type = tree.getPayload().type if node.startswith('terminal') else 0

            if token_type > -1:
                token = f' ({parser.symbolicNames[token_type]})'

            build.extend(indent)
            build.append('L ' if len(current) == 0 else '⊢ ')
            build.append(f'"{tree.getText().rstrip()}"{token}' if node.startswith('terminal') else node)
            build.append('\n')

            if tree.getChildCount() > 0:
                children = []
                for i in range(0, tree.getChildCount()):
                    children.append(tree.getChild(i))
                tree_list.append(children)
    return ''.join(build)

def main(argv):
    # Read from file input as argument or stdin
    if len(argv) > 1:
        stream = FileStream(argv[1])
    else:
        print("Enter Grammar to parse: ")
        stream = InputStream(sys.stdin.readline())

    lexer = PythonParserLexer(stream)
    tokens = CommonTokenStream(lexer)
    parser = PythonParserParser(tokens)
    tree = parser.program()
    #print(tree.toStringTree(recog=parser))
    print(to_string_tree(tree, parser))

if __name__ == '__main__':
    main(sys.argv)
