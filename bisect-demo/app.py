def login(username, password):
    if username == "admin":
        return True
    return False


def logout():
    return "User logged out"


print(login("admin", "1234"))





