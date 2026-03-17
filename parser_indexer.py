
import os
from bs4 import BeautifulSoup 
from collections import Counter
import json
import math
import re   

# ===== STEP 1: Load Documents =====
PAGES_DIR = "pages"

def load_documents():
    documents = {}

    for filename in os.listdir(PAGES_DIR):
        if filename.endswith(".html"):
            filepath = os.path.join(PAGES_DIR, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                documents[filename] = f.read()

    return documents


docs = load_documents()
print("Total documents:", len(docs))


# ===== STEP 2: Extract Visible Text =====
def extract_text(html_content):
    soup = BeautifulSoup(html_content, "html.parser")

    
    for tag in soup(["script", "style"]):
        tag.decompose()

    text = soup.get_text()
    return text



def tokenize(text):
    text = text.lower()   # lowercase
    text = re.sub(r'[^a-z0-9\s]', '', text)  # punctuation remove
    tokens = text.split()   # split into words
    return tokens

def compute_tf(tokens):
    return Counter(tokens)

def build_inverted_index(doc_term_freq):
    inverted_index = {}

    for doc_id, tf_dict in doc_term_freq.items():
        for word, freq in tf_dict.items():

            if word not in inverted_index:
                inverted_index[word] = []

            inverted_index[word].append((doc_id, freq))

    return inverted_index

# ===== TESTING =====
doc_term_freq = {}

# Step 4 
for doc_id, html in docs.items():
    text = extract_text(html)
    tokens = tokenize(text)
    tf = compute_tf(tokens)
    doc_term_freq[doc_id] = tf


# Step 5 - Build inverted index
inverted_index = build_inverted_index(doc_term_freq)

print("\n===== SAMPLE INVERTED INDEX =====")
for word in list(inverted_index.keys())[:5]:
    print(word, "→", inverted_index[word])

    # ===== Task 6 - Save Inverted Index =====
with open("inverted_index.json", "w", encoding="utf-8") as f:
    json.dump(inverted_index, f)

print("\nInverted index saved to inverted_index.json")

# ===== Task 7 - Compute IDF =====
def compute_idf(inverted_index, total_docs):
    idf = {}

    for word, doc_list in inverted_index.items():
        doc_count = len(doc_list)
        idf[word] = math.log(total_docs / doc_count)

    return idf



idf_values = compute_idf(inverted_index, len(docs))

print("\n===== SAMPLE IDF VALUES =====")
for word in list(idf_values.keys())[:5]:
    print(word, ":", idf_values[word])

# ===== Task 8 - Save IDF =====
with open("idf.json", "w", encoding="utf-8") as f:
    json.dump(idf_values, f)

print("\nIDF saved to idf.json")



print("\n===== FINAL SUMMARY =====")
print("Total Documents:", len(docs))
print("Total Unique Words:", len(inverted_index))

print("\nSample Inverted Index Entries:")
for word in list(inverted_index.keys())[:5]:
    print(word, "→", inverted_index[word])

print("\nSample IDF Values:")
for word in list(idf_values.keys())[:5]:
    print(word, ":", idf_values[word])