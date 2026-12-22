"""Fictional people of the project. Passwords are never in the code, only their Argon2 hashes."""
from dataclasses import dataclass


@dataclass
class User:
    username: str
    role: str
    hashed_password: str
    disabled: bool = False


users = {
    "ana": User("ana", "manager",
                "$argon2id$v=19$m=65536,t=3,p=4$1gc54yRSmWW6fkQc5cY5IQ$lHrloqu71hODRNMXz3+jK5mHPR8BWjHO8m9H/0U9S3w"),
    "bruno": User("bruno", "viewer",
                  "$argon2id$v=19$m=65536,t=3,p=4$ZgLfyD2z8+Zb8ZxeWEaozg$an4+mZCl8UxU+I0WM8tNY4nCJADIVSkyBwiVvP5h8uo"),
}
