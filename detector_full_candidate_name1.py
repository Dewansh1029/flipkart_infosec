import sys
import pandas as pd
import json
import re

class PIIDetector:
    def __init__(self):
        self.name_pattern = re.compile(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b")

    def detect_name(self, text):
        if not isinstance(text, str):
            return None
        match = self.name_pattern.search(text)
        return match.group(0) if match else None

    def detect(self, record_json):
        pii = {}
        for key, value in record_json.items():
            if not isinstance(value, str):
                continue
            name = self.detect_name(value)
            if name:
                pii[key] = {"type": "name", "value": name}
        return pii

def process_file(input_file, output_file):
    df = pd.read_csv(input_file)
    detector = PIIDetector()
    results = []
    pii_count = 0
    for _, row in df.iterrows():
        try:
            data = json.loads(row["data_json"])
        except:
            data = {}
        pii = detector.detect(data)
        has_pii = bool(pii)
        if has_pii:
            pii_count += 1
        results.append((row["record_id"], has_pii, pii))
    pd.DataFrame(results, columns=["record_id", "has_pii", "pii_details"]).to_csv(output_file, index=False)
    print(f"Processed rows: {len(df)}")
    print(f"Records marked PII: {pii_count}")
    print("Preview (first rows):")
    for r in results[:5]:
        print("  ", r)
    print(f"Output written to: {output_file}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python detector_full_candidate_name.py <csv_file>")
        sys.exit(1)
    input_file = sys.argv[1]
    output_file = "redacted_output_candidate_full_name.csv"
    process_file(input_file, output_file)

if __name__ == "__main__":
    main()
