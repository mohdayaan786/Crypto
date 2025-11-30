# All tables are standard DES specification tables

INITIAL_PERMUTATION = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9,  1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7,
]

FINAL_PERMUTATION = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25,
]

EXPANSION_TABLE = [
    32, 1, 2, 3, 4, 5,
    4,  5, 6, 7, 8, 9,
    8,  9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1,
]

P_BOX = [
    16, 7, 20, 21, 29, 12, 28, 17,
    1,  15, 23, 26, 5,  18, 31, 10,
    2,  8,  24, 14, 32, 27, 3,  9,
    19, 13, 30, 6,  22, 11, 4,  25,
]

S_BOXES = [
    [
        [14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
        [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
        [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
        [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13],
    ],
    [
        [15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
        [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
        [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
        [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9],
    ],
    [
        [10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
        [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
        [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
        [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12],
    ],
    [
        [7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
        [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
        [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
        [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14],
    ],
    [
        [2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
        [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
        [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
        [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3],
    ],
    [
        [12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
        [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
        [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
        [4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13],
    ],
    [
        [4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
        [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
        [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
        [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12],
    ],
    [
        [13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
        [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
        [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
        [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11],
    ],
]

PC1 = [
    57,49,41,33,25,17,9,
    1,58,50,42,34,26,18,
    10,2,59,51,43,35,27,
    19,11,3,60,52,44,36,
    63,55,47,39,31,23,15,
    7,62,54,46,38,30,22,
    14,6,61,53,45,37,29,
    21,13,5,28,20,12,4,
]

PC2 = [
    14,17,11,24,1,5,
    3,28,15,6,21,10,
    23,19,12,4,26,8,
    16,7,27,20,13,2,
    41,52,31,37,47,55,
    30,40,51,45,33,48,
    44,49,39,56,34,53,
    46,42,50,36,29,32,
]

LEFT_SHIFTS = [1,1,2,2,2,2,2,2, 1,2,2,2,2,2,2,1]


def apply_permutation(value: int, table: list[int], in_bits: int) -> int:
    """Generic bit permutation helper."""
    result = 0
    out_len = len(table)

    for idx, bit_pos in enumerate(table):
        # In DES tables, positions are 1-based from the MSB side.
        if value & (1 << (in_bits - bit_pos)):
            result |= 1 << (out_len - 1 - idx)

    return result


def split_block(block: int) -> tuple[int, int]:
    """Split 64-bit block into two 32-bit halves (L, R)."""
    left = (block >> 32) & 0xFFFFFFFF
    right = block & 0xFFFFFFFF
    return left, right


def merge_halves(left: int, right: int) -> int:
    """Combine two 32-bit halves back into a 64-bit block."""
    return ((left & 0xFFFFFFFF) << 32) | (right & 0xFFFFFFFF)


def expand_half(right: int) -> int:
    """32-bit → 48-bit expansion using the E table."""
    return apply_permutation(right, EXPANSION_TABLE, 32)


def sbox_layer(value48: int) -> int:
    """Apply all 8 S-boxes to a 48-bit input to produce 32 bits."""
    output = 0

    for box_index in range(8):
        # Extract 6 bits for this S-box (from MSB side)
        shift_amount = 42 - 6 * box_index
        block = (value48 >> shift_amount) & 0x3F  # 6-bit chunk

        # Row: outer bits (b5 and b0), Column: middle 4 bits
        row = ((block & 0x20) >> 4) | (block & 0x1)
        col = (block >> 1) & 0xF

        s_val = S_BOXES[box_index][row][col]
        output = (output << 4) | s_val

    return output


def round_function(right: int, subkey: int) -> int:
    """DES F-function: E → XOR K → S-boxes → P-box."""
    expanded = expand_half(right)
    mixed = expanded ^ subkey
    substituted = sbox_layer(mixed)
    permuted = apply_permutation(substituted, P_BOX, 32)
    return permuted


def generate_round_keys(key64: int) -> list[int]:
    """Generate 16 48-bit round keys from a 64-bit key (with parity bits)."""
    # Remove parity bits using PC1 → 56 bits
    key56 = apply_permutation(key64, PC1, 64)

    c = (key56 >> 28) & 0x0FFFFFFF
    d = key56 & 0x0FFFFFFF

    subkeys: list[int] = []

    for shift in LEFT_SHIFTS:
        # Rotate left within 28 bits
        c = ((c << shift) | (c >> (28 - shift))) & 0x0FFFFFFF
        d = ((d << shift) | (d >> (28 - shift))) & 0x0FFFFFFF

        cd = (c << 28) | d
        subkey = apply_permutation(cd, PC2, 56)
        subkeys.append(subkey)

    return subkeys


def des_encrypt_block(block64: int, key64: int) -> int:
    """Encrypt a single 64-bit block with DES."""
    round_keys = generate_round_keys(key64)

    state = apply_permutation(block64, INITIAL_PERMUTATION, 64)
    left, right = split_block(state)

    for k in round_keys:
        new_left = right
        new_right = left ^ round_function(right, k)
        left, right = new_left, new_right

    # Note the final swap of L and R
    pre_output = merge_halves(right, left)
    return apply_permutation(pre_output, FINAL_PERMUTATION, 64)


def des_decrypt_block(block64: int, key64: int) -> int:
    """Decrypt a single 64-bit block with DES."""
    round_keys = generate_round_keys(key64)[::-1]

    state = apply_permutation(block64, INITIAL_PERMUTATION, 64)
    left, right = split_block(state)

    for k in round_keys:
        new_left = right
        new_right = left ^ round_function(right, k)
        left, right = new_left, new_right

    pre_output = merge_halves(right, left)
    return apply_permutation(pre_output, FINAL_PERMUTATION, 64)


def demo_des_hex(plaintext_hex: str, key_hex: str) -> None:
    """Helper to show DES on hex strings (single 64-bit block)."""
    pt = int(plaintext_hex, 16)
    key = int(key_hex, 16)

    ct = des_encrypt_block(pt, key)
    recovered = des_decrypt_block(ct, key)

    print("Original Plaintext (Hex):", f"{pt:016X}")
    print("Encrypted (Hex):         ", f"{ct:016X}")
    print("Decrypted (Hex):         ", f"{recovered:016X}")


if __name__ == "__main__":
    # Example: single 8-byte block
    plaintext = "0123456789ABCDEF"
    key = "133457799BBCDFF1"
    demo_des_hex(plaintext, key)
