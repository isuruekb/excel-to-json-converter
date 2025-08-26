import pandas as pd
import math
import os
import sys

def main():
    print("=== Excel to JSON Converter ===")
    print("===============================================\n")
    print("Find me on github : https://github.com/isuruekb") 
    print("===============================================\n")
    

    # Ask user for Excel file path
    excel_file = input("Enter Excel file path (e.g., MyExcel.xlsx): ").strip()
    if not os.path.exists(excel_file):
        print(f"❌ File does not exist: {excel_file}")
        sys.exit(1)

    # Read Excel into DataFrame
    try:
        df = pd.read_excel(excel_file)
    except Exception as e:
        print(f"❌ Error reading Excel: {e}")
        sys.exit(1)

    # Ask user for chunk size
    chunk_size_input = input("Enter number of records per JSON file (default 100): ").strip()
    chunk_size = int(chunk_size_input) if chunk_size_input.isdigit() else 100

    # Create folder for JSON output
    output_folder = "json_output"
    os.makedirs(output_folder, exist_ok=True)

    # Convert all datetime columns to ISO 8601 format
    for col in df.select_dtypes(include=['datetime', 'datetimetz']).columns:
        df[col] = pd.to_datetime(df[col], errors='coerce').dt.strftime('%Y-%m-%dT%H:%M:%S')

    # Split DataFrame and save JSON files
    num_chunks = math.ceil(len(df) / chunk_size)
    for i in range(num_chunks):
        start = i * chunk_size
        end = start + chunk_size
        chunk = df.iloc[start:end]

        json_file = os.path.join(output_folder, f"CourseExamUsers_{i+1}.json")
        chunk.to_json(json_file, orient="records", indent=4, date_format='iso')

        print(f"✅ JSON file created: {json_file}")

    print("\n🎉 All JSON files created successfully!")
    
if __name__ == "__main__":
    main()
