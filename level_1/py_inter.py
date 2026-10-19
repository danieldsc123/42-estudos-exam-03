def inter(s1: str, s2: str) -> str:
    resultado = ""

    for c in s1:
        if c in s2 and c not in resultado:
            resultado += c

    return resultado