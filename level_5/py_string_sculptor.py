def string_sculptor(text: str) -> str:
    to_low: bool = True
    res: str = ""
    for i in range(len(text)):
        if text[i].isspace():
            to_low = True
        if text[i].isalpha():
            if to_low:
                res += text[i].lower()
                to_low = False
            else:
                res += text[i].upper()
                to_low = True
        else:
            res += text[i]
    return res
