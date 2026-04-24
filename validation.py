from re import search

def validate_username(username):
    if len(username) < 5:
        return False
    return True



def validate_password(password):
    if len(password) < 8:
        return False

    if not search(r"[A-Z]", password):
        return False

    if not search(r"[a-z]", password):
        return False

    if not search(r"[0-9]", password):
        return False

    if not search(r"[!@#$%^&*(),.?:]", password):
        return False

    return True
      