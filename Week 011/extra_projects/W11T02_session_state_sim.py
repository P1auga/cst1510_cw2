state = {"logged_in": False, "username": None, "role": None}


def simulate_login(name, role):
    state["logged_in"] = True
    state["username"] = name
    state["role"] = role


def simulate_logout():
    state["logged_in"] = False
    state["username"] = None
    state["role"] = None


print("Before login:", state)
simulate_login("alice", "admin")
print("After login: ", state)
simulate_logout()
print("After logout:", state)
