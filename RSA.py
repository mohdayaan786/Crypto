# Simple RSA demonstration (not secure in real-world use)

def fast_mod_exp(base: int, exp: int, mod: int) -> int:
    """Efficient modular exponentiation."""
    result = 1
    base %= mod
    
    while exp > 0:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    
    return result


# RSA small key example (Public modulus and keys)
P, Q = 61, 53  # Two primes
MODULUS = P * Q  # n
PHI_N = (P - 1) * (Q - 1)

PUBLIC_EXP = 17    # e
PRIVATE_EXP = 2753 # d


def rsa_encrypt(message: int) -> int:
    """Encrypt integer message using RSA public key."""
    return fast_mod_exp(message, PUBLIC_EXP, MODULUS)


def rsa_decrypt(ciphertext: int) -> int:
    """Decrypt integer ciphertext using RSA private key."""
    return fast_mod_exp(ciphertext, PRIVATE_EXP, MODULUS)


if __name__ == "__main__":
    message = 65  # Plain number to encrypt

    encrypted = rsa_encrypt(message)
    decrypted = rsa_decrypt(encrypted)

    print("Original Message :", message)
    print("Encrypted Value  :", encrypted)
    print("Decrypted Value  :", decrypted)
