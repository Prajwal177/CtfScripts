# Bruteforce approach — last XOR key character

This script bruteforces the **last XOR encryption key character**, because the **first four key characters** can be simply recovered by XORing the ciphertext bytes with the known text `"THM{"`.

* **Known plaintext:** `"THM{"`
* **Key length:** `5` (determined from the encryptor's sample source code)
* **Idea:** recover `key[0..3]` by XORing the corresponding ciphertext bytes with the bytes of `"THM{"`, then brute-force the final key byte (0–255) to obtain the full 5-byte key.
