# Diffie–Hellman Key Exchange Demo (Small Example)

def mod_exp(base: int, exp: int, mod: int) -> int:
    """Efficient modular exponentiation."""
    result = 1
    base %= mod

    while exp > 0:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1

    return result


# Publicly known values
PRIME_P = 23       # Prime number
GENERATOR_G = 9    # Primitive root modulo P

print("=== Public Information ===")
print("Prime (P):", PRIME_P)
print("Base (G):", GENERATOR_G)

# Alice's private key
alice_private = 4
alice_public = mod_exp(GENERATOR_G, alice_private, PRIME_P)

print("\n=== Alice ===")
print("Private Key:", alice_private)
print("Public Key :", alice_public)

# Bob's private key
bob_private = 3
bob_public = mod_exp(GENERATOR_G, bob_private, PRIME_P)

print("\n=== Bob ===")
print("Private Key:", bob_private)
print("Public Key :", bob_public)

# Exchange & compute the shared secret key
alice_shared_key = mod_exp(bob_public, alice_private, PRIME_P)
bob_shared_key   = mod_exp(alice_public, bob_private, PRIME_P)

print("\n=== Shared Secret Computation ===")
print("Alice's Secret Key:", alice_shared_key)
print("Bob's Secret Key  :", bob_shared_key)
