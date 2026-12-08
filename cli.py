import argparse
import sys
from pathlib import Path
from core.ast_handler import ASTHandler
from core.comparator import Comparator

def print_report(file1, stats1, file2, stats2, result, threshold):
    print("=" * 60)
    print("CodeClone Plagiarism Report")
    print("=" * 60)
    print()
    print(f"📄 File 1: {file1}")
    print(f"   Nodes: {stats1['nodes']}, Functions: {stats1['functions']}")
    print()
    print(f"📄 File 2: {file2}")
    print(f"   Nodes: {stats2['nodes']}, Functions: {stats2['functions']}")
    print()
    print(f"🔍 Overall Similarity: {result['percentage']}")
    print(f"   ├─ AST Structural: {result['ast_sim']*100:.1f}%")
    print(f"   └─ Token Logic:     {result['token_sim']*100:.1f}%")
    print()
    
    if result['flagged']:
        print(f"⚠️  FLAGGED AS PLAGIARISM (Threshold: {int(threshold * 100)}%)")
    else:
        print("✅ Not plagiarism")

    if result.get('evidence'):
        print("\n🔍 Suspicious Evidence Report:")
        for item in result['evidence']:
            icon = "•"
            if item['type'] == "Standard Algorithm": icon = "🛡️"
            elif item['type'] == "Structural Match": icon = "🧩"
            elif item['type'] == "Logic Sequence": icon = "⚙️"
            
            print(f"   {icon} [{item['type']}]: {item['description']}")
    
    print()
    print("=" * 60)

def main():
    parser = argparse.ArgumentParser(description="CodeClone: AST-based Python Plagiarism Detector")
    parser.add_argument("file1", nargs="?", help="First Python file")
    parser.add_argument("file2", nargs="?", help="Second Python file")
    parser.add_argument("-t", "--threshold", type=float, default=0.70, help="Similarity threshold (0.0 - 1.0)")
    parser.add_argument("-d", "--directory", help="Directory to scan all .py files")

    args = parser.parse_args()

    handler = ASTHandler()
    comparator = Comparator(threshold=args.threshold)

    if args.directory:
        dir_path = Path(args.directory)
        if not dir_path.is_dir():
            print(f"Error: {args.directory} is not a directory.")
            sys.exit(1)

        py_files = list(dir_path.glob("*.py"))
        if len(py_files) < 2:
            print("Error: Need at least two .py files in directory for comparison.")
            sys.exit(1)

        print("=" * 60)
        print(f"CodeClone Batch Report (Threshold: {int(args.threshold * 100)}%)")
        print("=" * 60)
        print()

        flagged_count = 0
        pairs_count = 0

        for i in range(len(py_files)):
            for j in range(i + 1, len(py_files)):
                f1, f2 = py_files[i], py_files[j]
                r1 = handler.parse_file(str(f1))
                r2 = handler.parse_file(str(f2))

                if r1['success'] and r2['success']:
                    pairs_count += 1
                    res = comparator.compare_code(r1['code'], r2['code'], r1.get('tokens', ""), r2.get('tokens', ""))
                    status = "⚠️ " if res['flagged'] else "✅"
                    if res['flagged']: 
                        flagged_count += 1
                    
                    print(f"{status} {f1.name} ↔ {f2.name}: {res['percentage']}")
                    
                    # Display evidence summary for flagged pairs in batch mode
                    if res['flagged'] and res.get('evidence'):
                        for item in res['evidence'][:2]: # Just top 2 for brevity in batch
                            print(f"   └─ {item['type']}: {item['description']}")
        
        print()
        print("=" * 60)
        print(f"Total pairs: {pairs_count}, Flagged: {flagged_count}")
        print("=" * 60)

    elif args.file1 and args.file2:
        r1 = handler.parse_file(args.file1)
        r2 = handler.parse_file(args.file2)

        if not r1['success']:
            print(f"Error: {r1.get('error')}")
            sys.exit(1)
        if not r2['success']:
            print(f"Error: {r2.get('error')}")
            sys.exit(1)

        result = comparator.compare_code(r1['code'], r2['code'], r1.get('tokens', ""), r2.get('tokens', ""))
        print_report(args.file1, r1['stats'], args.file2, r2['stats'], result, args.threshold)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
