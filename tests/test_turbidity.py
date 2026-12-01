import os
import sys
import unittest

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "firmware")
)

import config
import turbidity


class ConfigTests(unittest.TestCase):
    def test_resistencias_propuesta(self):
        self.assertEqual(config.R1, 10000)
        self.assertEqual(config.R2, 20000)


class DivisorTests(unittest.TestCase):
    def test_divisor_r1_10000_r2_20000(self):
        self.assertEqual(turbidity.divisor(2.0, config.R1, config.R2), 3.0)

    def test_divisor_cero(self):
        self.assertEqual(turbidity.divisor(0.0, config.R1, config.R2), 0.0)


class MedianaTests(unittest.TestCase):
    def test_mediana_impar(self):
        self.assertEqual(turbidity.mediana([3.0, 1.0, 2.0]), 2.0)

    def test_mediana_par(self):
        self.assertEqual(turbidity.mediana([1.0, 2.0, 3.0, 4.0]), 2.5)

    def test_mediana_lista_vacia(self):
        self.assertRaises(ValueError, turbidity.mediana, [])


class DispersionTests(unittest.TestCase):
    def test_dispersion(self):
        self.assertEqual(turbidity.dispersion([5.0, 7.0, 6.0, 7.0]), 2.0)

    def test_dispersion_cero(self):
        self.assertEqual(turbidity.dispersion([3.0, 3.0, 3.0]), 0.0)


class IndexTests(unittest.TestCase):
    def test_index_mitad(self):
        self.assertAlmostEqual(turbidity.index(4.0, 2.0), 50.0)

    def test_index_iguales(self):
        self.assertAlmostEqual(turbidity.index(10.0, 10.0), 0.0)

    def test_index_cero_muestra(self):
        self.assertAlmostEqual(turbidity.index(10.0, 0.0), 100.0)

    def test_index_muestra_sobre_referencia(self):
        self.assertEqual(turbidity.index(4.0, 5.0), 0.0)

    def test_index_sin_referencia(self):
        self.assertIsNone(turbidity.index(None, 2.0))

    def test_index_referencia_cero(self):
        self.assertIsNone(turbidity.index(0.0, 2.0))


class CategorizeTests(unittest.TestCase):
    def test_limite_5(self):
        self.assertEqual(turbidity.categorize(4.9), "SIMILAR A REF")
        self.assertEqual(turbidity.categorize(5.0), "BAJA")

    def test_limite_20(self):
        self.assertEqual(turbidity.categorize(19.9), "BAJA")
        self.assertEqual(turbidity.categorize(20.0), "MEDIA")

    def test_limite_50(self):
        self.assertEqual(turbidity.categorize(49.9), "MEDIA")
        self.assertEqual(turbidity.categorize(50.0), "ALTA")

    def test_sin_referencia(self):
        self.assertEqual(turbidity.categorize(None), "CALIBRAR")


class StatusRangoTests(unittest.TestCase):
    def test_fuera_de_rango(self):
        self.assertEqual(turbidity.status_rango(2.46), "FUERA DE RANGO")

    def test_limite_maximo_inclusive(self):
        self.assertIsNone(turbidity.status_rango(2.45))

    def test_revisar_sensor(self):
        self.assertEqual(turbidity.status_rango(0.149), "REVISAR SENSOR")

    def test_limite_minimo_inclusive(self):
        self.assertIsNone(turbidity.status_rango(0.15))

    def test_dentro_del_rango(self):
        self.assertIsNone(turbidity.status_rango(1.0))


class ExcedeReferenciaTests(unittest.TestCase):
    def test_excede_mas_de_5_porciento(self):
        self.assertTrue(turbidity.excede_referencia(4.0, 4.21))

    def test_limite_exacto_sin_exceso(self):
        self.assertFalse(turbidity.excede_referencia(4.0, 4.19))

    def test_no_excede(self):
        self.assertFalse(turbidity.excede_referencia(4.0, 3.0))

    def test_sin_referencia(self):
        self.assertFalse(turbidity.excede_referencia(None, 1.0))


class EvaluarTests(unittest.TestCase):
    def test_rango_alto_antes_que_cualquier_clasificacion(self):
        self.assertEqual(turbidity.evaluar(2.46, 2.0), (None, "FUERA DE RANGO"))

    def test_rango_bajo_antes_que_calibrar(self):
        self.assertEqual(turbidity.evaluar(0.10, None), (None, "REVISAR SENSOR"))

    def test_sin_referencia(self):
        self.assertEqual(turbidity.evaluar(1.0, None), (None, "CALIBRAR"))

    def test_referencia_cero(self):
        self.assertEqual(turbidity.evaluar(1.0, 0.0), (None, "CALIBRAR"))

    def test_excede_referencia_antes_que_el_indice(self):
        self.assertEqual(turbidity.evaluar(1.06, 1.0), (None, "REPETIR REFERENCIA"))

    def test_indice_y_categoria(self):
        idx, categoria = turbidity.evaluar(1.0, 2.0)
        self.assertAlmostEqual(idx, 50.0)
        self.assertEqual(categoria, "ALTA")

    def test_similar_a_referencia(self):
        idx, categoria = turbidity.evaluar(1.98, 2.0)
        self.assertAlmostEqual(idx, 1.0)
        self.assertEqual(categoria, "SIMILAR A REF")

    def test_limite_superior_valido(self):
        idx, categoria = turbidity.evaluar(2.45, 2.5)
        self.assertAlmostEqual(idx, 2.0)
        self.assertEqual(categoria, "SIMILAR A REF")
