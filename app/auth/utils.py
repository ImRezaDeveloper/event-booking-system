from pwdlib import PasswordHash


def hash_password(plain_password: str):
    password_hash = PasswordHash.recommended()
    if not password_hash:
        raise ValueError("this is not a normal password")
    return password_hash.hash(plain_password)
    # password_hash.verify(password, hash)


def verify_password(plain_password, hashed_password):
    password_hash = PasswordHash.recommended()

    return password_hash.verify(plain_password, hashed_password)
