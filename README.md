# Cryptography Toolkit v1.0

A Python-based cryptography toolkit that provides file hashing, encryption/decryption, and password management capabilities.

## Features

- **File Hashing**: Generate SHA-256 hashes of files and verify file integrity
- **AES Encryption**: Symmetric encryption and decryption using AES-GCM
- **RSA Encryption**: Asymmetric encryption and decryption using RSA-2048
- **Password Manager**: Check password strength, hash passwords with bcrypt, and verify credentials

## Requirements

- Python 3.x
- cryptography
- bcrypt
- zxcvbn

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv myenv
   ```
3. Activate the virtual environment:
   - Windows: `myenv\Scripts\activate`
   - Linux/Mac: `source myenv/bin/activate`
4. Install dependencies:
   ```bash
   pip install cryptography bcrypt zxcvbn
   ```

## Usage

Run the main program:
```bash
python main.py
```

### Menu Options

1. **Hash File**: Generate SHA-256 hash of any file
2. **Check File Integrity**: Compare two files to detect modifications
3. **AES Encrypt/Decrypt**: Symmetric encryption with automatic key generation
4. **RSA Encrypt/Decrypt**: Asymmetric encryption with public/private key pairs
5. **Password Manager**: Assess password strength, hash, and verify passwords
0. **Exit**: Close the application

## Modules

### `modules/hash.py`
- `hash_file(file_path)`: Generate SHA-256 hash of a file
- `verify_integrity(file1, file2)`: Compare two files for integrity

### `modules/encryption.py`
- `aes_ed(message)`: AES-GCM encryption and decryption
- `rsa_ed(message)`: RSA encryption and decryption

### `modules/password.py`
- `check_strength(password)`: Evaluate password strength (0-4 score)
- `hash_pw(password)`: Hash password using bcrypt
- `verify_password(pw_attempt, hashed)`: Verify password against hash

## Security Notes

- AES uses 256-bit keys with GCM mode for authenticated encryption
- RSA uses 2048-bit keys with OAEP padding
- Passwords are hashed using bcrypt with automatic salt generation
- Password strength is evaluated using the zxcvbn algorithm

## License

This project is for educational purposes.