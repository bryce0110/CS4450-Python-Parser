grammar PythonParser;

tokens { INDENT, DEDENT }

@lexer::header {
from antlr4.Token import CommonToken
from PythonParserParser import PythonParserParser
}

@lexer::members {
INDENT = PythonParserParser.INDENT
DEDENT = PythonParserParser.DEDENT
level = 0
pending = None

def make_token(self, type):
    tok = CommonToken(type=type)
    tok.text = ""
    tok.line = self.line
    tok.column = 0
    return tok

# Adds INDENT/DEDENT tokens for each tab or 4 spaces
def nextToken(self):
    if self.pending:
        return self.pending.pop(0)
    tok = super().nextToken()
    if tok.type == self.NEWLINE:
        indent = tok.text.split("\n")[-1]
        new_level = indent.count("\t") + indent.count(" ") // 4
        dedents = [self.make_token(self.DEDENT) for _ in range(self.level - new_level)]
        indents = [self.make_token(self.INDENT) for _ in range(new_level - self.level)]
        self.pending = dedents + [tok] + indents
        self.level = new_level
        return self.pending.pop(0)
    if tok.type == Token.EOF and self.level > 0:
        self.pending = [self.make_token(self.DEDENT) for _ in range(self.level)] + [tok]
        self.level = 0
        return self.pending.pop(0)
    return tok
}

// Grammar

program
    : NEWLINE* statement (NEWLINE+ statement)* NEWLINE* EOF
    ;

statement
    : assignment
    | expression
    | if_statement
    | while_statement
    | for_statement
    ;

if_statement
    : IF expression COLON block (elif_statement | else_statement?)
    ;

elif_statement
    : NEWLINE ELIF expression COLON block (elif_statement | else_statement?)
    ;

else_statement
    : NEWLINE ELSE COLON block
    ;

block
    : NEWLINE INDENT statement (NEWLINE statement)* DEDENT
    ;

assignment
    : NAME assign expression
    ;

assign
    : EQUAL
    | PLUS_ASSIGN
    | MINUS_ASSIGN
    | MULT_ASSIGN
    | DIV_ASSIGN
    ;

expression
    : MINUS expression // Negative numbers
    | expression (MULT|DIV|MOD) expression // Arithmetic
    | expression (PLUS|MINUS) expression // Arithmetic
    | expression (LT|GT|LE|GE|EQ|NEQ) expression // Comparison
    | NOT expression // Logical NOT
    | expression AND expression // Logical AND
    | expression OR expression // Logical OR
    | (TRUE | FALSE) // Boolean
    | LPAREN expression RPAREN // Parentheses
    | NUMBER
    | STRING
    | NAME
    | LARRAY (expression (COMMA expression)*)? RARRAY
    | NAME LPAREN (expression (COMMA expression)*)? RPAREN
    ;

while_statement
    : WHILE expression COLON block
    ;

for_statement
    : FOR NAME IN expression COLON block
    ;

// Tokens

// IF/ELSE/ELIF
IF: 'if';
ELSE: 'else';
ELIF: 'elif';
COLON: ':';

WHILE: 'while';
FOR: 'for';
IN: 'in';

// Arithmetic
PLUS: '+';
MINUS: '-';
MULT: '*';
DIV: '/';
MOD: '%';

// Assignment
EQUAL: '=';
PLUS_ASSIGN: '+=';
MINUS_ASSIGN: '-=';
MULT_ASSIGN: '*=';
DIV_ASSIGN: '/=';

// Comparison
LT: '<';
GT: '>';
LE: '<=';
GE: '>=';
EQ: '==';
NEQ: '!=';

// Logical
AND: 'and';
OR: 'or';
NOT: 'not';
TRUE: 'True';
FALSE: 'False';

// List
LARRAY: '[';
RARRAY: ']';
COMMA: ',';

// Parentheses
LPAREN: '(';
RPAREN: ')';

// Newline and Indentation
// Trailing spaces/tabs, blank lines and comments are also caught
NEWLINE: ([ \t]* (COMMENT | COMMENT_DQ | COMMENT_SQ)? '\r'? '\n')+ [ \t]*;

// Text and numbers
NAME: [a-zA-Z_][a-zA-Z_0-9]*;
NUMBER: [0-9]+ ('.' [0-9]+)?;
STRING
    : '"' ( ~["\\\r\n] | '\\' . )* '"'
    | '\'' ( ~['\\\r\n] | '\\' . )* '\''
    ;

COMMENT: '#' ~[\r\n]* -> skip;
COMMENT_DQ: '"""' .*? '"""' -> skip;
COMMENT_SQ: '\'\'\'' .*? '\'\'\'' -> skip;

// Skip whitespace
WS: ' ' -> skip;
