from passlib.context import CryptContext  # type: ignore[import-not-found]

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")


def hash_password(password: str) -> str:
    # """
    # Hashes the provided password using Argon2 algorithm.

    # Args:
    #     password (str): The plain text password to be hashed.

    # Returns:
    #     str: The hashed password.
    # """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    # """
    # Verifies if the provided plain password matches the hashed password.

    # Args:
    #     plain_password (str): The plain text password to verify.
    #     hashed_password (str): The hashed password to compare against.

    # Returns:
    #     bool: True if the passwords match, False otherwise.
    # """
    return pwd_context.verify(plain_password, hashed_password)
