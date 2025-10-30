import lexer
import math_parser
import visitor
def bedmas():
    running = True
    while running:
        try:
            statement = input("Enter a BEDMAS statement, or STOP to stop...\n(+, -, *, /, ^, brackets, 'm' is unary minus)\n")
            if statement.strip() == "STOP":
                running = False
                continue
            result = visitor.full_parse(statement, False)
            print(f"Result: {result}")
        except Exception as e:
            print(f"An error occurred: {type(e).__name__} - {e}")
    #print(visitor.full_parse("m(2+3)", False))

    #try:
        #lexed = lexer.lex(statement)
        #m_parser = math_parser.Parser(lexed)
        #m_parser.dump_tokens()
        #tree = math_parser.Parser.build_tree(m_parser.lexed)
        #visited = visitor.visit(tree, True)
        #visited = visitor.visit(tree)
        #print(f"Result: {visited}")


        #lexed = lexer.lex("(1 + 2) * m(2+3) + m4")
        #lexed = lexer.lex("(3-7)*15+2^2")
        #m_parser = math_parser.Parser(lexed)
        #m_parser.dump_tokens()
        #tree = math_parser.Parser.build_tree(m_parser.lexed)
        #visit = visitor.visit(tree)
        #print(visit)
    #except Exception as e:
        #print(f"An error occurred: {type(e).__name__} - {e}")
