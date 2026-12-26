import hashlib


def hash_password(password):
    return hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()


def create_protected_message(message, password):

    password_hash = hash_password(password)

    return password_hash + "|" + message


def verify_password(protected_message, password):

    if "|" not in protected_message:
        return False, None

    stored_hash, message = protected_message.split("|", 1)

    entered_hash = hash_password(password)

    if entered_hash == stored_hash:
        return True, message

    return False, None