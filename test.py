import subprocess
import sys
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend
from base64 import urlsafe_b64encode, urlsafe_b64decode
import os
from sqlalchemy import create_engine, Column, String, inspect
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

salt = b"Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."

Base = declarative_base()


class FileName(Base):
    __tablename__ = "file_names"
    name = Column(String, primary_key=True)


class FileNameDatabase:
    def __init__(self, db_url="sqlite:///toc.db"):
        self.engine = create_engine(db_url)
        self.Session = sessionmaker(bind=self.engine)
        self.session = self.Session()
        self.check_and_create_table(FileName.__tablename__)

    def check_and_create_table(self, table_name):
        inspector = inspect(self.engine)
        if not inspector.has_table(table_name):
            Base.metadata.create_all(self.engine)
            print(f"Table '{table_name}' created.")
        else:
            print(f"Table '{table_name}' already exists.")

    def add_file(self, name):
        new_file = FileName(name=name)
        self.session.add(new_file)
        self.session.commit()

    def delete_file(self, name):
        file_to_delete = (
            self.session.query(FileName).filter(FileName.name == name).first()
        )
        if file_to_delete:
            self.session.delete(file_to_delete)
            self.session.commit()

    def list_files(self):
        files = self.session.query(FileName).all()
        return [file.name for file in files]


def encrypt_file(file_path: str, key: bytes, output_path: str):
    iv = os.urandom(16)
    with open(file_path, "rb") as file:
        data = file.read()
    padder = padding.PKCS7(algorithms.AES.block_size).padder()
    padded_data = padder.update(data) + padder.finalize()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    encrypted_data = encryptor.update(padded_data) + encryptor.finalize()
    with open(output_path, "wb") as file:
        file.write(iv + encrypted_data)


def decrypt_file(encrypted_file_path: str, key: bytes, output_path: str):
    with open(encrypted_file_path, "rb") as file:
        iv = file.read(16)
        encrypted_data = file.read()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_data = decryptor.update(encrypted_data) + decryptor.finalize()
    unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
    data = unpadder.update(padded_data) + unpadder.finalize()
    with open(output_path, "wb") as file:
        file.write(data)


def run(cmd):
    try:
        return subprocess.run(
            cmd, shell=True, capture_output=True, check=True, encoding="utf-8"
        ).stdout.strip()
    except subprocess.CalledProcessError as e:
        raise Exception(f"Command '{cmd}' failed with error: {e}")


def guid():
    if sys.platform == "darwin":
        return run(
            "ioreg -d2 -c IOPlatformExpertDevice | awk -F\\\" '/IOPlatformUUID/{print $(NF-1)}'"
        )
    elif sys.platform == "win32" or sys.platform in ("cygwin", "msys"):
        return run("wmic csproduct get uuid").split("\n")[2].strip()
    else:
        raise OSError("Unsupported operating system")


def generate_aes_key(uuid: str, password: str, salt: bytes) -> bytes:
    combined = uuid + password
    hash_func = hashlib.sha256()
    hash_func.update(combined.encode("utf-8"))
    hashed_combined = hash_func.digest()
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend(),
    )
    return kdf.derive(hashed_combined)


def encrypt(file_path: str, password: str):
    uuid = guid()
    print("uuid", uuid)

    if not uuid:
        raise Exception("Failed to retrieve UUID.")

    db = FileNameDatabase()
    db.add_file(os.path.basename(file_path))

    encrypt_file(
        file_path,
        generate_aes_key(uuid, password, salt),
        "encrypted_files/" + os.path.basename(file_path).split(".")[0] + ".bin",
    )


def decrypt(file_path: str, password: str):
    uuid = guid()
    print("uuid", uuid)

    if not uuid:
        raise Exception("Failed to retrieve UUID.")

    decrypt_file(
        "encrypted_files/" + os.path.splitext(file_path)[0] + ".bin",
        generate_aes_key(uuid, password, salt),
        "decrypted_files/" + file_path,
    )

    if os.path.exists("encrypted_files/" + os.path.splitext(file_path)[0] + ".bin"):
        os.remove("encrypted_files/" + os.path.splitext(file_path)[0] + ".bin")
    else:
        raise Exception("The file does not exist")

    db = FileNameDatabase()
    db.delete_file(file_path)


# if __name__ == "__main__":
#     encrypt("test.txt", "sha")
#     decrypt("test.txt", "sha")
