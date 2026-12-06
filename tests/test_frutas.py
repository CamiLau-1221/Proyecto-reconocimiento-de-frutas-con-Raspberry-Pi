"""Pruebas rápidas de lógica, sin necesitar una cámara o un modelo."""
import unittest
from src.frutas import traducir, es_fruta, resumen

class TestFrutas(unittest.TestCase):
    def test_traduccion(self):
        self.assertEqual(traducir("apple"), "Manzana")
        self.assertEqual(traducir("lemon"), "Limón")
    def test_filtrado(self):
        self.assertTrue(es_fruta("banana"))
        self.assertFalse(es_fruta("person"))
    def test_conteo(self):
        detecciones = [{"nombre": "Manzana"}, {"nombre": "Manzana"},
                       {"nombre": "Naranja"}]
        self.assertEqual(resumen(detecciones), {"Manzana": 2, "Naranja": 1})

if __name__ == "__main__":
    unittest.main()
