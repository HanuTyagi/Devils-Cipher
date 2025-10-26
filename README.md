# Devils-Cipher

**A simple, offline command-line tool to encode and decode text using a multi-pass obfuscation algorithm.**

---

## Description

**Devils-Cipher** is a lightweight CLI utility that transforms plain text into an obfuscated cipher text and back again using a multi-pass algorithm. The tool is intentionally self-contained (no external key files or dependencies) and runs entirely offline. It is designed for ease of use and basic obfuscation rather than for high-security, standards-compliant encryption.

**Important:** This project is *not* a replacement for standard cryptographic libraries. Do **not** use it for protecting sensitive production data, secrets, or anything that requires cryptographic assurance.

---

## Features

- **Strong Obfuscation:** Applies multiple transformation passes to make the output unreadable at a glance.
- **Encode / Decode:** Simple interactive menu to switch between encoding and decoding operations.
- **Robust Handling:** Properly processes spaces and all standard printable ASCII characters.
- **Offline:** No network calls or external dependencies required.

---

## Requirements

- Python 3.7+ (the script is pure-Python and does not require third-party packages)

---

## Usage

Run the script from your terminal:

```bash
python cipher.py
```

You will see an interactive menu:

```
--- Text Encoder/Decoder ---

What would you like to do?
1: Encode
2: Decode
3: Exit
Enter choice (1, 2, or 3):
```

### 1 — Encode
- Choose `1` to encode.
- Enter the plain text when prompted.
- The tool prints the encoded cipher text.

Example interaction:

```
Enter choice (1, 2, or 3): 1
Enter text to encode: Hello World
Encoded text: g9X$... (encoded text)
```

### 2 — Decode
- Choose `2` to decode.
- Paste the cipher text when prompted.
- The tool prints the decoded plain text.

Example interaction:

```
Enter choice (1, 2, or 3): 2
Enter text to decode: g9X$... (encoded text)
Decoded text: Hello World
```

### 3 — Exit
- Choose `3` to quit the program.

---

## Security Notice

- This tool provides **obfuscation**, not cryptographic confidentiality or integrity.
- Anyone with access to the script can reverse the transformations.
- **Do not** use this tool for passwords, private keys, financial information, medical records, personal identity data, or any sensitive information.
- For real encryption needs, use well-reviewed libraries such as `cryptography` (Python) or platform-native cryptographic APIs that implement AES, RSA, or established protocols.

---

## Acknowledgements

This is a personal obfuscation tool meant for learning, experimentation, and light privacy tasks. If you intend to achieve real security, please consult cryptography references and use established, audited libraries.
