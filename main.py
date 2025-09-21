import os
import argparse
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

random_key = os.urandom(16)

parser = argparse.ArgumentParser(description="Encrypt a file and save to new location.")

parser.add_argument("--filepath", type=str, help="Path to the file to encrypt")
parser.add_argument("--key", type=str, help="Encryption key")
parser.add_argument("--out",  type=str,
                        help="If set, moves the file instead of copying")
args = parser.parse_args()

if not os.path.isfile(args.filepath):
	print("Specified path must be a file")
	quit(-1)

# C:\Users\User\Desktop\Coding\Atlantis\.venv\Scripts\python.exe C:\Users\User\Desktop\Coding\Atlantis\main.py --filepath "C:\Users\User\Desktop\Coding\Atlantis\TestData\1.txt" --key "x" --out "C:\Users\User\Desktop\Coding\Atlantis\EncryptedTestData\1.enc"

print(args.filepath)
print(args.key)
print(args.out)

InitilaisationVector = os.urandom(16)
key = os.urandom(32)

cipher = Cipher(algorithms.AES(key), modes.CBC(InitilaisationVector), backend=default_backend())
encryptor = cipher.encryptor()

with open(args.filepath, "rb") as f:
	data = f.read()

padder = padding.PKCS7(128).padder()
padded_data = padder.update(data) + padder.finalize()
encrypted_data = encryptor.update(padded_data) + encryptor.finalize()

with open(args.out, "wb") as f:
	f.write(InitilaisationVector + encrypted_data)
print(f"File encrypted successfully: {args.out}")
