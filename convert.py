#!/usr/bin/env python3
import json
import sys
import os

def convert_json_to_markdown(json_path, md_path):
    """
    Reads a JSON file containing a list of Q&A dictionaries:
    [{"q": "question", "a": "answer"}, ...]
    and writes it out as a formatted Markdown file.
    """
    if not os.path.exists(json_path):
        print(f"Error: JSON file not found at '{json_path}'", file=sys.stderr)
        sys.exit(1)

    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: Failed to parse JSON file. {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading JSON file: {e}", file=sys.stderr)
        sys.exit(1)

    if not isinstance(data, list):
        print("Error: JSON root must be a list of objects.", file=sys.stderr)
        sys.exit(1)

    markdown_lines = []
    markdown_lines.append("# Questions and Answers\n")

    for index, item in enumerate(data, 1):
        if not isinstance(item, dict):
            print(f"Warning: Skipping item at index {index} because it is not an object.", file=sys.stderr)
            continue
        
        question = item.get('q', '').strip()
        answer = item.get('a', '').strip()

        if not question and not answer:
            continue

        markdown_lines.append(f"#### Q{index}: {question}")
        markdown_lines.append(f"{answer}\n")

    # Write output markdown
    try:
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(markdown_lines))
        print(f"Successfully converted JSON to Markdown: '{md_path}'")
    except Exception as e:
        print(f"Error writing Markdown file: {e}", file=sys.stderr)
        sys.exit(1)

def main():
    if len(sys.argv) < 3:
        print("Usage: python3 convert.py <input_json_file> <output_markdown_file>")
        sys.exit(1)

    json_path = sys.argv[1]
    md_path = sys.argv[2]
    convert_json_to_markdown(json_path, md_path)

if __name__ == "__main__":
    main()
