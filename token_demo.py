import tiktoken

# Load a tokenizer encoding
encoding = tiktoken.get_encoding('cl100k_base')

text = 'I am learning Python backend development.'

# Convert text into token IDs
tokens = encoding.encode(text)

print(f'Token ids: {tokens}')

# count tokens
print(f'Total tokens: {len(tokens)}')

# Convert token IDs back into text
for token in tokens:
    print(encoding.decode([token]))