from getpass import getpass
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

def generate_keys():
    password = getpass("Create password for your private key :")
    if not password:
        raise SystemExit("Please enter a password to protect your private key.")

    # create private & public key
    private_key = Ed25519PrivateKey.generate()
    public_key = private_key.public_key()

    # format to store and load key to use for later
    private_key_data = private_key.private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.PKCS8, encryption_algorithm=serialization.BestAvailableEncryption(password.encode("utf-8")))
    public_key_data = public_key.public_bytes(encoding=serialization.Encoding.PEM, format=serialization.PublicFormat.SubjectPublicKeyInfo)

    key_folder = Path("keys")/"collector"
    key_folder.mkdir(parents=True, exist_ok=False)

    (key_folder/"private_key.pem").write_bytes(private_key_data)
    (key_folder/"public_key.pem").write_bytes(public_key_data)

    print("Keys pair generated successfully")

def initialize_keys():
    key_folder = Path("keys") / "collector"

    private_key_path = key_folder / "private_key.pem"
    public_key_path = key_folder / "public_key.pem"

    if private_key_path.exists() and public_key_path.exists():
        print("Existing key pair found.")
        return

    if not private_key_path.exists() and not public_key_path.exists():
        generate_keys()
        return

    raise SystemExit("Incomplete key pair. Please check your key files.")

def load_private_key():
    password = getpass("Enter your private key password: ")

    if not password:
        raise SystemExit("Password is required.")

    key_path = Path("keys") / "collector" / "private_key.pem"

    private_key_data = key_path.read_bytes()

    private_key = serialization.load_pem_private_key(
        private_key_data,
        password=password.encode("utf-8")
    )

    return private_key

def load_public_key():
    key_path = Path("keys") / "collector" / "public_key.pem"

    public_key_data = key_path.read_bytes()

    public_key = serialization.load_pem_public_key(
        public_key_data
    )

    return public_key
