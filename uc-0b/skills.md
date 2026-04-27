skills:
  - name: retrieve_policy
    description: Loads a .txt policy file and returns its content as structured numbered sections.
    input: File path to a .txt policy document (string).
    output: Structured representation of numbered sections and clauses (JSON or dict).
    error_handling: Returns an error if the file is not found, cannot be read, or lacks identifiable numbered clauses.

  - name: summarize_policy
    description: Takes structured sections and produces a compliant summary with clause references without dropping conditions.
    input: Structured representation of numbered sections and clauses (JSON or dict).
    output: A compliant text summary referencing the original clauses (string).
    error_handling: Flags the clause and quotes it verbatim if a condition cannot be summarized without meaning loss.
