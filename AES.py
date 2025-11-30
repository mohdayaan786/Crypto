# AES-128 implementation for a single 16-byte block (ECB style)

SBOX = [
    99,124,119,123,242,107,111,197,48,1,103,43,254,215,171,118,
    202,130,201,125,250,89,71,240,173,212,162,175,156,164,114,192,
    183,253,147,38,54,63,247,204,52,165,229,241,113,216,49,21,
    4,199,35,195,24,150,5,154,7,18,128,226,235,39,178,117,
    9,131,44,26,27,110,90,160,82,59,214,179,41,227,47,132,
    83,209,0,237,32,252,177,91,106,203,190,57,74,76,88,207,
    208,239,170,251,67,77,51,133,69,249,2,127,80,60,159,168,
    81,163,64,143,146,157,56,245,188,182,218,33,16,255,243,210,
    205,12,19,236,95,151,68,23,196,167,126,61,100,93,25,115,
    96,129,79,220,34,42,144,136,70,238,184,20,222,94,11,219,
    224,50,58,10,73,6,36,92,194,211,172,98,145,149,228,121,
    231,200,55,109,141,213,78,169,108,86,244,234,101,122,174,8,
    186,120,37,46,28,166,180,198,232,221,116,31,75,189,139,138,
    112,62,181,102,72,3,246,14,97,53,87,185,134,193,29,158,
    225,248,152,17,105,217,142,148,155,30,135,233,206,85,40,223,
    140,161,137,13,191,230,66,104,65,153,45,15,176,84,187,22,
]

INV_SBOX = [
    82,9,106,213,48,54,165,56,191,64,163,158,129,243,215,251,
    124,227,57,130,155,47,255,135,52,142,67,68,196,222,233,203,
    84,123,148,50,166,194,35,61,238,76,149,11,66,250,195,78,
    8,46,161,102,40,217,36,178,118,91,162,73,109,139,209,37,
    114,248,246,100,134,104,152,22,212,164,92,204,93,101,182,146,
    108,112,72,80,253,237,185,218,94,21,70,87,167,141,157,132,
    144,216,171,0,140,188,211,10,247,228,88,5,184,179,69,6,
    208,44,30,143,202,63,15,2,193,175,189,3,1,19,138,107,
    58,145,17,65,79,103,220,234,151,242,207,206,240,180,230,115,
    150,172,116,34,231,173,53,133,226,249,55,232,28,117,223,110,
    71,241,26,113,29,41,197,137,111,183,98,14,170,24,190,27,
    252,86,62,75,198,210,121,32,154,219,192,254,120,205,90,244,
    31,221,168,51,136,7,199,49,177,18,16,89,39,128,236,95,
    96,81,127,169,25,181,74,13,45,229,122,159,147,201,156,239,
    160,224,59,77,174,42,245,176,200,235,187,60,131,83,153,97,
    23,43,4,126,186,119,214,38,225,105,20,99,85,33,12,125,
]

RCON = [0x00,0x01,0x02,0x04,0x08,0x10,0x20,0x40,0x80,0x1B,0x36]


# ---------- Key schedule helpers ----------

def sub_word_bytes(word: list[int]) -> list[int]:
    """Apply S-box to each byte of a 4-byte word."""
    return [SBOX[b] for b in word]


def rotate_word(word: list[int]) -> list[int]:
    """Rotate 4-byte word left by one byte."""
    return word[1:] + word[:1]


def expand_key_128(key: bytes) -> list[list[int]]:
    """
    AES-128 key schedule.
    :param key: 16-byte key
    :return: list of 44 words, each 4 bytes (176 bytes total)
    """
    Nk, Nb, Nr = 4, 4, 10  # AES-128 parameters

    # First Nk words come directly from the key
    words: list[list[int]] = [list(key[4 * i:4 * i + 4]) for i in range(Nk)]

    # Generate the remaining words
    for i in range(Nk, Nb * (Nr + 1)):
        temp = words[i - 1][:]

        if i % Nk == 0:
            temp = rotate_word(temp)
            temp = sub_word_bytes(temp)
            temp[0] ^= RCON[i // Nk]

        new_word = [words[i - Nk][j] ^ temp[j] for j in range(4)]
        words.append(new_word)

    return words


# ---------- Core AES transformations ----------

def add_round_key(state: list[list[int]], words: list[list[int]], round_idx: int) -> None:
    """XOR state with 4 words of the expanded key for the given round."""
    for r in range(4):
        for c in range(4):
            state[r][c] ^= words[round_idx * 4 + c][r]


def sub_bytes(state: list[list[int]]) -> None:
    """Byte-wise S-box substitution."""
    for r in range(4):
        for c in range(4):
            state[r][c] = SBOX[state[r][c]]


def inv_sub_bytes(state: list[list[int]]) -> None:
    """Inverse S-box substitution."""
    for r in range(4):
        for c in range(4):
            state[r][c] = INV_SBOX[state[r][c]]


def shift_rows(state: list[list[int]]) -> None:
    """Cyclically shift rows left by 0,1,2,3 bytes."""
    state[1] = state[1][1:] + state[1][:1]
    state[2] = state[2][2:] + state[2][:2]
    state[3] = state[3][3:] + state[3][:3]


def inv_shift_rows(state: list[list[int]]) -> None:
    """Inverse row shifts (right by 0,1,2,3 bytes)."""
    state[1] = state[1][-1:] + state[1][:-1]
    state[2] = state[2][-2:] + state[2][:-2]
    state[3] = state[3][-3:] + state[3][:-3]


def xtime(a: int) -> int:
    """Multiply by x in GF(2^8)."""
    if a & 0x80:
        return ((a << 1) ^ 0x1B) & 0xFF
    return (a << 1) & 0xFF


def mix_single_column(col: list[int]) -> None:
    """Mix one column in-place (standard AES MixColumns)."""
    t = col[0] ^ col[1] ^ col[2] ^ col[3]
    u = col[0]
    col[0] ^= t ^ xtime(col[0] ^ col[1])
    col[1] ^= t ^ xtime(col[1] ^ col[2])
    col[2] ^= t ^ xtime(col[2] ^ col[3])
    col[3] ^= t ^ xtime(col[3] ^ u)


def mix_columns(state: list[list[int]]) -> None:
    """Apply MixColumns to all 4 columns."""
    for c in range(4):
        column = [state[r][c] for r in range(4)]
        mix_single_column(column)
        for r in range(4):
            state[r][c] = column[r]


def gf_mul(a: int, b: int) -> int:
    """Multiply two bytes in GF(2^8) using Russian peasant multiplication."""
    res = 0
    for _ in range(8):
        if b & 1:
            res ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= 0x1B
        b >>= 1
    return res


def inv_mix_columns(state: list[list[int]]) -> None:
    """Inverse MixColumns transformation."""
    for c in range(4):
        a = [state[r][c] for r in range(4)]
        s0 = gf_mul(a[0], 14) ^ gf_mul(a[1], 11) ^ gf_mul(a[2], 13) ^ gf_mul(a[3], 9)
        s1 = gf_mul(a[0], 9)  ^ gf_mul(a[1], 14) ^ gf_mul(a[2], 11) ^ gf_mul(a[3], 13)
        s2 = gf_mul(a[0], 13) ^ gf_mul(a[1], 9)  ^ gf_mul(a[2], 14) ^ gf_mul(a[3], 11)
        s3 = gf_mul(a[0], 11) ^ gf_mul(a[1], 13) ^ gf_mul(a[2], 9)  ^ gf_mul(a[3], 14)
        state[0][c], state[1][c], state[2][c], state[3][c] = s0, s1, s2, s3


# ---------- State/bytes conversion ----------

def bytes_to_state(b: bytes) -> list[list[int]]:
    """
    Convert 16 bytes -> 4x4 state matrix.
    AES uses column-major order: state[row][col].
    """
    arr = list(b)
    return [[arr[row + 4 * col] for col in range(4)] for row in range(4)]


def state_to_bytes(state: list[list[int]]) -> bytes:
    """Convert 4x4 state matrix back to 16 bytes (column-major)."""
    out: list[int] = []
    for col in range(4):
        for row in range(4):
            out.append(state[row][col])
    return bytes(out)


# ---------- Block-level AES-128 ----------

def aes_encrypt_block(block16: bytes, key16: bytes) -> bytes:
    """Encrypt a single 16-byte block with AES-128."""
    if len(block16) != 16 or len(key16) != 16:
        raise ValueError("Both plaintext block and key must be 16 bytes.")

    state = bytes_to_state(block16)
    expanded_key = expand_key_128(key16)

    add_round_key(state, expanded_key, 0)

    for rnd in range(1, 10):
        sub_bytes(state)
        shift_rows(state)
        mix_columns(state)
        add_round_key(state, expanded_key, rnd)

    sub_bytes(state)
    shift_rows(state)
    add_round_key(state, expanded_key, 10)

    return state_to_bytes(state)


def aes_decrypt_block(block16: bytes, key16: bytes) -> bytes:
    """Decrypt a single 16-byte block with AES-128."""
    if len(block16) != 16 or len(key16) != 16:
        raise ValueError("Both ciphertext block and key must be 16 bytes.")

    state = bytes_to_state(block16)
    expanded_key = expand_key_128(key16)

    add_round_key(state, expanded_key, 10)

    for rnd in range(9, 0, -1):
        inv_shift_rows(state)
        inv_sub_bytes(state)
        add_round_key(state, expanded_key, rnd)
        inv_mix_columns(state)

    inv_shift_rows(state)
    inv_sub_bytes(state)
    add_round_key(state, expanded_key, 0)

    return state_to_bytes(state)


# ---------- Small demo helpers ----------

def aes_hex_demo(pt_hex: str, key_hex: str) -> None:
    """Demo AES on hex inputs."""
    pt = bytes.fromhex(pt_hex)
    key = bytes.fromhex(key_hex)

    ct = aes_encrypt_block(pt, key)
    dt = aes_decrypt_block(ct, key)

    print("Original Plaintext (Hex):", pt.hex().upper())
    print("Encrypted (Hex):         ", ct.hex().upper())
    print("Decrypted (Hex):         ", dt.hex().upper())


def aes_string_demo(pt_str: str, key_str: str) -> None:
    """Demo AES on 16-char ASCII strings (no padding)."""
    if len(pt_str) != 16:
        raise ValueError("Plaintext must be exactly 16 characters.")
    if len(key_str) != 16:
        raise ValueError("Key must be exactly 16 characters.")

    pt = pt_str.encode()
    key = key_str.encode()

    ct = aes_encrypt_block(pt, key)
    dt = aes_decrypt_block(ct, key)

    print("Original Plaintext:", pt_str)
    print("Plaintext (Hex):   ", pt.hex().upper())
    print("Encrypted (Hex):   ", ct.hex().upper())
    print("Decrypted Text:    ", dt.decode())


if __name__ == "__main__":
    # Example usage (single 16-byte block)
    pt = "Two One Nine Two"
    key = "Thats my Kung Fu"
    aes_string_demo(pt, key)
