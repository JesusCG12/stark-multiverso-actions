import unittest
from multiverso import (
    obtener_heroes,
    contar_heroes,
    agregar_heroe,
    existe_heroe,
    transferir_heroe,
    universos
)


class TestMultiverso(unittest.TestCase):

    def setUp(self):
        """Restaurar los datos antes de cada prueba."""
        universos.clear()
        universos.update({
            "Tierra-616": ["Iron Man", "Thor", "Hulk"],
            "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
            "Tierra-199999": ["Spider-Man", "Ant-Man"],
            "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
            "Tierra-Asgard": ["Thor", "Loki", "Valkyrie"],
            "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
            "Tierra-Mística": ["Doctor Strange", "Wong", "Clea"]
        })

    def test_contar_heroes(self):
        self.assertEqual(
            contar_heroes("Tierra-616"), 3
        )

    def test_obtener_heroes(self):
        self.assertIn(
            "Thor",
            obtener_heroes("Tierra-616")
        )

    def test_agregar_heroe(self):
        agregar_heroe("Tierra-616", "Hawkeye")

        self.assertTrue(
            existe_heroe("Tierra-616", "Hawkeye")
        )

    def test_evitar_duplicados(self):
        agregar_heroe("Tierra-616", "Thor")

        self.assertEqual(
            contar_heroes("Tierra-616"), 3
        )

    def test_universo_inexistente(self):
        self.assertEqual(
            obtener_heroes("Tierra-999"), []
        )

    def test_universo_spiderman(self):
        self.assertEqual(
            contar_heroes("Tierra-120703"), 2
        )

    def test_universo_asgard(self):
        self.assertEqual(
            contar_heroes("Tierra-Asgard"), 3
        )
        self.assertTrue(
            existe_heroe("Tierra-Asgard", "Thor")
        )

    def test_universo_aracnida(self):
        self.assertEqual(
            contar_heroes("Tierra-Arácnida"), 2
        )
        self.assertTrue(
            existe_heroe("Tierra-Arácnida", "Miles Morales")
        )

    def test_universo_mistica(self):
        self.assertEqual(
            contar_heroes("Tierra-Mística"), 3
        )
        self.assertTrue(
            existe_heroe("Tierra-Mística", "Doctor Strange")
        )

    def test_transferir_heroe(self):
        """Caso normal: Hulk pasa de Tierra-616 a Tierra-838."""
        resultado = transferir_heroe("Tierra-616", "Tierra-838", "Hulk")

        self.assertTrue(resultado)
        self.assertFalse(existe_heroe("Tierra-616", "Hulk"))
        self.assertTrue(existe_heroe("Tierra-838", "Hulk"))
        self.assertEqual(contar_heroes("Tierra-616"), 2)
        self.assertEqual(contar_heroes("Tierra-838"), 3)

    def test_transferir_heroe_ya_presente(self):
        """Caso límite: Thor ya está en Tierra-Asgard y no debe duplicarse."""
        resultado = transferir_heroe("Tierra-616", "Tierra-Asgard", "Thor")

        self.assertTrue(resultado)
        self.assertFalse(existe_heroe("Tierra-616", "Thor"))
        self.assertEqual(
            obtener_heroes("Tierra-Asgard").count("Thor"), 1
        )
        self.assertEqual(contar_heroes("Tierra-Asgard"), 3)

    def test_transferir_heroe_inexistente(self):
        """Situación incorrecta: el héroe no está en el origen o el universo no existe."""
        self.assertFalse(
            transferir_heroe("Tierra-616", "Tierra-838", "Thanos")
        )
        self.assertFalse(
            transferir_heroe("Tierra-616", "Tierra-9999", "Hulk")
        )
        self.assertEqual(contar_heroes("Tierra-616"), 3)
        self.assertEqual(contar_heroes("Tierra-838"), 2)
        self.assertNotIn("Tierra-9999", universos)


if __name__ == "__main__":
    unittest.main()
