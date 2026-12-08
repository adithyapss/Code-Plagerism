# Common AST signatures for standard algorithms to reduce false positives
TRIVIAL_ALGORITHMS = {
    "Fibonacci (Recursive)": "Module FunctionDef arguments If Compare Name Constant Return BinOp Call Name BinOp Name Constant Call Name BinOp Name Constant Return",
    "Fibonacci (Iterative)": "Module FunctionDef arguments Assign Assign For Name Call Assign Assign Assign Return",
    "Bubble Sort": "Module FunctionDef arguments Assign For Name Call For Name Call If Compare Subscript Name Subscript BinOp Assign Subscript Name Subscript Name Subscript Name BinOp Subscript Name Subscript Name Return",
    "Factorial (Recursive)": "Module FunctionDef arguments If Compare Name Constant Return BinOp Name Call Name BinOp Name Constant Return",
    "Simple Search": "Module For Name Name If Compare Name Name Return Return"
}

def check_whitelist(struct_str):
    """
    Checks if a given AST structure matches a known trivial algorithm.
    """
    normalized_struct = " ".join(struct_str.split()[:30]) # Check first 30 nodes for signature
    for name, signature in TRIVIAL_ALGORITHMS.items():
        if signature in struct_str:
            return name
    return None
