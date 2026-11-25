import bcrypt


def is_valid_hash(psw, hash_str):
    return bcrypt.checkpw(psw.encode("utf-8"), hash_str.encode("utf-8"))


if __name__ == "__main__":
    from W09T01_generate_hash import generate_hash

    stored = generate_hash("Magic123")

    print("Correct password:", is_valid_hash("Magic123", stored))
    print("Wrong password:", is_valid_hash("Magic1234", stored))
