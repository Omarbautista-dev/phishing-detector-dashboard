#!/usr/bin/env python3
"""Seguridad en Redes — pruebas unitarias y de API."""
import sys
import unittest
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import backend.api as api  # noqa: E402
import backend.network_security as netsec  # noqa: E402

PORT = 8767
BASE = f"http://127.0.0.1:{PORT}"


class TestIndicadoresRed(unittest.TestCase):
    def test_https_limpio_bajo(self):
        r = netsec.evaluar_red("https://banco.com", wifi="wpa3")
        self.assertEqual(r["nivel"], "bajo")
        self.assertEqual(r["score"], 0)
        self.assertIn("HTTPS", r["aviso"])

    def test_http_plano(self):
        r = netsec.evaluar_red("http://banco.com/login")
        self.assertIn("http_plano", r["indicadores"])
        self.assertIn(r["nivel"], ("medio", "alto"))
        # HSTS solo aplica a HTTPS; en HTTP el riesgo ya lo cubre http_plano.
        self.assertNotIn("sin_hsts", r["indicadores"])

    def test_r1_http_puerto_no_estandar(self):
        r = netsec.evaluar_red("http://192.168.1.10:8080/login")
        self.assertIn("R1", " ".join(r["reglas"]))
        self.assertIn(r["nivel"], ("alto", "critico"))
        self.assertIn("puerto_no_estandar", r["indicadores"])

    def test_r2_wifi_insegura_http(self):
        r = netsec.evaluar_red("http://banco.com/login", wifi="abierta")
        self.assertEqual(r["nivel"], "critico")
        self.assertTrue(any("R2" in x for x in r["reglas"]))
        self.assertGreaterEqual(r["score"], 85)

    def test_r3_https_sin_hsts(self):
        r = netsec.evaluar_red("https://banco.com", hsts=False)
        self.assertIn("R3", " ".join(r["reglas"]))
        self.assertIn(r["nivel"], ("medio", "alto"))

    def test_r4_certificado_invalido(self):
        r = netsec.evaluar_red("https://banco.com", cert_valido=False)
        self.assertIn("certificado_invalido", r["indicadores"])
        self.assertTrue(any("R4" in x for x in r["reglas"]))
        self.assertIn(r["nivel"], ("alto", "critico"))

    def test_tls_obsoleto(self):
        r = netsec.evaluar_red("https://banco.com", tls="1.0")
        self.assertIn("tls_obsoleto", r["indicadores"])

    def test_wifi_wep(self):
        r = netsec.evaluar_red("https://banco.com", wifi="wep")
        self.assertIn("wifi_wep", r["indicadores"])
        self.assertTrue(r["recomendaciones"])

    def test_https_no_garantiza_legitimidad(self):
        # HTTPS válido = red limpia, aunque el dominio sea de phishing
        r = netsec.evaluar_red("https://banco-seguro-login.verify-account.com.mx/update")
        self.assertEqual(r["nivel"], "bajo")
        self.assertIn("NO garantiza", r["aviso"])

    def test_catalogo(self):
        c = netsec.catalogo()
        self.assertGreaterEqual(len(c["indicadores"]), 8)
        self.assertEqual(len(c["reglas"]), 4)


class TestAPIRed(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = api.main(PORT)

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def test_01_indicators(self):
        r = requests.get(f"{BASE}/api/network/indicators", timeout=5)
        self.assertEqual(r.status_code, 200)
        self.assertIn("http_plano", r.json()["indicadores"])

    def test_02_analyze(self):
        r = requests.post(f"{BASE}/api/network/analyze",
                          json={"url": "http://10.0.0.5:8080/sat/login", "wifi": "abierta"},
                          timeout=5)
        self.assertEqual(r.status_code, 200)
        d = r.json()
        self.assertEqual(d["nivel"], "critico")
        self.assertIn("R2", " ".join(d["reglas"]))

    def test_03_analyze_https(self):
        r = requests.post(f"{BASE}/api/network/analyze",
                          json={"url": "https://banco.com", "wifi": "wpa3", "tls": "1.3"},
                          timeout=5)
        self.assertEqual(r.json()["nivel"], "bajo")

    def test_04_requiere_url(self):
        r = requests.post(f"{BASE}/api/network/analyze", json={}, timeout=5)
        self.assertEqual(r.status_code, 400)


if __name__ == "__main__":
    unittest.main(verbosity=2)
