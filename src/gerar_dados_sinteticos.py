import os
import numpy as np
import pandas as pd

# Gera datasets puramente ilustrativos (fictícios) para demonstrar os testes estatísticos
os.makedirs("data", exist_ok=True)
rng = np.random.default_rng(42)

# 1. Dataset Ilustrativo - Case 1: Teste Pareado Check-Peso vs. Balança Referência
n_cw = 50
peso_real = rng.normal(loc=50.00, scale=1.50, size=n_cw)
diferenca = rng.normal(loc=-0.25, scale=0.35, size=n_cw)
peso_cw = peso_real + diferenca

df_cw = pd.DataFrame({
    "amostra_id": range(1, n_cw + 1),
    "peso_real_g": np.round(peso_real, 2),
    "peso_checkpeso_g": np.round(peso_cw, 2),
    "diferenca_g": np.round(diferenca, 4)
})
df_cw.to_csv("data/checkpeso_pareado.csv", index=False)

# 2. Dataset Ilustrativo - Case 2: Perda de Velocidade por Cristalização nos Túneis
n_linhas = 30
l1 = np.clip(rng.normal(loc=0.010, scale=0.012, size=n_linhas), 0, None)
l2 = np.clip(rng.normal(loc=0.080, scale=0.045, size=n_linhas), 0, None)
l3 = np.clip(rng.normal(loc=0.050, scale=0.030, size=n_linhas), 0, None)

df_tuneis = pd.DataFrame({
    "linha": (["Linha 1"] * n_linhas) + (["Linha 2"] * n_linhas) + (["Linha 3"] * n_linhas),
    "perda_cristalizacao_pct": np.round(np.concatenate([l1, l2, l3]) * 100, 3)
})
df_tuneis.to_csv("data/perdas_cristalizacao.csv", index=False)

print("Datasets ilustrativos gerados com sucesso em /data.")
