# ASTU Cryptography CTF – Four Challenges

## challenge Overview

This repository contains my solutions to the ASTU Cryptography CTF organized by the ASTU Excellence Club as part of the Cybersecurity Bootcamp.

The project focuses on understanding and solving different cryptography challenges, including binary encoding, SHA-256 hashing, multi-layer Base64 encoding, and single-byte XOR encryption.

It also includes a Python-based XOR Decryption Tool developed to decrypt hexadecimal ciphertext using a user-provided key.

## Challenges and Recovered Flags

| Mission | Topic | Recovered Flag |
|---|---|---|
| 01 | Binary to ASCII | `astuEC{bits_make_bytes}` |
| 02 | SHA-256 Hashing | `astuEC{hello}` |
| 03 | Multi-Layer Encoding | `astuEC{decode_the_layers}` |
| 04 | Single-Byte XOR | `astuEC{xor_needs_a_key}` |

## Technologies Used

- Python 3
- Git and GitHub
- Binary-to-ASCII conversion
- SHA-256 hashing
- Base64 decoding
- XOR encryption and decryption

## XOR Decryption Tool

The Python program accepts an XOR key and hexadecimal ciphertext from the user, converts the ciphertext into bytes, and applies the XOR operation to recover the original plaintext.

### Features

- Accepts different XOR keys.
- Accepts hexadecimal ciphertext.
- Converts HEX into bytes.
- Performs single-byte XOR decryption.
- Displays the recovered plaintext.
- Includes input validation.

## Requirements

- Python 3 installed on your computer.
- A code editor or terminal.

## How to Run

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Open the project directory:

   ```bash
   cd ASTU-Cryptography-CTF
   ```

3. Run the Python program:

   ```bash
   python xor_decryptor.py
   ```

4. Enter the XOR key when requested.

5. Enter the ciphertext in hexadecimal format.

6. The program displays the decrypted message.

## Testing

The program was tested using two different examples:

**Test 1: ASTU CTF Challenge**

- Key: `42`
- Ciphertext: `4b595e5f6f695152455875444f4f4e59754b75414f5357`
- Expected plaintext: `astuEC{xor_needs_a_key}`

**Test 2: Custom Example**

- Key: `42`
- Ciphertext: `624f464645`
- Expected plaintext: `Hello`

Both examples demonstrate the functionality of the XOR decryption program.
## Learning Outcomes

Through this project, I practiced:

- Converting binary data into ASCII characters.
- Understanding cryptographic hashing and SHA-256.
- Identifying and reversing multiple Base64 encoding layers.
- Understanding the XOR operation and single-byte XOR decryption.
- Developing a reusable Python decryption tool.
- Using Git and GitHub for source-code management and project submission.
