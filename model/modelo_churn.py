"""
Modelo Preditivo de Churn
Regressão Logística com pré-processamento de variáveis categóricas.
Objetivo: prever probabilidade de churn e identificar os principais fatores de risco.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                              f1_score, roc_auc_score, confusion_matrix, RocCurveDisplay)

BASE = "/home/claude/portfolio/customer-churn-analytics/"
IMG = BASE + "images/"

df = pd.read_csv(BASE + "data/telco_customer_churn_limpo.csv")

target = "Churn_flag"
drop_cols = ["customerID", "Churn", "Churn_flag", "tenure_faixa"]
X = df.drop(columns=drop_cols)
y = df[target]

# one-hot encoding para variáveis categóricas
X = pd.get_dummies(X, drop_first=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression(max_iter=2000, class_weight="balanced", random_state=42)
model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)
y_proba = model.predict_proba(X_test_scaled)[:, 1]

metrics = {
    "Acurácia": accuracy_score(y_test, y_pred),
    "Precisão": precision_score(y_test, y_pred),
    "Recall": recall_score(y_test, y_pred),
    "F1-score": f1_score(y_test, y_pred),
    "ROC-AUC": roc_auc_score(y_test, y_proba),
}
print("MÉTRICAS DO MODELO (Regressão Logística):")
for k, v in metrics.items():
    print(f"  {k}: {v:.3f}")

# ------------------------------------------------------------
# Matriz de confusão
# ------------------------------------------------------------
cm = confusion_matrix(y_test, y_pred)
fig, ax = plt.subplots(figsize=(5, 4.5))
im = ax.imshow(cm, cmap="Blues")
ax.set_xticks([0, 1]); ax.set_xticklabels(["Não Churn", "Churn"])
ax.set_yticks([0, 1]); ax.set_yticklabels(["Não Churn", "Churn"])
ax.set_xlabel("Previsto"); ax.set_ylabel("Real")
ax.set_title("Matriz de Confusão")
for i in range(2):
    for j in range(2):
        ax.text(j, i, cm[i, j], ha="center", va="center",
                color="white" if cm[i, j] > cm.max()/2 else "black", fontsize=14)
plt.tight_layout()
plt.savefig(IMG + "matriz_confusao.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# Curva ROC
# ------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.5, 4.5))
RocCurveDisplay.from_predictions(y_test, y_proba, ax=ax, color="#2DD4BF")
ax.set_title(f"Curva ROC (AUC = {metrics['ROC-AUC']:.3f})")
plt.tight_layout()
plt.savefig(IMG + "curva_roc.png", dpi=150)
plt.close()

# ------------------------------------------------------------
# Top 10 variáveis mais relevantes (maior peso absoluto)
# ------------------------------------------------------------
coefs = pd.Series(model.coef_[0], index=X.columns)
top_coefs = coefs.reindex(coefs.abs().sort_values(ascending=False).index).head(10)
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#C0392B" if v > 0 else "#2DD4BF" for v in top_coefs.values]
ax.barh(top_coefs.index[::-1], top_coefs.values[::-1], color=colors[::-1])
ax.set_xlabel("Peso no modelo (vermelho = aumenta risco de churn)")
ax.set_title("Top 10 Fatores que Mais Influenciam o Churn")
plt.tight_layout()
plt.savefig(IMG + "top_fatores_churn.png", dpi=150)
plt.close()

with open(IMG + "model_metrics.txt", "w") as f:
    f.write("MÉTRICAS DO MODELO (Regressão Logística)\n")
    f.write("-" * 40 + "\n")
    for k, v in metrics.items():
        f.write(f"{k}: {v:.3f}\n")
    f.write("\nTop 10 fatores (coeficientes):\n")
    f.write(top_coefs.to_string())

print("\nTop fatores de churn:")
print(top_coefs)
