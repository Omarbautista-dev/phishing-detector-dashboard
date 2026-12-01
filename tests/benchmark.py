#!/usr/bin/env python3
"""S11 — Benchmark y evaluación de calidad.

Mide: matriz de confusión, accuracy/precision/recall/F1 sobre el dataset S04,
latencia del motor (p50/p95), latencia de la API y throughput.
Salida: docs/benchmark_resultados.json + resumen por consola.

Uso: python3 tests/benchmark.py
"""
from __future__ import annotations

import csv
import json
import statistics
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import backend.api as api  # noqa: E402
from engine.motor import evaluar  # noqa: E402

N_MOTOR = 2000
N_API = 200
PORT = 8790
REPORTE = ROOT / "docs" / "benchmark_resultados.json"


def percentil(datos: list[float], p: float) -> float:
    datos = sorted(datos)
    k = max(0, min(len(datos) - 1, int(round((p / 100) * (len(datos) - 1)))))
    return datos[k]


def matriz_confusion() -> dict:
    filas = list(csv.DictReader((ROOT / "dataset" / "dataset_normalizado.csv").open(encoding="utf-8")))
    tp = fp = tn = fn = 0
    fp_urls, fn_urls = [], []
    for f in filas:
        r = evaluar(f["url"])
        predicho_malicioso = r["nivel"] != "segura"
        real_malicioso = f["label"] == "phishing"
        if real_malicioso and predicho_malicioso:
            tp += 1
        elif real_malicioso and not predicho_malicioso:
            fn += 1
            fn_urls.append(f["url"])
        elif not real_malicioso and predicho_malicioso:
            fp += 1
            fp_urls.append(f["url"])
        else:
            tn += 1
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    accuracy = (tp + tn) / len(filas)
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "total": len(filas), "tp": tp, "fp": fp, "tn": tn, "fn": fn,
        "accuracy": round(accuracy, 4), "precision": round(precision, 4),
        "recall": round(recall, 4), "f1": round(f1, 4),
        "falsos_positivos": fp_urls, "falsos_negativos": fn_urls,
    }


def latencia_motor() -> dict:
    urls = [
        "https://google.com",
        "http://192.168.0.1/banco-seguro-login@fake.com/verify",
        "http://login-secure-update.ejemplo.largo.sub.dominio.com/verify/account/update/x",
    ]
    tiempos = []
    for i in range(N_MOTOR):
        u = urls[i % len(urls)]
        t0 = time.perf_counter()
        evaluar(u)
        tiempos.append((time.perf_counter() - t0) * 1000)
    return {
        "n": N_MOTOR,
        "media_ms": round(statistics.mean(tiempos), 3),
        "p50_ms": round(percentil(tiempos, 50), 3),
        "p95_ms": round(percentil(tiempos, 95), 3),
        "p99_ms": round(percentil(tiempos, 99), 3),
        "max_ms": round(max(tiempos), 3),
    }


def latencia_api() -> dict:
    srv = api.main(PORT)
    base = f"http://127.0.0.1:{PORT}"
    url = "http://192.168.0.1/banco-seguro-login@fake.com/verify"
    try:
        requests.get(f"{base}/api/health", timeout=5)  # warm-up
        tiempos = []
        t0 = time.perf_counter()
        for _ in range(N_API):
            t1 = time.perf_counter()
            r = requests.post(f"{base}/api/analyze", json={"url": url}, timeout=5)
            r.raise_for_status()
            tiempos.append((time.perf_counter() - t1) * 1000)
        total = time.perf_counter() - t0
    finally:
        srv.shutdown()
    return {
        "n": N_API,
        "media_ms": round(statistics.mean(tiempos), 3),
        "p50_ms": round(percentil(tiempos, 50), 3),
        "p95_ms": round(percentil(tiempos, 95), 3),
        "p99_ms": round(percentil(tiempos, 99), 3),
        "max_ms": round(max(tiempos), 3),
        "throughput_rps": round(N_API / total, 1),
    }


def main() -> None:
    print("[S11] Evaluando calidad sobre dataset S04...")
    mc = matriz_confusion()
    print("[S11] Midiendo latencia del motor...")
    motor = latencia_motor()
    print("[S11] Midiendo latencia de la API...")
    apit = latencia_api()
    resultado = {
        "fecha": time.strftime("%Y-%m-%d %H:%M:%S"),
        "dataset": "dataset/dataset_normalizado.csv",
        "calidad": mc,
        "latencia_motor": motor,
        "latencia_api": apit,
    }
    REPORTE.write_text(json.dumps(resultado, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(resultado, indent=2, ensure_ascii=False))
    print(f"\n[S11] Resultados guardados en {REPORTE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
