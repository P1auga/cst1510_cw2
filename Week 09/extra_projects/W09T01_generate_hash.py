import bcrypt


def generate_hash(psw):
    psw_bytes = psw.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(psw_bytes, salt)
    return hashed.decode("utf-8")


if __name__ == "__main__":
    hash1 = generate_hash("Magic123")
    hash2 = generate_hash("Magic123")

    print("Hash 1:", hash1)
    print("Hash 2:", hash2)
    print("Hashes differ:", hash1 != hash2)
