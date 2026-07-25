import re
import random
from faker import Faker
from docx import Document
import spacy

fake = Faker()
nlp = spacy.load("en_core_web_lg")


doc = Document("input/Red Herring Prospectus.docx")

mapping = {}


EMAIL_PATTERN = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

PHONE_PATTERN = r'(\+\d{1,3}\s?)?\d{10}'

IP_PATTERN = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

SSN_PATTERN = r'\b\d{3}-\d{2}-\d{4}\b'

CREDIT_PATTERN = r'\b(?:\d[ -]*?){13,16}\b'

DOB_PATTERN = r'\b(?:\d{1,2}[/-]){2}\d{2,4}\b'




def get_fake(original, entity_type):

    if original in mapping:
        return mapping[original]

    if entity_type == "PERSON":
        value = fake.name()

    elif entity_type == "ORG":
        value = fake.company()

    elif entity_type == "EMAIL":
        value = fake.email()

    elif entity_type == "PHONE":
        value = fake.phone_number()

    elif entity_type == "ADDRESS":
        value = fake.address().replace("\n", ", ")

    elif entity_type == "IP":
        value = fake.ipv4()

    elif entity_type == "SSN":
        value = fake.ssn()

    elif entity_type == "CARD":
        value = fake.credit_card_number()

    elif entity_type == "DOB":
        value = str(fake.date_of_birth())

    else:
        value = "[REDACTED]"

    mapping[original] = value

    return value



def regex_replace(text):

    for email in re.findall(EMAIL_PATTERN, text):
        text = text.replace(email, get_fake(email, "EMAIL"))

    for phone in re.findall(PHONE_PATTERN, text):
        if isinstance(phone, tuple):
            phone = "".join(phone)
        text = text.replace(phone, get_fake(phone, "PHONE"))

    for ip in re.findall(IP_PATTERN, text):
        text = text.replace(ip, get_fake(ip, "IP"))

    for ssn in re.findall(SSN_PATTERN, text):
        text = text.replace(ssn, get_fake(ssn, "SSN"))

    for cc in re.findall(CREDIT_PATTERN, text):
        text = text.replace(cc, get_fake(cc, "CARD"))

    for dob in re.findall(DOB_PATTERN, text):
        text = text.replace(dob, get_fake(dob, "DOB"))

    return text



def ner_replace(text):

    try:
      doc = nlp(text)
    except Exception:
     return text

    entities = sorted(doc.ents, key=lambda x: len(x.text), reverse=True)

    IGNORE = {
        "Company",
        "Companies",
        "Offer",
        "Issue",
        "Equity",
        "Shares",
        "Share",
        "Promoter",
        "Promoters",
        "Regulation",
        "Regulations",
        "SEBI",
        "Board",
        "India",
        "Limited"
    }

    for ent in entities:

        value = ent.text.strip()

        if len(value) < 2:
            continue

        if value in IGNORE:
            continue

        if ent.label_ == "PERSON":

            # Ignore single-word person names
            if len(value.split()) < 2:
                continue

            text = text.replace(
                value,
                get_fake(value, "PERSON")
            )

        elif ent.label_ == "ORG":

            text = text.replace(
                value,
                get_fake(value, "ORG")
            )

        elif ent.label_ in ["GPE", "LOC", "FAC"]:

            # Ignore very small locations
            if len(value.split()) < 2:
                continue

            text = text.replace(
                value,
                get_fake(value, "ADDRESS")
            )

    return text


for para in doc.paragraphs:

    text = para.text

    text = regex_replace(text)

    text = ner_replace(text)

    para.text = text


for table in doc.tables:

    for row in table.rows:

        for cell in row.cells:

            text = cell.text

            text = regex_replace(text)

            text = ner_replace(text)

            cell.text = text


doc.save("output/redacted.docx")

print("Done!")

print("Unique entities replaced:", len(mapping))