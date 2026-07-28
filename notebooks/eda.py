"""
Análise Exploratória - Customer Churn (Telco)
Dataset público IBM Sample Data Sets (7.043 clientes reais anonimizados).
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

plt.rcParams["figure.facecolor"] = "white"
plt.rcParams["axes.facecolor"] = "white"

BASE = "/home/claude/portfolio/customer-churn-analytics/"
IMG = BASE + "images/"

df = pd.read_csv(BASE + "data/telco_customer_churn.csv")

# limpeza: TotalCharges tem espaços em branco em alguns registros (clientes com tenure=0)
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna(subset=["TotalCharges"]).reset_index(drop=True)
df["Churn_flag"] = (df["Churn"] == "Yes").astype(int)

print(f"Total de clientes após limpeza: {len(df)}")
print(f"Taxa de churn geral: {df['Churn_flag'].mean()*100:.1f}%")

# ------------------------------------------------------------
# 1) Taxa de churn por tipo de contrato
# ------------------------------------------------------------
churn_contrato = df.groupby("Contract")["Churn_flag"].mean().sort_values(ascending=False) * 100
fig, ax = plt.subplots(figsize=(7, 4.5))
bars = ax.bar(churn_contrato.index, churn_contrato.values, color="#C0392B")
ax.set_ylabel("% de churn")
ax.set_title("Taxa de Churn por Tipo de Contrato")
ax.yaxis.set_major_formatter(mtick.PercentFormatter())
for bar, val in zip(bars, churn_contrato.values):
    ax.text(bar.get_x() + bar.get_width()/2, val + 1, f"{val:.1f}%", ha="center", fontsize=10)
plt.tight_layout()
plt.savefig(IMG + "churn_por_contrato.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 2) Taxa de churn por tempo de casa (tenure), em faixas
# ------------------------------------------------------------
bins = [0, 6, 12, 24, 48, 72]
labels = ["0-6m", "7-12m", "13-24m", "25-48m", "49-72m"]
df["tenure_faixa"] = pd.cut(df["tenure"], bins=bins, labels=labels, include_lowest=True)
churn_tenure = df.groupby("tenure_faixa", observed=True)["Churn_flag"].mean() * 100
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(churn_tenure.index.astype(str), churn_tenure.values, marker="o", color="#2DD4BF", linewidth=2)
ax.set_ylabel("% de churn")
ax.set_title("Taxa de Churn por Tempo de Casa (Tenure)")
ax.yaxis.set_major_formatter(mtick.PercentFormatter())
for x, val in zip(churn_tenure.index.astype(str), churn_tenure.values):
    ax.text(x, val + 1.5, f"{val:.0f}%", ha="center", fontsize=9)
plt.tight_layout()
plt.savefig(IMG + "churn_por_tenure.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 3) Taxa de churn por método de pagamento
# ------------------------------------------------------------
churn_pgto = df.groupby("PaymentMethod")["Churn_flag"].mean().sort_values(ascending=False) * 100
fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.barh(churn_pgto.index, churn_pgto.values, color="#0F2740")
ax.set_xlabel("% de churn")
ax.set_title("Taxa de Churn por Método de Pagamento")
ax.xaxis.set_major_formatter(mtick.PercentFormatter())
for bar, val in zip(bars, churn_pgto.values):
    ax.text(val + 0.5, bar.get_y() + bar.get_height()/2, f"{val:.1f}%", va="center", fontsize=9)
plt.tight_layout()
plt.savefig(IMG + "churn_por_pagamento.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 4) Distribuição de Monthly Charges: churn vs não-churn
# ------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.hist(df[df["Churn"]=="No"]["MonthlyCharges"], bins=30, alpha=0.6, label="Não fez churn", color="#2DD4BF")
ax.hist(df[df["Churn"]=="Yes"]["MonthlyCharges"], bins=30, alpha=0.6, label="Fez churn", color="#C0392B")
ax.set_xlabel("Mensalidade (Monthly Charges)")
ax.set_ylabel("Qtd. de clientes")
ax.set_title("Distribuição de Mensalidade: Churn vs. Não-Churn")
ax.legend()
plt.tight_layout()
plt.savefig(IMG + "distribuicao_mensalidade.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# 5) Impacto de serviços adicionais (segurança online, suporte técnico) no churn
# ------------------------------------------------------------
servicos = ["OnlineSecurity", "TechSupport", "OnlineBackup", "DeviceProtection"]
churn_servicos = {}
for s in servicos:
    churn_servicos[s] = df[df[s] == "Yes"]["Churn_flag"].mean() * 100
sem_servico = df[df[servicos].eq("No").any(axis=1)]["Churn_flag"].mean() * 100

fig, ax = plt.subplots(figsize=(8, 4.5))
nomes = ["Segurança\nOnline", "Suporte\nTécnico", "Backup\nOnline", "Proteção\nDispositivo"]
vals = list(churn_servicos.values())
bars = ax.bar(nomes, vals, color="#2DD4BF")
ax.axhline(sem_servico, color="#C0392B", linestyle="--", label=f"Média sem o serviço: {sem_servico:.1f}%")
ax.set_ylabel("% de churn (clientes COM o serviço)")
ax.set_title("Churn entre Clientes que Possuem Serviços Adicionais")
ax.legend(fontsize=8)
for bar, val in zip(bars, vals):
    ax.text(bar.get_x() + bar.get_width()/2, val + 0.5, f"{val:.1f}%", ha="center", fontsize=9)
plt.tight_layout()
plt.savefig(IMG + "churn_servicos_adicionais.png", dpi=150)
plt.close()

resumo = f"""
RESUMO DE INSIGHTS - CUSTOMER CHURN
-------------------------------------
Total de clientes analisados: {len(df)}
Taxa de churn geral: {df['Churn_flag'].mean()*100:.1f}%

Contrato Month-to-month: {churn_contrato.iloc[0]:.1f}% de churn (maior risco)
Contrato Two year: {churn_contrato.iloc[-1]:.1f}% de churn (menor risco)

Clientes nos primeiros 6 meses: {churn_tenure.iloc[0]:.1f}% de churn
Clientes com 49-72 meses de casa: {churn_tenure.iloc[-1]:.1f}% de churn

Pior método de pagamento (churn): {churn_pgto.index[0]} ({churn_pgto.iloc[0]:.1f}%)
Melhor método de pagamento (churn): {churn_pgto.index[-1]} ({churn_pgto.iloc[-1]:.1f}%)

Clientes SEM nenhum serviço adicional: {sem_servico:.1f}% de churn
Clientes COM Suporte Técnico: {churn_servicos['TechSupport']:.1f}% de churn
"""
print(resumo)
with open(IMG + "insights.txt", "w") as f:
    f.write(resumo)

df.to_csv(BASE + "data/telco_customer_churn_limpo.csv", index=False)
