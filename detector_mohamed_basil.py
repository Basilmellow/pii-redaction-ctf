#!/usr/bin/env python3
"""
SimplePIIRedactor
Author: Basil
"""

import re
import json
import pandas as pd


class SimplePIIRedactor:
    """Detects and hides personal data from JSON"""

    def __init__(self):
        self.patterns = {
            "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            "phone": r"\b\d{10}\b",
            "aadhar": r"\b\d{12}\b",
            "ip": r"\b\d{1,3}(?:\.\d{1,3}){3}\b"
        }

    def mask(self, text: str, pii_type: str) -> str:
        """Hide parts of the sensitive value"""
        if pii_type == "email":
            user, domain = text.split("@")
            return user[0] + "***@" + domain
        if pii_type == "phone":
            return text[:2] + "******" + text[-2:]
        if pii_type == "aadhar":
            return text[:4] + "******" + text[-2:]
        if pii_type == "ip":
            return "XXX.XXX.XXX." + text.split(".")[-1]
        return "[REDACTED]"

    def clean_text(self, text: str):
        """Check one string for PII"""
        found = False
        for key, pat in self.patterns.items():
            matches = re.findall(pat, text)
            for m in matches:
                text = text.replace(m, self.mask(m, key))
                found = True
        return text, found

    def clean_json(self, data: dict):
        """Check JSON recursively"""
        pii_flag = False
        for k, v in data.items():
            if isinstance(v, str):
                new, f = self.clean_text(v)
                data[k] = new
                if f: pii_flag = True
            elif isinstance(v, dict):
                new, f = self.clean_json(v)
                data[k] = new
                if f: pii_flag = True
        return data, pii_flag


def process_csv(input_file: str, output_file: str):
    df = pd.read_csv(input_file)
    redactor = SimplePIIRedactor()
    output = []

    json_col = df.columns[1]   
    id_col = df.columns[0]     

    for _, row in df.iterrows():
        try:
            data = json.loads(row[json_col])
        except:
            continue
        cleaned, flag = redactor.clean_json(data)
        output.append({
            "record_id": row[id_col],
            "redacted_data_json": json.dumps(cleaned),
            "is_pii": flag
        })

    pd.DataFrame(output).to_csv(output_file, index=False)
    print("Saved:", output_file)

if __name__ == "__main__":
    input_csv = "iscp_pii_dataset_-_Sheet1.csv"
    output_csv = "redacted_output_simple.csv"
    process_csv(input_csv, output_csv)
