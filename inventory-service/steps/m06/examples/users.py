from dataclasses import dataclass

from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("nobody has this password")


@dataclass
class User:
    username: str
    role: str
    hashed_password: str
    disabled: bool = False


# Fictional people. Their passwords are in the requests folder, only for this practice.
users = {
    "ana": User("ana", "manager",
                "$argon2id$v=19$m=65536,t=3,p=4$1gc54yRSmWW6fkQc5cY5IQ$lHrloqu71hODRNMXz3+jK5mHPR8BWjHO8m9H/0U9S3w"),
    "bruno": User("bruno", "viewer",
                  "$argon2id$v=19$m=65536,t=3,p=4$ZgLfyD2z8+Zb8ZxeWEaozg$an4+mZCl8UxU+I0WM8tNY4nCJADIVSkyBwiVvP5h8uo"),
}


def authenticate(username: str, password: str) -> User | None:
    user = users.get(username)
    valid = password_hash.verify(password, user.hashed_password if user else DUMMY_HASH)
    return user if user and valid and not user.disabled else None
