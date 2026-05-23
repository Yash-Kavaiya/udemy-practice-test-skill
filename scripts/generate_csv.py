#!/usr/bin/env python3
"""
Udemy Practice Test CSV Generator Script
Usage: Modify the `questions` list and run to generate a properly formatted CSV.

Install: pip install (no external deps - uses stdlib only)
"""
import csv
import io
import sys
from pathlib import Path


def generate_csv(questions, output_path=None):
    """
    Generate Udemy practice test CSV from a list of question dicts.
    
    Each question dict should have:
        - question: str (the question text)
        - type: str ("multiple-choice" or "multi-select")
        - options: list of dicts with "text" and "explanation" keys (2-6 options)
        - correct: list of ints (1-indexed correct answer positions)
        - overall: str (overall explanation)
        - domain: str (topic/category)
    
    Returns: CSV content as string
    """
    output = io.StringIO()
    writer = csv.writer(output, quoting=csv.QUOTE_MINIMAL)

    # Header
    writer.writerow([
        "Question", "Question Type",
        "Answer Option 1", "Explanation 1",
        "Answer Option 2", "Explanation 2",
        "Answer Option 3", "Explanation 3",
        "Answer Option 4", "Explanation 4",
        "Answer Option 5", "Explanation 5",
        "Answer Option 6", "Explanation 6",
        "Correct Answers", "Overall Explanation", "Domain"
    ])

    for q in questions:
        row = [q["question"], q["type"]]
        # Pad to 6 options
        options = q["options"] + [{"text": "", "explanation": ""}] * (6 - len(q["options"]))
        for opt in options[:6]:
            row.append(opt["text"])
            row.append(opt["explanation"])
        # Correct answers
        row.append(",".join(str(c) for c in q["correct"]))
        row.append(q["overall"])
        row.append(q["domain"])
        writer.writerow(row)

    csv_content = output.getvalue()

    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            f.write(csv_content)
        print(f"CSV saved to: {output_path}")
        print(f"Total questions: {len(questions)}")
    
    return csv_content


def validate_questions(questions):
    """Validate question format before generating CSV."""
    errors = []
    warnings = []
    
    for i, q in enumerate(questions, 1):
        # Required fields
        if not q.get("question"):
            errors.append(f"Q{i}: Missing question text")
        if q.get("type") not in ("multiple-choice", "multi-select"):
            errors.append(f"Q{i}: Invalid type '{q.get('type')}' - must be 'multiple-choice' or 'multi-select'")
        
        # Options validation
        num_options = len(q.get("options", []))
        if num_options < 2:
            errors.append(f"Q{i}: Need at least 2 options, got {num_options}")
        if num_options > 6:
            errors.append(f"Q{i}: Max 6 options allowed, got {num_options}")
        if num_options < 4:
            warnings.append(f"Q{i}: Only {num_options} options - recommend 4+ for exam realism")
        
        # Correct answers validation
        if not q.get("correct"):
            errors.append(f"Q{i}: No correct answers specified")
        elif q.get("type") == "multiple-choice" and len(q["correct"]) != 1:
            errors.append(f"Q{i}: multiple-choice must have exactly 1 correct answer, got {len(q['correct'])}")
        elif q.get("type") == "multi-select" and len(q.get("correct", [])) < 2:
            errors.append(f"Q{i}: multi-select must have 2+ correct answers, got {len(q.get('correct', []))}")
        
        # Range check
        for c in q.get("correct", []):
            if c < 1 or c > num_options:
                errors.append(f"Q{i}: Correct answer {c} out of range (1-{num_options})")
        
        # Length warnings
        if q.get("question") and len(q["question"]) > 600:
            warnings.append(f"Q{i}: Question text is {len(q['question'])} chars (recommended <600)")
        for j, opt in enumerate(q.get("options", []), 1):
            if opt.get("text") and len(opt["text"]) > 200:
                warnings.append(f"Q{i} Option {j}: Text is {len(opt['text'])} chars (recommended <200)")
        
        # Domain check
        if not q.get("domain"):
            warnings.append(f"Q{i}: No domain specified")
    
    # Print results
    if errors:
        print("ERRORS (must fix):")
        for e in errors:
            print(f"  ✗ {e}")
    
    if warnings:
        print("WARNINGS (recommended fixes):")
        for w in warnings:
            print(f"  ⚠ {w}")
    
    if not errors:
        print(f"✓ All {len(questions)} questions validated successfully!")
        return True
    else:
        print(f"\n✗ {len(errors)} error(s) found. Fix before uploading.")
        return False


if __name__ == "__main__":
    # Example usage
    questions = [
        {
            "question": "What is the primary purpose of a VPC in AWS?",
            "type": "multiple-choice",
            "options": [
                {"text": "To host static websites", "explanation": "S3 and CloudFront handle static hosting, not VPC."},
                {"text": "To provide isolated network environment in the cloud", "explanation": "A VPC provides a logically isolated section of the AWS cloud where you can launch resources in a virtual network you define."},
                {"text": "To manage DNS records", "explanation": "DNS management is handled by Route 53, not VPC."},
                {"text": "To store objects", "explanation": "Object storage is provided by Amazon S3, not VPC."},
            ],
            "correct": [2],
            "overall": "A Virtual Private Cloud (VPC) is a logically isolated section of the AWS Cloud where you can launch AWS resources in a virtual network that you define.",
            "domain": "AWS Networking"
        },
        {
            "question": "Which of the following are valid EC2 instance states? (Select ALL that apply)",
            "type": "multi-select",
            "options": [
                {"text": "running", "explanation": "Running is a valid EC2 state - the instance is launched and operational."},
                {"text": "stopped", "explanation": "Stopped is a valid EC2 state - the instance exists but is not running."},
                {"text": "paused", "explanation": "Paused is NOT a valid EC2 instance state."},
                {"text": "terminated", "explanation": "Terminated is a valid EC2 state - the instance has been permanently deleted."},
                {"text": "hibernating", "explanation": "Hibernating is NOT a standard EC2 state - it shows as 'stopped'."},
            ],
            "correct": [1, 2, 4],
            "overall": "EC2 instances go through these lifecycle states: pending, running, stopping, stopped, shutting-down, and terminated.",
            "domain": "AWS Compute"
        }
    ]
    
    if validate_questions(questions):
        output_path = sys.argv[1] if len(sys.argv) > 1 else "practice_test_output.csv"
        generate_csv(questions, output_path)
