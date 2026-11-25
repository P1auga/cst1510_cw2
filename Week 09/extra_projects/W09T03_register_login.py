import os

import bcrypt


def register_user(name, password, filepath="lab_users.txt"):
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    with open(filepath, "a") as f:
        f.write("{},{}\n".format(name, hashed))


def login_user(name, password, filepath="lab_users.txt"):
    if not os.path.exists(filepath):
        return False

    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            stored_name, stored_hash = line.split(",", 1)
            if stored_name == name and bcrypt.checkpw(
                password.encode("utf-8"), stored_hash.encode("utf-8")
            ):
                return True
    return False


if __name__ == "__main__":
    # run from the workspace root so lab_users.txt lands there
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(root)

    # start clean so the tests are repeatable
    if os.path.exists("lab_users.txt"):
        os.remove("lab_users.txt")

    register_user("alice", "alicepass")
    register_user("bob", "bobpass")

    print("alice correct pw :", login_user("alice", "alicepass"))
    print("alice wrong pw   :", login_user("alice", "wrongpass"))
    print("unknown user     :", login_user("carol", "alicepass"))
    print("missing file     :", login_user("alice", "alicepass", "nope.txt"))
