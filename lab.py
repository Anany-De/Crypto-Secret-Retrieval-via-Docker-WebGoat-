import base64
import hashlib
import json
from pathlib import Path
from cryptography.fernet import Fernet

DUMMY = 'DEMO_SECRET_2026'

def decode_demo():
    encoded = base64.b64encode(DUMMY.encode()).decode()
    return encoded, base64.b64decode(encoded).decode()

def weak_hash_demo():
    target = hashlib.sha256(b'lab123').hexdigest()
    return next((word for word in ['demo', 'lab123', 'example'] if hashlib.sha256(word.encode()).hexdigest() == target), None)

def encryption_demo():
    cipher = Fernet(Fernet.generate_key())
    token = cipher.encrypt(DUMMY.encode())
    return token.decode(), cipher.decrypt(token).decode()

def run():
    encoded, decoded = decode_demo()
    token, restored = encryption_demo()
    report = {'base64': encoded, 'retrieved_dummy_secret': decoded, 'weak_password_demo': weak_hash_demo(), 'encrypted_token': token, 'round_trip_ok': restored == DUMMY, 'recommendations': ['Do not use Base64 as encryption', 'Use salted Argon2id for passwords', 'Keep encryption keys separate from ciphertext']}
    Path('report.json').write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    run()
