"""
UC-0A — Complaint Classifier
Starter file. Build this using the RICE → agents.md → skills.md → CRAFT workflow.
"""
import argparse
import csv
import os

def classify_complaint(row: dict) -> dict:
    """
    Classifies a single complaint row into a category, priority, reason, and review flag.
    Rules:
    - Urgent if description contains: injury, child, school, hospital, ambulance, fire, hazard, fell, collapse.
    - Category must be from allowed list.
    - Reason must cite specific words.
    - Flag NEEDS_REVIEW if ambiguous or description missing.
    """
    description = row.get("description", "").lower()
    complaint_id = row.get("complaint_id", "N/A")
    
    # Defaults
    category = "Other"
    priority = "Standard"
    reason = ""
    flag = ""

    # Rule: If description is missing or empty
    if not description.strip():
        return {
            "complaint_id": complaint_id,
            "category": "Other",
            "priority": "Low",
            "reason": "Description is missing from the record.",
            "flag": "NEEDS_REVIEW"
        }

    # Priority Logic: Check for Urgent Keywords
    urgent_keywords = ["injury", "child", "school", "hospital", "ambulance", "fire", "hazard", "fell", "collapse"]
    found_urgent = [word for word in urgent_keywords if word in description]
    
    if found_urgent:
        priority = "Urgent"
        priority_trigger = found_urgent[0]
    else:
        priority = "Standard"
        priority_trigger = None

    # Category Logic: Keyword-based mapping
    taxonomy = {
        "Pothole": ["pothole", "hole", "crater"],
        "Flooding": ["flood", "water", "overflow", "leak"],
        "Streetlight": ["light", "lamp", "dark", "street-light"],
        "Waste": ["waste", "garbage", "trash", "litter", "dump"],
        "Noise": ["noise", "loud", "sound", "volume"],
        "Road Damage": ["road", "pavement", "crack", "surface"],
        "Heritage Damage": ["heritage", "statue", "monument", "landmark"],
        "Heat Hazard": ["heat", "hot", "sun", "temperature"],
        "Drain Blockage": ["drain", "sewage", "clog", "sewer"]
    }

    found_category = "Other"
    category_trigger = ""
    for cat, keywords in taxonomy.items():
        for kw in keywords:
            if kw in description:
                found_category = cat
                category_trigger = kw
                break
        if found_category != "Other":
            break

    category = found_category
    
    # Reason and Flag Construction
    if category == "Other":
        flag = "NEEDS_REVIEW"
        reason = "The description does not match any predefined categories."
    else:
        reason = f"Classified as {category} because description mentions '{category_trigger}'"
        if priority == "Urgent":
            reason += f" and marked Urgent due to '{priority_trigger}'."
        else:
            reason += "."

    return {
        "complaint_id": complaint_id,
        "category": category,
        "priority": priority,
        "reason": reason,
        "flag": flag
    }


def batch_classify(input_path: str, output_path: str):
    """
    Read input CSV, apply classification logic per row, and write output CSV.
    """
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' not found.")
        return

    fieldnames = ["complaint_id", "category", "priority", "reason", "flag"]
    results = []

    try:
        with open(input_path, mode='r', encoding='utf-8') as infile:
            reader = csv.DictReader(infile)
            for row in reader:
                if not row: continue
                try:
                    classified_row = classify_complaint(row)
                    results.append(classified_row)
                except Exception as row_error:
                    results.append({
                        "complaint_id": row.get("complaint_id", "UNKNOWN"),
                        "category": "Other",
                        "priority": "Low",
                        "reason": f"System error: {str(row_error)}",
                        "flag": "NEEDS_REVIEW"
                    })

        with open(output_path, mode='w', encoding='utf-8', newline='') as outfile:
            writer = csv.DictWriter(outfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)

    except Exception as e:
        print(f"Critical error during batch process: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="UC-0A Complaint Classifier")
    parser.add_argument("--input",  required=True, help="Path to test_[city].csv")
    parser.add_argument("--output", required=True, help="Path to write results CSV")
    args = parser.parse_args()
    batch_classify(args.input, args.output)
    print(f"Done. Results written to {args.output}")
