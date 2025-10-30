import lexer
# renamed it math_parser to avoid conflicts with python standard library

# node tree
class Node:
    def __init__(self, value=None):
        self.left = None
        self.right = None
        self.value = value
    # recursive
    def __str__(self):
        return f"(Value: {str(self.value)}" + (f", Left: {str(self.left)}" \
            if self.left is not None else "") + \
            (f", Right: {str(self.right)}"\
            if self.right is not None else "") + ")"

class Parser:
    @staticmethod
    def precedence(toktype):
        precedence_map = {
            lexer.TokenType.FlipOp: 4,
            lexer.TokenType.Exp: 3,
            lexer.TokenType.Mult: 2,
            lexer.TokenType.Div: 2,
            lexer.TokenType.Minus: 1,
            lexer.TokenType.Plus: 1
        }
        if toktype in precedence_map:
            return precedence_map[toktype]
        return -1
    @staticmethod
    def right_associative(toktype):
        return toktype == lexer.TokenType.Exp
    @staticmethod
    def is_operator(toktype):
        return toktype >= lexer.TokenType.Plus and toktype <= lexer.TokenType.FlipOp
    def __init__(self, lexed):
        self.lexed = lexed
        self.find_invalid()
        self.check_parentheses()
        #self.check_ops()
        self.fix_prefix()
        self.clean_unary_minus()
        #self.dump_tokens()
        #print("\n",end="")
        self.lexed = self.infix_to_prefix()
        #self.strange_value()
    # find if token Invalid in tokens
    def find_invalid(self):
        for token in self.lexed:
            if token.type_ == lexer.TokenType.Invalid:
                raise Exception("Invalid token found in lexer output")

    # check if parentheses are unclosed
    def check_parentheses(self):
        paren_count = 0
        for token in self.lexed:
            if token.type_ == lexer.TokenType.LParen:
                paren_count += 1
            elif token.type_ == lexer.TokenType.RParen:
                paren_count -= 1
        if paren_count != 0:
            raise Exception("Unclosed parentheses found in lexer output")

    # debug
    def dump_tokens(self):
        for token in self.lexed:
            print(token)

    # internal function for getting item of lexed
    def __get_type(self, i):
        return self.lexed[i].type_

    # handle unary negative
    def fix_prefix(self):
        if len(self.lexed) <= 0:
            raise Exception("No expression inputted")
        for i in range(len(self.lexed) - 1):
            flippable = [lexer.TokenType.Number, lexer.TokenType.LParen, lexer.TokenType.UnaryMinus]
            # also fixes double negatives
            if self.__get_type(i) == lexer.TokenType.UnaryMinus and self.__get_type(i+1) in flippable:
                self.lexed[i+1].value *= self.lexed[i].value
            # unary minus in strange place e.g. before Plus
            elif self.__get_type(i) == lexer.TokenType.UnaryMinus and self.__get_type(i+1) not in flippable:
                raise Exception("Strange placement of unary minus found in lexer output")
        # unary minus at end
        if self.__get_type(-1) == lexer.TokenType.UnaryMinus:
            raise Exception("Strange placement of unary minus found in lexer output")
        #self.dump_tokens()

    # flip negative bracket
    def flip_negbracket(self):
    
        indexes_to_add = []
        for i in range(1, len(self.lexed)):
            if self.__get_type(i) == lexer.TokenType.LParen and self.lexed[i].value == -1:
                if self.__get_type(i-1) == lexer.TokenType.Plus:
                    self.lexed[i-1].type_ = lexer.TokenType.Minus
                    #self.lexed[i].value = 1
                elif self.__get_type(i-1) == lexer.TokenType.Minus:
                    self.lexed[i-1].type_ = lexer.TokenType.Plus
                    #self.lexed[i].value = 1
                elif self.__get_type(i-1) >= lexer.TokenType.Mult and self.__get_type(i-1) <= lexer.TokenType.Exp:
                    indexes_to_add.append(i)
                    #self.lexed[i].value = 1
        flip = [lexer.Token(type_=lexer.TokenType.Number, value=-1.0),
                lexer.Token(type_=lexer.TokenType.FlipOp, value=1)]
        # add "-1 *" tokens
        for index in indexes_to_add:
            self.lexed = self.lexed[:index] + flip + self.lexed[index:]
        # edge case
        if self.__get_type(0) == lexer.TokenType.LParen and self.lexed[0].value == -1:
            self.lexed = flip + self.lexed
        #for index in indexes_to_add:
        #    new_lexed = self.lexed[:index] + [lexer.Token(type_=lexer.TokenType.LParen, value=1), 
        #                                      lexer.Token(type_=lexer.TokenType.Number, value=-1),
        #                                      lexer.Token(type_=lexer.TokenType.Mult, value=1)] + self.lexed[index:]
        #    stack = []
        #    for token in new_lexed:
        #        if token.type_ == lexer.TokenType.LParen:
        #            stack.append(token)
        #        elif token.type_ == lexer.TokenType.RParen:
        #            if stack:
        #                stack.pop()
        #            else:
        #                continue
        #    if len(stack) == 1:
        #        new_lexed.append(lexer.Token(type_=lexer.TokenType.RParen, value=1))

    # get rid of pre-handled unary minus
    def clean_unary_minus(self):
        new_lexed = []
        # remove unary minus token
        for token in self.lexed:
            if token.type_ != lexer.TokenType.UnaryMinus:
                new_lexed.append(token)
        self.lexed = new_lexed
        #self.dump_tokens()
        self.flip_negbracket()


    def infix_to_prefix(self):
        reversed_lexed = self.lexed[::-1]
        #replace left paren with right paren and vice versa
        for i in range(len(reversed_lexed)):
            if reversed_lexed[i].type_ == lexer.TokenType.LParen:
                reversed_lexed[i].type_ = lexer.TokenType.RParen
            elif reversed_lexed[i].type_ == lexer.TokenType.RParen:
                reversed_lexed[i].type_ = lexer.TokenType.LParen
        output = []
        ops = [] #stack
        for token in reversed_lexed:
            if token.type_ == lexer.TokenType.Number:
                output.append(token)
            elif token.type_ == lexer.TokenType.LParen:
                ops.append(token)
            elif token.type_ == lexer.TokenType.RParen:
                # pop until left paren encountered
                while ops and ops[-1].type_ != lexer.TokenType.LParen:
                    output.append(ops.pop())
                if ops[-1].type_ == lexer.TokenType.LParen:
                    ops.pop()
            elif self.is_operator(token.type_):
                #pop until empty or precendence higher
                #while ops and self.precedence(ops[-1].type_) >= self.precedence(token.type_):
                # big if condition handles left/right associativity and precedence
                while ops and self.is_operator(ops[-1].type_) and (
                         (not self.right_associative(token.type_) and self.precedence(ops[-1].type_) > self.precedence(token.type_))
                         or (self.right_associative(token.type_) and self.precedence(ops[-1].type_) >= self.precedence(token.type_))
                    ):
                    output.append(ops.pop())
                ops.append(token)
        # pop remaining
        while ops:
            output.append(ops.pop())
        return output[::-1]

    # convert prefix to tree
    @staticmethod
    def build_tree(prefx):
        idx = 0
        def parse():
            nonlocal idx
            nonlocal prefx
            if idx >= len(prefx):
                raise Exception("Unexpected end of input while building AST")
            token = prefx[idx]
            # increment
            idx += 1
            if Parser.is_operator(token.type_):
                # make a new node and parse subtrees
                node = Node(token)
                node.left = parse()
                node.right = parse()
                return node
            else:
                # token is number
                return Node(token)
        return parse()



