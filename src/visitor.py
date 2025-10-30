import lexer
import math_parser
def full_parse(statement, debug=False):
    #try:
    lexed = lexer.lex(statement)
    m_parser = math_parser.Parser(lexed)
    if debug:
        m_parser.dump_tokens()
    tree = math_parser.Parser.build_tree(m_parser.lexed)
    if debug:
        print(str(tree))
    visited = visit(tree, debug)
    return visited
    #except Exception as e:
        #print(f"An error occurred: {type(e).__name__} - {e}")

# visit entire tree
# recursive
def visit(tree, debug=False):
    # internal functions for putting in dict
    def add(x,y):
        return x + y
    def subt(x,y):
        return x - y
    def mult(x,y):
        return x * y
    def div(x,y):
        return x / y
    def exp(x, y):
        return x ** y
    op_dict = {
        lexer.TokenType.Plus: add,
        lexer.TokenType.Minus: subt,
        lexer.TokenType.Mult: mult,
        lexer.TokenType.Div: div,
        lexer.TokenType.Exp: exp,
        lexer.TokenType.FlipOp: mult
    }

    if tree.value.type_ in op_dict:
        if debug:
            print(f"Op node: {str(tree.value)}")
        if tree.left is not None:
            if debug:
                print("Visiting left")
            # visit left
            left = visit(tree.left, debug)
        if tree.right is not None:
            if debug:
                print("Visiting right")
            # visit right
            right = visit(tree.right, debug)
        return op_dict[tree.value.type_](left, right)
    # number
    else:
        if debug:
            print(f"Number node: {tree.value.value}")
        return tree.value.value
