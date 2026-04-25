skills:
  - name: classify_complaint
    description: Classifies a single civic complaint row into a category, priority, reason, and review flag based on its description.
    input: A single row from a complaint CSV containing at least the 'description' field.
    output: A dictionary containing 'category', 'priority', 'reason', and 'flag'.
    error_handling: If the description is missing or classification is ambiguous, it sets 'category' to 'Other' and 'flag' to 'NEEDS_REVIEW'.

  - name: batch_classify
    description: Reads an input CSV file, applies the classification logic to each row, and writes the results to an output CSV.
    input: Path to the input CSV file containing citizen complaints.
    output: Path to the generated output CSV file containing classified metadata.
    error_handling: Skips or flags malformed rows while ensuring the overall process completes for all readable entries.
