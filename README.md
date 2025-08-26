# 📊 Excel to JSON Converter  

This is a simple Python script that converts Excel files (`.xlsx`) into JSON files in chunks.  
It is useful when dealing with large Excel files that need to be split into smaller, structured JSON files.  

---

## 🚀 Features  
- Reads Excel (`.xlsx`) files and converts them into JSON format  
- Supports splitting into multiple JSON files (chunking)  
- Converts all **datetime columns** into **ISO 8601 format** (`YYYY-MM-DDTHH:MM:SS`)  
- Creates a dedicated `json_output/` folder for the generated files  
- Interactive CLI prompts for file path and chunk size  

---

## 📥 Download  

You can use this tool in **two ways**:  

### 🔹 1. Run with Python (Source Code)  
Clone this repo and run the script:  

```bash
git clone https://github.com/your-username/excel-to-json-converter.git
cd excel-to-json-converter
pip install -r requirements.txt
python ExcelToJsonConverter.py
```

### 🔹 2. Use the Windows `.exe` (No Python Needed)  
If you don’t want to install Python:  

1. Go to the [Releases page](https://github.com/isuruekb/excel-to-json-converter/releases).  
2. Download **ExcelToJsonConverter.exe**.  
3. Run it by double-clicking or from terminal:  
   ```bash
   ExcelToJsonConverter.exe
   ```
4. Follow the prompts for file path and chunk size.  

✅ Works on Windows without Python installed.  

---

## 📌 Example Output  

**Excel Input:**  

| Name     | Date                | Score |  
|----------|---------------------|-------|  
| Alice    | 2025-02-28 08:10:17 | 95    |  
| Bob      | 2025-02-28 09:05:42 | 87    |  

**JSON Output:**  

```json
[
    {
        "Name": "Alice",
        "Date": "2025-02-28T08:10:17",
        "Score": 95
    },
    {
        "Name": "Bob",
        "Date": "2025-02-28T09:05:42",
        "Score": 87
    }
]
```

---

## ⚡ Notes  
- `.exe` version is Windows-only  
- Source code runs on any OS with Python 3.x installed  
- Large files are automatically split into chunks to avoid memory issues  
- Dates are standardized into **ISO 8601**  

---

## 👨‍💻 Author  
Developed by [Isuru](https://github.com/isuruekb) ✨  
