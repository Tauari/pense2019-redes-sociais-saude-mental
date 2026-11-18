"""Compara PNS 2019 e PeNSE 2019 nas variáveis do tema: uso de tela/redes sociais x saúde mental.

Uso: python comparar_bases.py dados/
shortcut: percentuais SEM peso amostral (descrevem a amostra, não a população); usar PESO/V0029 se for estimar o Brasil.
"""
import sys
from pathlib import Path

import pandas as pd

D = Path(sys.argv[1] if len(sys.argv) > 1 else "dados")

# ---------------- PNS 2019 (adultos) — arquivo de largura fixa, posições do input_PNS_2019.txt
PNS_COLS = {"V0001": (1, 2), "C006": (108, 1), "C008": (117, 3), "M001": (527, 1), "P04502": (706, 1),
            "Q092": (986, 1), "V00203": (1250, 1), **{f"N0{i}": (554 + i, 1) for i in range(10, 19)}}
pns = pd.read_fwf(D / "pns2019/PNS_2019.txt", colspecs=[(p - 1, p - 1 + w) for p, w in PNS_COLS.values()],
                  names=list(PNS_COLS), dtype=str)
total_pns = len(pns)
pns = pns[pns.M001 == "1"].copy()                      # só o adulto selecionado que respondeu o questionário individual
phq = [f"N0{i}" for i in range(10, 19)]
itens = pns[phq].apply(pd.to_numeric, errors="coerce")
itens = itens.where((itens >= 1) & (itens <= 4)) - 1         # 1..4 -> 0..3 (escala PHQ-9); 9=ignorado vira NaN
pns["phq9"] = itens.sum(axis=1, min_count=9)
pns["depressao"] = pns.phq9 >= 10                       # ponto de corte usual do PHQ-9
assert pns.phq9.dropna().between(0, 27).all()

TELA_PNS = {"1": "<1h", "2": "1-2h", "3": "2-3h", "4": "3-6h", "5": "6h+", "6": "não usa"}
pns["tela"] = pd.Categorical(pns.P04502.map(TELA_PNS), categories=list(TELA_PNS.values()), ordered=True)
pns_ok = pns.dropna(subset=["phq9", "tela"])

# ---------------- PeNSE 2019 (escolares 13-17)
pe_cols = ["B01001A", "B01003", "B03010B", "B07013", "B12003", "B12004", "B12005", "B12006", "B12007", "B12008"]
pense = pd.read_csv(D / "pense2019/Dados/CSV/PENSE2019_MICRODADOS.csv", usecols=lambda c: c.upper() in pe_cols)
pense.columns = pense.columns.str.upper()
total_pense = len(pense)
freq = lambda s: s.where(s.between(1, 5)).ge(4).astype(float).where(s.between(1, 5))  # "na maioria das vezes" ou "sempre"
pense["triste"] = freq(pense.B12005)
pense["ninguem_liga"] = freq(pense.B12006)
pense["vida_nao_vale"] = freq(pense.B12008)
pense["cyberbullying"] = pense.B07013.map({1: "sim", 2: "não"})
pense["tela_sentado"] = pd.cut(pense.B03010B.where(pense.B03010B.between(1, 9)), [0, 2, 3, 5, 9],
                               labels=["até 2h", "2-3h", "3-5h", "mais de 5h"])


def pct(df, by, col):
    t = df.groupby(by, observed=True)[col].agg(["size", "mean"])
    t["mean"] = (t["mean"] * 100).round(1)
    return t.rename(columns={"size": "n", "mean": f"% {col}"}).to_string()


print("# Comparação PNS 2019 × PeNSE 2019\n")
print(f"| | PNS 2019 | PeNSE 2019 |\n|---|---|---|")
print(f"| Registros no arquivo | {total_pns:,} moradores | {total_pense:,} alunos |")
print(f"| Registros úteis p/ o tema | {len(pns_ok):,} adultos (PHQ-9 + tela completos) | "
      f"{pense.dropna(subset=['triste', 'cyberbullying']).shape[0]:,} alunos (tristeza + cyberbullying) |")
print(f"| Idade | {int(pns_ok.C008.astype(int).min())}–{int(pns_ok.C008.astype(int).max())} anos | faixas: <13, 13–15, 16–17, 18+ |")
print(f"| Depressão (PHQ-9 ≥ 10) / tristeza frequente | {pns_ok.depressao.mean():.1%} | {pense.triste.mean():.1%} |")
print(f"| Ofendido/ameaçado por redes sociais | {(pns.V00203 == '1').sum() / pns.V00203.isin(['1','2']).sum():.1%} (12 meses) | "
      f"{pense.cyberbullying.dropna().eq("sim").mean():.1%} (30 dias) |\n")

print("## PNS: depressão por tempo de tela no lazer (redes sociais, vídeos, jogos)\n")
print("```"); print(pct(pns_ok, "tela", "depressao")); print("```\n")
print("## PNS: depressão × ofendido por redes sociais (V00203)\n")
print("```"); print(pct(pns_ok[pns_ok.V00203.isin(["1", "2"])].assign(V00203=lambda d: d.V00203.map({"1": "sim", "2": "não"})),
          "V00203", "depressao")); print("```\n")
print("## PeNSE: saúde mental × cyberbullying\n")
for c in ["triste", "ninguem_liga", "vida_nao_vale"]:
    print("```"); print(pct(pense.dropna(subset=[c]), "cyberbullying", c)); print("```\n")
print("## PeNSE: tristeza por tempo sentado em tela (dia de semana)\n")
print("```"); print(pct(pense.dropna(subset=["triste"]), "tela_sentado", "triste")); print("```")
