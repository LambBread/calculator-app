
# enumeration representing token
class TokenType:
    LParen, RParen, Plus, Minus, Mult, Div, Exp, FlipOp, Number, Invalid, UnaryMinus = range(11)
class Token:
    # setup
    def __init__(self, type_, value):
        self.type_ = type_
        self.value = value
    # convert to string
    def __str__(self):
        return f"(Type: {toktype_to_str(self.type_)}, Value: {self.value})"
    # convert to representation
    def __repr__(self):
        return f"lexer.Token(type_=lexer.TokenType.{toktype_to_str(self.type_)}, value={self.value})"
# convert a token's int representation to its original string
def toktype_to_str(toktype):
    mapped = {
        TokenType.LParen: "LParen",
        TokenType.RParen: "RParen",
        TokenType.Plus: "Plus",
        TokenType.Minus: "Minus",
        TokenType.Mult: "Mult",
        TokenType.Div: "Div",
        TokenType.FlipOp: "FlipOp",
        TokenType.Exp: "Exp",
        TokenType.Number: "Number",
        TokenType.Invalid: "Invalid",
        TokenType.UnaryMinus: "UnaryMinus"
    }
    if toktype in mapped:
        return mapped[toktype]
    else:
        raise KeyError("Unknown token type in toktype_to_str")
def lex(str_):
    res = []
    mapped = {
        "[": TokenType.LParen,
        "(": TokenType.LParen,
        "{": TokenType.LParen,
        "]": TokenType.RParen,
        ")": TokenType.RParen,
        "}": TokenType.RParen,
        "+": TokenType.Plus,
        "-": TokenType.Minus,
        "*": TokenType.Mult,
        "/": TokenType.Div,
        "^": TokenType.Exp,
        "m": TokenType.UnaryMinus
    }
    current_pos = 0
    while current_pos < len(str_):
        current_c = str_[current_pos]
        # skip if space
        if current_c.isspace():
            current_pos += 1
            continue
        # if digit extract
        if current_c.isdigit() or current_c == ".":
            start_pos = current_pos
            # find substring endpoint
            while current_pos < len(str_) and (str_[current_pos].isdigit() or str_[current_pos] == "."):
                current_pos += 1
            # get substr
            subst = str_[start_pos:current_pos]
            # form into list
            #print(subst)
            res.append(Token(TokenType.Number, float(subst)))
            continue
        # add if in map
        if current_c in mapped:
            if current_c == "m":
                res.append(Token(TokenType.UnaryMinus, -1))
            else:
                res.append(Token(mapped[current_c], 1))
        else:
            # invalid
            res.append(Token(TokenType.Invalid, 1))
        current_pos += 1
    return res
