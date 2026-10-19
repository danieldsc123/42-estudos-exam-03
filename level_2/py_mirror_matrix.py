def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    resultado = []

    for lista in matrix:
        resultado.append(lista[::-1])

    return resultado
