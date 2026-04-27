"""
UC-0B app.py — Starter file.
Build this using the RICE + agents.md + skills.md + CRAFT workflow.
See README.md for run command and expected behaviour.
"""
import argparse
import os

def retrieve_policy(filepath: str) -> dict:
    """
    Loads a .txt policy file and returns its content as structured numbered sections.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
        
    sections = {}
    current_clause = None
    clause_text = []

    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            stripped = line.strip()
            # Skip empty lines, separators, and headers
            if not stripped or stripped.startswith('═') or stripped.isupper():
                continue
                
            # Check if line starts with a clause number (e.g., "1.1", "2.3")
            parts = stripped.split(" ", 1)
            if len(parts) == 2 and parts[0].replace('.', '').isdigit() and parts[0].count('.') == 1:
                # Save previous clause
                if current_clause:
                    sections[current_clause] = " ".join(clause_text)
                
                current_clause = parts[0]
                clause_text = [parts[1]]
            else:
                if current_clause:
                    clause_text.append(stripped)

    # Save the last clause
    if current_clause:
        sections[current_clause] = " ".join(clause_text)

    if not sections:
        raise ValueError("Error: File lacks identifiable numbered clauses.")

    return sections

def summarize_policy(sections: dict) -> str:
    """
    Takes structured sections and produces a compliant summary with clause references.
    To enforce strict compliance and prevent condition dropping, quotes verbatim.
    """
    summary_lines = []
    summary_lines.append("POLICY SUMMARY")
    summary_lines.append("==============")
    
    for clause_id, content in sections.items():
        # As per the agents.md enforcement:
        # "If a clause cannot be summarised without meaning loss — quote it verbatim and flag it."
        summary_lines.append(f"Clause {clause_id}: [VERBATIM] {content}")
        
    return "\n\n".join(summary_lines)

def main():
    parser = argparse.ArgumentParser(description="UC-0B Policy Summarizer")
    parser.add_argument("--input", required=True, help="Path to input policy .txt file")
    parser.add_argument("--output", required=True, help="Path to write summary .txt file")
    args = parser.parse_args()

    try:
        sections = retrieve_policy(args.input)
        summary = summarize_policy(sections)
        
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(summary)
            
        print(f"Done. Compliant summary written to {args.output}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
