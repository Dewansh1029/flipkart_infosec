import sys
import pandas as pd
import json
import re

class PIIDetector:
    def __init__(self):
        self.name_pattern=re.compile(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b")
        
    def detect_name(self,text):
        if not isinstance(text,str):
            return None
        match =self.name_pattern.search(text)
        return match.group(0) if match else None
    def detect(self,record_json):
        pii={}
        for key, value in record_json.items():
            if not isinstance(value, str):
                continue
            name=self.detect_name(value)
            if name:
                pii[key]={"type":"name","value":name}
        return pii
def process_file(input_file, output_file):
    df=pd.read_csv(input_file)
    detector=PIIDetector()
    output_records=[]
    pii_count=0
    for index,row in df.iterrows():
        record_id =row.get("record_id")
        raw_data=row.get("data_json","{}")
        
        try:
            data_dict=json.loads(raw_data)
        except json.JSONDecodeError:
            data_dict={}
        detected_pii=detector.detect(data_dict)
        has_pii=bool(detected_pii)
        if has_pii:
            pii_count+=1
        output_records.append((record_id,has_pii,detected_pii))
    pd.DataFrame(output_records,columns=["record_id","has_pii","pii_details"]).to_csv(output_file,index=False)
    print(f"Processed rows:{len(df)}")
    print(f"Records marked PII:{pii_count}")
    print("Preview (first rows):")
    for rec in output_records[:5]:
        print(" ",rec)
    print(f"Output written to:{ output_file}")
        
def main():
    if len(sys.argv)<2:
        print("Usage:python detector_full_candidate_name.py<csv_file>")
        sys.exit(1)
    input_csv=sys.argv[1]
    output_csv="redacted_output_candidate_full_name.csv"
    process_file(input_csv,output_csv)
if __name__=="__main__":
    main()    
        