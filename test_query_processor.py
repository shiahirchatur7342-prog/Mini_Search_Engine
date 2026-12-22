from query_processor import (
    validate_query,
    clean_query,
    normalize_query,
    tokenize_query,
    remove_stopwords,
    process_query
)


# Test 1: Query Validation
assert validate_query("python")[0] == True
assert validate_query("")[0] == False
assert validate_query("   ")[0] == False
assert validate_query(None)[0] == False
assert validate_query("a" * 201)[0] == False

print("PASS: Query Validation")


# Test 2: Query Cleaning
cleaned = clean_query("Python!!! Search?")
assert "!" not in cleaned
assert "?" not in cleaned

print("PASS: Query Cleaning")


# Test 3: Query Normalization
normalized = normalize_query("  HELLO    WORLD  ")
assert normalized == "hello world"

print("PASS: Query Normalization")


# Test 4: Query Tokenization
tokens = tokenize_query("learn python programming")
assert tokens == ["learn", "python", "programming"]

print("PASS: Query Tokenization")


# Test 5: Stopword Removal
filtered = remove_stopwords(["how", "to", "learn", "python"])
assert filtered == ["learn", "python"]

print("PASS: Stopword Removal")


# Test 6: Complete Query Processing
result = process_query("  HOW TO Learn PYTHON???  ")

assert result["valid"] == True
assert result["processed_query"] == "learn python"
assert result["filtered_tokens"] == ["learn", "python"]

print("PASS: Complete Query Processing")


# Test 7: Unicode Normalization
result = process_query("ＰＹＴＨＯＮ")

assert result["processed_query"] == "python"

print("PASS: Unicode Query Processing")


# Test 8: Stopwords Only
result = process_query("the is are")

assert result["valid"] == False
assert result["processed_query"] == ""

print("PASS: Stopword Only Query")


print("\nALL QUERY PROCESSOR TESTS PASSED!")