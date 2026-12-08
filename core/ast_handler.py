import ast
import pathlib
import tokenize
import io

class ASTHandler:
    def __init__(self):
        pass

    def parse_file(self, file_path):
        """
        Parses a Python file and returns its AST node types as a string and statistics.
        """
        try:
            path = pathlib.Path(file_path)
            if not path.exists():
                return {'success': False, 'error': f"File not found: {file_path}"}

            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()

            tree = ast.parse(content)
            
            # Extract node types for structural comparison
            node_types = []
            for node in ast.walk(tree):
                node_types.append(type(node).__name__)
            
            # Calculate stats
            stats = {
                'nodes': len(node_types),
                'functions': sum(1 for node in ast.walk(tree) if isinstance(node, ast.FunctionDef))
            }

            return {
                'success': True,
                'code': " ".join(node_types),
                'tokens': self.get_tokens(content),
                'stats': stats
            }
        except SyntaxError as e:
            return {'success': False, 'error': f"SyntaxError in {file_path}: {e}"}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def get_ast_structure(self, code_content):
        """
        Parses code content directly and returns AST node types.
        Filters out 'Expr' nodes (like print statements) for more stable matching.
        """
        try:
            tree = ast.parse(code_content)
            nodes = [node for node in ast.walk(tree) if not isinstance(node, ast.Expr)]
            node_types = [type(node).__name__ for node in nodes]
            return " ".join(node_types)
        except Exception:
            return ""

    def get_stats(self, code_content):
        """
        Calculates and returns statistics for the given code.
        """
        try:
            tree = ast.parse(code_content)
            all_nodes = list(ast.walk(tree))
            return {
                'nodes': len(all_nodes),
                'functions': sum(1 for node in all_nodes if isinstance(node, ast.FunctionDef)),
                'classes': sum(1 for node in all_nodes if isinstance(node, ast.ClassDef)),
                'loops': sum(1 for node in all_nodes if isinstance(node, (ast.For, ast.While)))
            }
        except Exception:
            return {'nodes': 0, 'functions': 0, 'classes': 0, 'loops': 0}

    def get_tokens(self, code_content):
        """
        Tokenizes the code content, returning a string of token types/values.
        Ignores comments and whitespace.
        """
        try:
            tokens = []
            token_gen = tokenize.generate_tokens(io.StringIO(code_content).readline)
            for toknum, tokval, _, _, _ in token_gen:
                if toknum not in (tokenize.COMMENT, tokenize.NL, tokenize.INDENT, tokenize.DEDENT, tokenize.NEWLINE, tokenize.ENDMARKER, tokenize.ENCODING):
                    # We use token name for generic structure, or value for specific operators
                    if toknum == tokenize.NAME:
                        tokens.append("NAME")
                    elif toknum == tokenize.OP:
                        tokens.append(f"OP_{tokval}")
                    else:
                        tokens.append(tokenize.tok_name[toknum])
            return " ".join(tokens)
        except (tokenize.TokenError, Exception) as e:
            # TokenError handles malformed code like unclosed strings
            return ""
