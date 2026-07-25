# 🔒 PII Redactor for DOCX Documents

An NLP-powered **Personally Identifiable Information (PII) Redaction Tool** that automatically detects and anonymizes sensitive information from Microsoft Word (`.docx`) documents while preserving the original document structure and formatting.

This project combines **Regular Expressions**, **spaCy Named Entity Recognition (NER)**, **Faker**, and **python-docx** to perform automated redaction of personal and organizational information.

---

## 📌 Features

- 🔍 Detects and anonymizes:
  - Person Names
  - Organization Names
  - Email Addresses
  - Phone Numbers
  - Addresses
  - Credit Card Numbers
  - Social Security Numbers (SSN)
  - IP Addresses
  - Dates of Birth

- 📝 Preserves document structure and formatting
- 📄 Supports Microsoft Word (.docx) documents
- 📊 Generates redaction statistics
- 📋 Creates replacement logs
- 📁 Generates mapping between original and anonymized entities
- 📑 Automatically creates an evaluation report

---

## 🛠️ Tech Stack

- Python 3.x
- spaCy
- python-docx
- Faker
- Regular Expressions (Regex)

---

## 📂 Project Structure

```text
PII_Redactor/
│
├── input/
│   └── Red Herring Prospectus.docx
│
├── output/
│   ├── redacted.docx
│   ├── mapping.json
│   ├── replacement_log.csv
│
├── main.py
├── evaluation_report.md
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/shubhamjha007/PII-Redactor.git
```

Move into the project directory

```bash
cd PII-Redactor
```

Install dependencies

```bash
pip install -r requirements.txt
```

Download the spaCy model

```bash
python -m spacy download en_core_web_sm
```

---

## ▶️ Usage

Place the input document inside the **input/** folder.

Run

```bash
python main.py
```

The generated files will be available in the **output/** folder.

---

## 📤 Generated Files

### 📄 redacted.docx

Redacted version of the original document.

### 📑 mapping.json

Stores the mapping between original entities and anonymized values.

Example

```json
{
    "John Doe": "David Smith",
    "ABC Pvt Ltd": "Johnson Group",
    "john@example.com": "robert@example.com"
}
```

---

### 📋 replacement_log.csv

Logs every replacement performed.

| Original | Replacement | Type |
|----------|-------------|------|
| John Doe | David Smith | PERSON |
| ABC Pvt Ltd | Johnson Group | ORG |

---

### 📊 evaluation_report.md

Automatically generated report containing

- Number of entities detected
- Redaction statistics
- Evaluation notes

---

## 🧠 Detection Approach

### Regex-based Detection

Used for structured entities including:

- Email Addresses
- Phone Numbers
- Credit Card Numbers
- IP Addresses
- SSNs
- Dates of Birth
- Company Names (heuristic pattern matching)

### Named Entity Recognition (NER)

spaCy is used to identify:

- PERSON
- ORG
- GPE
- LOC
- FAC

Detected entities are replaced with realistic synthetic values generated using the Faker library.

---

## 📈 Example Statistics

```
Summary

PERSON      : 80
ORG         : 399
EMAIL       : 25
PHONE       : 62
ADDRESS     : 17
CARD        : 1

Total Replacements : 584
```

---

## 🔮 Future Improvements

- Support PDF documents
- OCR support for scanned files
- Transformer-based NER (spaCy Transformer)
- Configurable entity selection
- Web interface using Streamlit or Flask
- Batch processing of multiple documents

---

## ⚠️ Limitations

- Designed primarily for English-language documents.
- NER accuracy depends on the selected spaCy model.
- Some complex legal or financial terms may require custom rules to reduce false positives.
- Formatting preservation is limited by how Microsoft Word stores text internally.

---

## 📚 Libraries Used

- spaCy
- Faker
- python-docx
- re
- json
- csv

---

## 👨‍💻 Author

**Shubham Kumar Jha**

B.Tech, Electronics & Communication Engineering  
National Institute of Technology Agartala

---

## 📜 License

This project is intended for educational and research purposes.