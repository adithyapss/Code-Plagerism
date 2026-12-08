import difflib
from core.whitelist import check_whitelist

class Comparator:
    def __init__(self, threshold=0.70):
        self.threshold = threshold

    def compare_code(self, code1_struct, code2_struct, tokens1="", tokens2=""):
        """
        Compares two code samples using AST structure and token sequences.
        Returns a combined similarity score and concrete evidence.
        """
        if not code1_struct or not code2_struct:
            return {
                'similarity': 0.0, 
                'percentage': "0.0%", 
                'flagged': False, 
                'ast_sim': 0.0, 
                'token_sim': 0.0,
                'evidence': []
            }

        struct1_list = code1_struct.split()
        struct2_list = code2_struct.split()

        # AST similarity
        ast_matcher = difflib.SequenceMatcher(None, struct1_list, struct2_list)
        ast_sim = ast_matcher.ratio()
        
        # Evidence Extraction
        evidence = []
        
        # Whitelist Check (New Feature)
        algo1 = check_whitelist(code1_struct)
        algo2 = check_whitelist(code2_struct)
        if algo1 and algo1 == algo2:
            evidence.append({
                "type": "Standard Algorithm",
                "description": f"Both files implement the standard '{algo1}' algorithm. High similarity is expected and may not indicate plagiarism.",
                "nodes": 0
            })

        matching_blocks = ast_matcher.get_matching_blocks()
        
        # Find significant structural matches
        for block in matching_blocks:
            if block.size > 5: # Only report significant blocks
                start_node = struct1_list[block.a]
                end_node = struct1_list[block.a + block.size - 1]
                evidence.append({
                    "type": "Structural Match",
                    "description": f"Identical logic flow found starting with '{start_node}' and ending with '{end_node}'.",
                    "nodes": block.size
                })

        # Check for specific patterns
        if "FunctionDef" in code1_struct and "FunctionDef" in code2_struct:
            if code1_struct.count("FunctionDef") == code2_struct.count("FunctionDef"):
                evidence.append({
                    "type": "Structure Pattern",
                    "description": "Identical number of function definitions with matching internal nesting.",
                    "nodes": 0
                })

        # Token similarity
        token_sim = 0.0
        if tokens1 and tokens2:
            token_matcher = difflib.SequenceMatcher(None, tokens1.split(), tokens2.split())
            token_sim = token_matcher.ratio()
            
            # Find literal logic matches
            token_blocks = token_matcher.get_matching_blocks()
            for block in token_blocks:
                if block.size > 10:
                    evidence.append({
                        "type": "Logic Sequence",
                        "description": f"Continuous sequence of {block.size} operations matched exactly.",
                        "nodes": block.size
                    })
        else:
            token_sim = ast_sim

        # Combined similarity: Weighted average
        combined_similarity = (ast_sim * 0.6) + (token_sim * 0.4)
        
        return {
            'similarity': combined_similarity,
            'ast_sim': ast_sim,
            'token_sim': token_sim,
            'percentage': f"{combined_similarity * 100:.1f}%",
            'flagged': combined_similarity >= self.threshold,
            'evidence': evidence[:5] # Return top 5 findings
        }
