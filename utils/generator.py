import uuid


def unique_email(domain: str = "mail.ru", prefix: str = "qa") -> str:
    return f"{prefix}_{uuid.uuid4().hex[:8]}@{domain}"
