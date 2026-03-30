import unittest
from main import filtrar_livros
from lista_livros import Livros


class TestFiltrarLivros(unittest.TestCase):

    def test_filtrar_por_ano_minimo(self):
        resultado = filtrar_livros(Livros, ano_min=2000)
        self.assertTrue(all(l["Ano"] >= 2000 for l in resultado))

    def test_autor_inexistente_retorna_lista_vazia(self):
        resultado = filtrar_livros(Livros, autor="J.K. Rowling")
        self.assertEqual(resultado, [])

    def test_sem_criterios_retorna_todos(self):
        resultado = filtrar_livros(Livros)
        self.assertEqual(len(resultado), len(Livros))


if __name__ == "__main__":
    unittest.main(verbosity=2)
