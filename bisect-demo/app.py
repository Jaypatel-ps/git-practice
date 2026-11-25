def login(username, password):
    if username == "admin":
        return True
    return False


print(login("admin", "1234"))
