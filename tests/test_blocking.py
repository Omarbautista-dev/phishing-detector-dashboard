#!/usr/bin/env python3
"""S10 — Pruebas del módulo de bloqueo/redes y sus endpoints.
Ejecutar: python3 -m unittest discover -s tests -v
"""
import sys
import unittest
import uuid
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import backend.api as api  # noqa: E402
import backend.blocking as blocking  # noqa: E402

PORT = 8766
BASE = f"http://127.0.0.1:{PORT}"


def dom() -> str:
    return f"s10-{uuid.uuid4().hex[:8]}.example"


class TestReglasBloqueo(unittest.TestCase):
    def test_debe_bloquear(self):
        self.assertTrue(blocking.debe_bloquear("critica", 70, "malicioso"))
        self.assertTrue(blocking.debe_bloquear("critica", 95))
        self.assertFalse(blocking.debe_bloquear("critica", 70))
        self.assertFalse(blocking.debe_bloquear("sospechosa", 40))

    def test_crud_blocklist(self):
        d = dom()
        blocking.agregar(d, "prueba")
        self.assertIn(d, [r["dominio"] for r in blocking.listar()])
        self.assertTrue(blocking.quitar(d))
        self.assertNotIn(d, [r["dominio"] for r in blocking.listar()])

    def test_procesar_alerta_y_bloqueo(self):
        d = dom()
        r = {"nivel": "critica", "score": 95}
        out = blocking.procesar(f"http://{d}/login", r, "malicioso")
        self.assertTrue(out["bloqueado"])
        self.assertTrue(out["en_lista"])
        self.assertIsNotNone(out["alerta_id"])
        self.assertIn(d, [a["dominio"] for a in blocking.alertas()])
        blocking.quitar(d)

    def test_export_formatos(self):
        d = dom()
        blocking.agregar(d, "panel")
        for fmt in ("nft", "iptables", "hosts", "pfsense"):
            self.assertIn(d, blocking.exportar(fmt))
        with self.assertRaises(ValueError):
            blocking.exportar("desconocido")
        blocking.quitar(d)

    def test_simular(self):
        d = dom()
        self.assertEqual(blocking.simular(f"http://{d}/x")["accion"], "PERMITIR")
        blocking.agregar(d, "simulación")
        r = blocking.simular(f"https://{d}/login")
        self.assertEqual(r["accion"], "BLOQUEAR")
        self.assertIn("drop", r["regla"])
        blocking.quitar(d)


class TestAPIBloqueo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = api.main(PORT)

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def test_01_analyze_genera_alerta(self):
        d = dom()
        r = requests.post(f"{BASE}/api/analyze",
                          json={"url": f"http://{d}/login@evil", "reputation": "malicioso"},
                          timeout=5)
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertEqual(data["nivel"], "critica")
        self.assertTrue(data["bloqueo"]["bloqueado"])
        self.assertTrue(data["bloqueo"]["en_lista"])
        # limpieza
        requests.delete(f"{BASE}/api/blocklist?dominio={d}", timeout=5)

    def test_02_alerts_y_ack(self):
        r = requests.get(f"{BASE}/api/alerts", timeout=5)
        self.assertEqual(r.status_code, 200)
        lista = r.json()["alerts"]
        self.assertTrue(lista)
        pendiente = next((a for a in lista if not a["atendida"]), lista[0])
        ack = requests.post(f"{BASE}/api/alerts/{pendiente['id']}/ack", timeout=5)
        self.assertEqual(ack.status_code, 200)
        self.assertTrue(ack.json()["atendida"])

    def test_03_blocklist_crud(self):
        d = dom()
        add = requests.post(f"{BASE}/api/blocklist",
                            json={"dominio": d, "motivo": "test api"}, timeout=5)
        self.assertEqual(add.status_code, 200)
        lst = requests.get(f"{BASE}/api/blocklist", timeout=5).json()["blocklist"]
        self.assertIn(d, [x["dominio"] for x in lst])
        sim = requests.get(f"{BASE}/api/simulate?url=http://{d}/login", timeout=5).json()
        self.assertEqual(sim["accion"], "BLOQUEAR")
        dele = requests.delete(f"{BASE}/api/blocklist?dominio={d}", timeout=5)
        self.assertEqual(dele.status_code, 200)

    def test_04_export_endpoint(self):
        r = requests.get(f"{BASE}/api/blocklist/export?formato=hosts", timeout=5)
        self.assertEqual(r.status_code, 200)
        self.assertIn("hosts", r.json()["reglas"])

    def test_05_export_formato_invalido(self):
        r = requests.get(f"{BASE}/api/blocklist/export?formato=nope", timeout=5)
        self.assertEqual(r.status_code, 400)

    def test_06_ack_inexistente(self):
        r = requests.post(f"{BASE}/api/alerts/999999/ack", timeout=5)
        self.assertEqual(r.status_code, 404)


if __name__ == "__main__":
    unittest.main(verbosity=2)
