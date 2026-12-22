import re
import json
from pathlib import Path

with Path(__file__).with_name("tokenizer.json").open("r", encoding="utf-8") as file:
    loaded_vocabulary = json.load(file)

if not isinstance(loaded_vocabulary, list):
    raise ValueError("JSON file must contain a list")

if not all(isinstance(token, str) for token in loaded_vocabulary):
    raise ValueError("JSON file values must all be strings")

if "[UNK]" not in loaded_vocabulary:
    raise ValueError("[UNK] is missing from the vocabulary")

exists = []
for words in loaded_vocabulary:
    if words not in exists:
        exists.append(words)
    else:
        raise ValueError(f"Duplicate found: {words}")
    
# Assing a unique ID to every token
token_to_id = {
    token: index
    for index, token in enumerate(loaded_vocabulary) # enumerate gives both the pos. and value of each item
}

# conversts text into numerical IDs
def encode(text): 
    
    tokens = re.findall(r"\w+|[,.!?]", text) # Splits the sentence into individual tokens using regex
    # Loop through those characters
    # Look up each character in token_to_id
    # Collect the resulting IDs
    token_ids = []
    for token in tokens: # generate a dictionary mapping token to IDs
        token_id = token_to_id.get( # searches for the word
            token, 
            token_to_id["[UNK]"] # retrieves fallback ID
        )
        token_ids.append(token_id)
        if token not in token_to_id:
            print(f"{token} is an unknown token")
    return token_ids # Return the numerical sequence

def decode(token_ids):
    decoded_text = ""
    for token in token_ids:
        token_text = loaded_vocabulary[token]
        
        if token_text in [",", ".", "!", "?"]:
            decoded_text = decoded_text + token_text
        else:
            if decoded_text == "":
                decoded_text = decoded_text + token_text
            else:
                decoded_text = decoded_text + " " + token_text
    return decoded_text
test_cases = {
    "Good morning, Sir!": "Good morning, Sir!",
    "Good evening, Sir!": "Good evening, Sir!",
    "Good afternoon, Sir": "Good [UNK], Sir",
}
for sentence, expected in test_cases.items():
    encoded_text = encode(sentence)
    decoded_text = decode(encoded_text)
    if expected == decoded_text:
        print(f"PASS: {sentence}")
    else:
        raise AssertionError(f"Expected {expected!r}, got {decoded_text!r}")
