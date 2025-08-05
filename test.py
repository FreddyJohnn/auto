import unittest
import script as ndm  # Asegúrate de que script.py esté en el mismo directorio
import sys

class TestDispositivosRed(unittest.TestCase):

    def test_post(self):
        res = ndm.agregar_dispositivo("Router01", "Core Switch")
        self.assertIn("id", res)

    def test_get(self):
        dispositivos = ndm.listar_dispositivos()
        self.assertIsInstance(dispositivos, list)

    def test_put(self):
        nuevo = ndm.agregar_dispositivo("OldDevice", "Router")
        device_id = nuevo.get("id")
        res = ndm.actualizar_dispositivo(device_id, "Firewall01", "Security")
        self.assertEqual(res.get("name"), "Firewall01")

    def test_delete(self):
        nuevo = ndm.agregar_dispositivo("TempDevice", "Access Point")
        device_id = nuevo.get("id")
        res = ndm.eliminar_dispositivo(device_id)
        self.assertEqual(res.get("status"), "Eliminado correctamente")


if __name__ == "__main__":
    # Abrimos el archivo de salida
    with open("resultados_tests.txt", "a") as f:
        # Creamos un runner que escribe tanto en consola como en archivo
        class DualWriter:
            def __init__(self, *writers):
                self.writers = writers

            def write(self, message):
                for w in self.writers:
                    w.write(message)

            def flush(self):
                for w in self.writers:
                    w.flush()

        dual_output = DualWriter(sys.stdout, f)

        # Ejecutamos los tests con salida detallada
        runner = unittest.TextTestRunner(stream=dual_output, verbosity=2)
        unittest.main(testRunner=runner, exit=False)
