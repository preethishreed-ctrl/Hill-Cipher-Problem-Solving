import numpy as np

# Convert letter to number (A=0 ... Z=25)
def char_to_num(c):
    return ord(c) - ord('A')

# Convert number back to letter
def num_to_char(n):
    return chr((n % 26) + ord('A'))

# Convert text string to numeric vector
def text_to_vector(text):
    return [char_to_num(c) for c in text]

# Convert numeric vector to text
def vector_to_text(vec):
    return ''.join(num_to_char(n) for n in vec)

# Pad plaintext to match block size
def pad_text(text, block_size):
    while len(text) % block_size != 0:
        text += "X"  # padding character
    return text

# Matrix modular inverse (mod 26)
def matrix_mod_inverse(matrix):
    det = int(np.round(np.linalg.det(matrix)))
    det_mod_inv = pow(det % 26, -1, 26)  # modular multiplicative inverse

    adj = np.round(det * np.linalg.inv(matrix)).astype(int)  # adjoint matrix
    return (det_mod_inv * adj) % 26

# Hill cipher encryption
def hill_encrypt(plaintext, key):
    n = key.shape[0]
    plaintext = pad_text(plaintext, n)
    vec = text_to_vector(plaintext)

    ciphertext = []

    for i in range(0, len(vec), n):
        block = np.array(vec[i:i+n])
        c = key.dot(block) % 26
        ciphertext.extend(c)

    return vector_to_text(ciphertext)

# Hill cipher decryption
def hill_decrypt(ciphertext, key):
    n = key.shape[0]
    vec = text_to_vector(ciphertext)

    key_inv = matrix_mod_inverse(key)
    plaintext = []

    for i in range(0, len(vec), n):
        block = np.array(vec[i:i+n])
        p = key_inv.dot(block) % 26
        plaintext.extend(p)

    return vector_to_text(plaintext)

# Example
key_matrix = np.array([[3, 3],
                       [2, 5]])

plaintext = "HELLO"
cipher = hill_encrypt(plaintext, key_matrix)
decoded = hill_decrypt(cipher, key_matrix)

print("Key Matrix:\n", key_matrix)
print("Plaintext:", plaintext)
print("Ciphertext:", cipher)
print("Decrypted:", decoded)