# Crypto & Secret Retrieval via Docker (WebGoat)
Educational local lab. Only use your own authorized environment and synthetic secrets.

## Setup
Install Docker with Compose and Python 3. Run `docker compose up -d` and open http://localhost:8080/WebGoat. Register a local training account. WebWolf is at http://localhost:9090/WebWolf. Complete the cryptography lessons available in your installed version. Record findings without real credentials. Stop with `docker compose down`.

## Companion demonstration
Run `python3 -m venv .venv`, `source .venv/bin/activate`, `pip install -r requirements.txt`, `python lab.py`, and `python -m pytest -q`. The Python program uses built-in dummy data, independently of WebGoat. It writes report.json. It does not extract WebGoat lesson secrets or connect to external targets. The Fernet key is ephemeral; the demonstration token is not intended for later decryption.

## Findings
Base64 is reversible encoding, not encryption. A small fixed candidate list demonstrates why fast unsalted hashes are unsuitable for passwords. Use Argon2id with unique salts. Fernet demonstrates authenticated encryption; production keys need secure storage and rotation.

The Compose configuration binds ports to loopback only. Do not expose WebGoat publicly. The image uses a floating latest tag; pin a verified digest for reproducibility.
