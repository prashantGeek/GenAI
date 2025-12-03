import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "hello world, how are you?, I hope you're having a great day!"

encoded = enc.encode(text)

print("Encoded token:", encoded)

decoded = enc.decode(encoded)
print("decoded text:", decoded)