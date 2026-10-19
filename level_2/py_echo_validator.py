def echo_validator(text: str) -> bool:
    text = text.lower().replace(" ", "")

    if text == "":
        return False

    return text == text[::-1]
