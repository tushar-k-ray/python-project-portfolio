def parse_email(email: str) -> tuple[str, str] | None:
    """Split a valid email address into (username, domain), or return None."""
    email = email.strip()
    if email.count("@") != 1:
        return None
    username, domain = email.split("@", 1)
    if not username or not domain or "." not in domain or domain.startswith(".") or domain.endswith("."):
        return None
    return username, domain


def main() -> None:
    email = input("Enter your email: ")
    parsed = parse_email(email)
    if parsed is not None:
        username, domain = parsed
        print(f"Your username is {username} and domain name is {domain}")
    else:
        print("Enter valid email!")


if __name__ == "__main__":
    main()
