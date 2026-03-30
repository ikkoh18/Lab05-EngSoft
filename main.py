from lista_livros import Livros


def filtrar_livros(livros, autor=None, ano_min=None, ano_max=None):
    resultado = livros

    if autor is not None:
        resultado = [l for l in resultado if l["Autor"] == autor]

    if ano_min is not None:
        resultado = [l for l in resultado if l["Ano"] >= ano_min]

    if ano_max is not None:
        resultado = [l for l in resultado if l["Ano"] <= ano_max]

    return resultado


if __name__ == "__main__":
    livros_recentes = filtrar_livros(Livros, ano_min=2000)
    print("Livros publicados a partir de 2000:")
    for livro in livros_recentes:
        print(f"  {livro['Titulo']} - {livro['Autor']} ({livro['Ano']})")
