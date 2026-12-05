"""Reproduz as contagens do primeiro projeto em SQLite."""
import csv
import sqlite3
from pathlib import Path

pasta = Path(__file__).resolve().parent
with sqlite3.connect(":memory:") as banco:
    banco.execute(
        "CREATE TABLE exames (exame_id TEXT PRIMARY KEY, paciente_id TEXT, "
        "turno TEXT, modalidade TEXT, espera_min INTEGER)"
    )
    with (pasta / "exames.csv").open(encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            linha["espera_min"] = int(linha["espera_min"]) if linha["espera_min"] else None
            banco.execute(
                "INSERT INTO exames VALUES (:exame_id, :paciente_id, :turno, :modalidade, :espera_min)",
                linha,
            )
    for consulta in (pasta / "consulta.sql").read_text(encoding="utf-8").split(";"):
        if consulta.strip():
            resultado = banco.execute(consulta)
            print(" | ".join(coluna[0] for coluna in resultado.description))
            for registro in resultado:
                print(" | ".join(map(str, registro)))
