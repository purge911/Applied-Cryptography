Applied Cryptography

A collection of Python projects developed as part of my Cryptography coursework at the University of Arkansas. These projects explore classical and modern cryptographic techniques through practical implementations of encryption, authentication, digital signatures, hashing, password security, and basic cryptanalysis.

Projects

HW1 — Enhanced Caesar Cipher

Implements an enhanced Caesar cipher and demonstrates both encryption and cryptanalysis.

Features:

Encrypts plaintext using a user-provided Caesar cipher key

Decrypts ciphertext using the corresponding key

Preserves spaces between words

Performs a brute-force attack against ciphertext

Uses a vocabulary file to identify the correct key and recover the plaintext

Concepts: Classical cryptography, brute-force attacks, cryptanalysis

HW2 — AES & RSA Encryption

Implements encrypted communication between two parties using symmetric and asymmetric cryptography.

Features:

AES encryption and decryption using CBC mode

RSA encryption and decryption using public/private key pairs

Simulated encrypted communication between Alice and Bob

Performance testing across multiple cryptographic key sizes

Comparison of AES and RSA encryption/decryption performance

Algorithms: AES, RSA

HW3 — Authentication & Digital Signatures

Explores message authentication, integrity protection, digital signatures, and hash collisions.

Features:

HMAC generation and verification using SHA-256

RSA digital signature generation and verification

Detection of modified messages and authentication data

Performance comparison between HMAC and RSA digital signatures

Birthday paradox experiment using truncated SHA-256 hashes

Automated search for hash collisions

Algorithms & Concepts: HMAC-SHA256, RSA digital signatures, SHA-256, hash collisions, birthday paradox

HW4 — Secure Communication & Password Security

Combines encryption and authentication techniques while exploring password storage and dictionary attacks.

Features:

Authenticated communication using AES encryption and HMAC-SHA256

Separate encryption and integrity keys

AES encryption combined with RSA digital signatures

RSA public/private key generation

Dictionary attacks against SHA-256 password hashes

Comparison of salted and unsalted password storage

Synthetic password datasets for testing password-cracking implementations

Algorithms & Concepts: AES, RSA, SHA-256, HMAC, digital signatures, password hashing, salts, dictionary attacks

Technologies

Python

PyCryptodome

AES

RSA

SHA-256

HMAC

Security Practices

Cryptographic keys and runtime-generated communication files are intentionally excluded from version control. Key material used by the projects is generated or provided locally when running the programs.

The password datasets included in HW4 contain synthetic credentials created solely for demonstrating password attacks and are not real user credentials.

Repository Structure

Applied-Cryptography/
├── HW1-Enhanced-Caesar-Cipher/
├── HW2-AES-RSA-Encryption/
├── HW3-Authentication-Digital-Signatures/
├── HW4-Secure-Communication-Password-Security/
├── .gitignore
└── README.md

Purpose

The purpose of this repository is to demonstrate practical experience with cryptographic concepts and their implementation in software. The assignments progress from classical encryption and brute-force cryptanalysis to modern encryption, authentication, digital signatures, hash security, and password protection.
