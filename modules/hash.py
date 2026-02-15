import hashlib

# text = "Hello World"
# hash_object = hashlib.sha256(text.encode())
# hash_digest = hash_object.hexdigest()
# print("SHA Hash of", text,"is",hash_digest)

def hash_file(file_path):
    h = hashlib.new("sha256")
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(1024)
            if chunk == b"":
                break
            h.update(chunk)
    return h.hexdigest()

def verify_integrity(file1, file2):
    hash1 = hash_file(file1)
    hahs2 = hash_file(file2)
    print("\nChecking integrity between ", file1, " and ", file2)
    if hash1 == hahs2:
        return "File is intact. No  modifiactions have been made."
    return "File has been modified. Possibly unsafe."

if __name__ == "__main__":
    print("SHA Hash of File is: ", hash_file(r"sample_files\sample.txt"))
    print(verify_integrity(r"", r""))
    print(verify_integrity(r"",  r""))