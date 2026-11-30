"""Sinais climáticos locais do Kalma.Institute (motor Halcyon) por município.

Fonte: CSV público do Kalma.Institute com um resumo por lugar acompanhado: quantos dias da
janela tiveram boletim diário e em quantos desses dias havia um sinal de intensidade média ou
alta de cada tipo. Cada sinal compara a previsão dos próximos dias com o histórico do próprio
lugar (percentis locais), então "chuva forte" em Fortaleza e em Curitiba querem dizer coisas
diferentes em milímetros e a mesma coisa em raridade.

Saída: dados/kalma_sinais.csv (cod IBGE de 7 dígitos, dias acompanhados e % de dias com sinal).
Uso: .venv/bin/python -I scripts/kalma_sinais.py [caminho_ou_url_do_csv]
"""
import csv, io, sys, unicodedata
from pathlib import Path

import requests

RAIZ = Path(__file__).resolve().parent.parent
D = RAIZ / "dados"
URL = "https://kalma.institute/dados/sinais-municipios-2026-08-01_2026-11-29.csv"
LOCAL = D / "brutos/kalma/sinais_lugares_2026-08-01_2026-11-29.csv"
JANELA = ("2026-08-01", "2026-11-29")
DIAS_JANELA = 121
MIN_COBERTURA = 0.9  # só entra quem tem boletim em 90% dos dias da janela

# colunas do CSV: slug, name, days, heavy_rain, dry_stretch, heat, cold, any (docs em kalma.institute)
# lugares do Kalma que não são município (bairros) ficam de fora
NAO_MUNICIPIO = {"artur-alvim-sao-paulo-br"}
UF_POR_NOME = {"sao-paulo": "SP", "minas-gerais": "MG", "rio-grande-d": "RS", "mato-grosso": "MT",
               "santa-catari": "SC", "sergipe": "SE", "parana": "PR"}


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn").replace("'", "")


def uf_do_slug(slug):
    if slug == "brasilia-br":
        return "DF"
    partes = slug.rsplit("-", 2)
    if len(partes) == 3 and len(partes[1]) == 2 and partes[1] != "d":
        return partes[1].upper()
    return next(v for k, v in UF_POR_NOME.items() if slug.endswith(k + "-br"))


def ler_fonte(arg):
    if arg and not arg.startswith("http"):
        return open(arg, encoding="utf-8").read()
    url = arg or URL
    try:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        LOCAL.parent.mkdir(parents=True, exist_ok=True)
        LOCAL.write_text(r.text, encoding="utf-8")
        return r.text
    except Exception as e:  # sem rede: usa a cópia em dados/brutos/kalma/
        print("  download falhou (", e, "), usando", LOCAL.relative_to(RAIZ))
        return LOCAL.read_text(encoding="utf-8")


def main():
    texto = ler_fonte(sys.argv[1] if len(sys.argv) > 1 else None)
    mun = list(csv.DictReader(open(D / "municipios.csv", encoding="utf-8")))
    idx = {(norm(m["nome"]), m["uf"]): m["cod"] for m in mun}
    saida, fora = [], []
    for r in csv.DictReader(io.StringIO(texto)):
        r["nome"] = r.get("name", r.get("nome"))
        if r["slug"] in NAO_MUNICIPIO:
            fora.append((r["nome"], "não é município"))
            continue
        cod = idx.get((norm(r["nome"]), uf_do_slug(r["slug"])))
        if not cod:
            fora.append((r["nome"], "sem código IBGE"))
            continue
        dias = int(r["days"])
        if dias < MIN_COBERTURA * DIAS_JANELA:
            fora.append((r["nome"], f"{dias} dias, abaixo de {MIN_COBERTURA:.0%} da janela"))
            continue
        pct = lambda k: round(100 * int(r[k]) / dias, 1)
        saida.append({"cod": cod, "dias": dias, "chuva_forte_pct": pct("heavy_rain"), "estiagem_pct": pct("dry_stretch"),
                      "calor_pct": pct("heat"), "frio_pct": pct("cold"), "algum_sinal_pct": pct("any"),
                      "inicio": JANELA[0], "fim": JANELA[1]})
    saida.sort(key=lambda x: int(x["cod"]))
    with open(D / "kalma_sinais.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(saida[0]))
        w.writeheader()
        w.writerows(saida)
    print(f"  {len(saida)} municípios em dados/kalma_sinais.csv; fora: {len(fora)}")
    for n, m in fora:
        print("   -", n + ":", m)


if __name__ == "__main__":
    main()
