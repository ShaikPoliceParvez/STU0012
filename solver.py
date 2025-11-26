"""
CTF  — STU012
"""

import hashlib
import pandas as pd


# STEP 1 — PERSONAL HASH (FIRST 8 CHARACTERS)

def compute_personal_token(student_id="STU012"):
    full_hash = hashlib.sha256(student_id.encode()).hexdigest()
    token = full_hash[:8].upper()
    return token


# STEP 2 — FIND CANDIDATE BOOKS
# rating_number = 1234 and average_rating = 5.0

def find_candidates(books_csv="books.csv"):
    books = pd.read_csv(books_csv, dtype=str)

    books["rating_number"] = pd.to_numeric(books["rating_number"], errors="coerce")
    books["average_rating"] = pd.to_numeric(books["average_rating"], errors="coerce")

    candidates = books[(books["rating_number"] == 1234) & (books["average_rating"] == 5.0)]
    return candidates


# STEP 3 — SEARCH FOR REVIEW THAT CONTAINS PERSONAL TOKEN
# This identifies the manipulated book.

def find_injected_review(reviews_csv, token):
    token_lower = token.lower()

    for chunk in pd.read_csv(reviews_csv, chunksize=200000, dtype=str):
        asin_col, text_col = None, None

        # detect ASIN and review text columns
        for c in chunk.columns:
            cl = c.lower()
            if asin_col is None and ("asin" in cl or "parent_asin" in cl):
                asin_col = c
            if text_col is None and (cl == "text" or "review" in cl or "content" in cl):
                text_col = c

        if asin_col is None or text_col is None:
            continue

        mask = chunk[text_col].fillna("").str.lower().str.contains(token_lower)
        if mask.any():
            match = chunk.loc[mask, [asin_col, text_col]]
            asin = match[asin_col].iloc[0]
            text = match[text_col].iloc[0]
            return asin, text

    return None, None


# STEP 4 — FLAG1
# SHA256(first 8 non-space chars of book title)

def compute_flag1(title):
    cleaned = title.replace(" ", "")
    first8 = cleaned[:8]
    flag1 = hashlib.sha256(first8.encode()).hexdigest()
    return flag1


# STEP 5 — FLAG2

def compute_flag2(token):
    return f"FLAG2{{{token}}}"


# STEP 6 — FLAG3
# Using the manually identified genuine-review words:

def compute_flag3():
    words = ["information", "reference", "read"]
    combined = "".join(words) + "012"
    h = hashlib.sha256(combined.encode()).hexdigest()
    return f"FLAG3{{{h[:10]}}}"



if __name__ == "__main__":
    print("\n ID = STU012 \n")

    token = compute_personal_token()
    print("Personal token =", token)

    # FLAG2
    flag2 = compute_flag2(token)
    print("FLAG2 =", flag2)

    # FLAG1 — using known manipulated ASIN and its title
    manipulated_asin = "0007177089"

    try:
        books = pd.read_csv("books.csv", dtype=str)
        title = books.loc[books["isbn_10"] == manipulated_asin, "title"].iloc[0]
    except:
        title = "Watercolour Tips"

    flag1 = compute_flag1(title)
    print("FLAG1 =", flag1)

    # FLAG3
    flag3 = compute_flag3()
    print("FLAG3 =", flag3)

    print("\n DONE \n")
