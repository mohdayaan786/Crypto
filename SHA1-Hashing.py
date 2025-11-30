import hashlib

def compute_sha1(data: str) -> str:
    """Generate SHA-1 hash for a given input string."""
    hasher = hashlib.sha1()
    hasher.update(data.encode('utf-8'))
    return hasher.hexdigest()


if __name__ == "__main__":
    message = "Pilli Uday Aditya"
    digest = compute_sha1(message)

    print("Input Text      :", message)
    print("SHA-1 Hash (Hex):", digest)
