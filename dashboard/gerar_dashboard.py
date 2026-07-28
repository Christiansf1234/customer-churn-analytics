"""
Gera um dashboard HTML interativo (standalone) usando Plotly.
Pode ser aberto direto no navegador ou publicado via GitHub Pages.
"""
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio

BASE = "/home/claude/portfolio/customer-churn-analytics/"
df = pd.read_csv(BASE + "data/telco_customer_churn_limpo.csv")

TEAL = "#2DD4BF"
RED = "#C0392B"
NAVY = "#0F2740"
BG = "#0A1929"

template = go.layout.Template()
template.layout.paper_bgcolor = BG
template.layout.plot_bgcolor = BG
template.layout.font = dict(color="#EAF2F8", family="Arial, sans-serif")
template.layout.xaxis = dict(gridcolor="#1B3A5C")
template.layout.yaxis = dict(gridcolor="#1B3A5C")

# KPIs
total_clientes = len(df)
churn_rate = df["Churn_flag"].mean() * 100
receita_mensal = df["MonthlyCharges"].sum()
receita_em_risco = df[df["Churn"] == "Yes"]["MonthlyCharges"].sum()

# 1) Churn por contrato
churn_contrato = df.groupby("Contract")["Churn_flag"].mean().sort_values(ascending=False) * 100
fig1 = go.Figure(go.Bar(x=churn_contrato.index, y=churn_contrato.values,
                         marker_color=RED, text=[f"{v:.1f}%" for v in churn_contrato.values],
                         textposition="outside"))
fig1.update_layout(template=template, title="Taxa de Churn por Tipo de Contrato",
                    yaxis_title="% de churn", height=380, margin=dict(t=50, b=30))

# 2) Churn por tenure
bins = [0, 6, 12, 24, 48, 72]
labels = ["0-6m", "7-12m", "13-24m", "25-48m", "49-72m"]
df["tenure_faixa"] = pd.cut(df["tenure"], bins=bins, labels=labels, include_lowest=True)
churn_tenure = df.groupby("tenure_faixa", observed=True)["Churn_flag"].mean() * 100
fig2 = go.Figure(go.Scatter(x=churn_tenure.index.astype(str), y=churn_tenure.values,
                             mode="lines+markers+text", line=dict(color=TEAL, width=3),
                             marker=dict(size=9), text=[f"{v:.0f}%" for v in churn_tenure.values],
                             textposition="top center"))
fig2.update_layout(template=template, title="Taxa de Churn por Tempo de Casa",
                    yaxis_title="% de churn", height=380, margin=dict(t=50, b=30))

# 3) Churn por método de pagamento
churn_pgto = df.groupby("PaymentMethod")["Churn_flag"].mean().sort_values() * 100
fig3 = go.Figure(go.Bar(y=churn_pgto.index, x=churn_pgto.values, orientation="h",
                         marker_color=NAVY, text=[f"{v:.1f}%" for v in churn_pgto.values],
                         textposition="outside"))
fig3.update_layout(template=template, title="Taxa de Churn por Método de Pagamento",
                    xaxis_title="% de churn", height=380, margin=dict(t=50, b=30, l=150))

# 4) Distribuição de mensalidade
fig4 = go.Figure()
fig4.add_trace(go.Histogram(x=df[df["Churn"]=="No"]["MonthlyCharges"], name="Não fez churn",
                             marker_color=TEAL, opacity=0.65, nbinsx=30))
fig4.add_trace(go.Histogram(x=df[df["Churn"]=="Yes"]["MonthlyCharges"], name="Fez churn",
                             marker_color=RED, opacity=0.65, nbinsx=30))
fig4.update_layout(template=template, barmode="overlay", title="Distribuição de Mensalidade",
                    xaxis_title="Mensalidade (R$)", yaxis_title="Qtd. de clientes",
                    height=380, margin=dict(t=50, b=30), legend=dict(x=0.65, y=0.95))

# 5) Serviços adicionais
servicos = ["OnlineSecurity", "TechSupport", "OnlineBackup", "DeviceProtection"]
nomes = ["Segurança Online", "Suporte Técnico", "Backup Online", "Proteção Dispositivo"]
vals = [df[df[s] == "Yes"]["Churn_flag"].mean() * 100 for s in servicos]
fig5 = go.Figure(go.Bar(x=nomes, y=vals, marker_color=TEAL,
                         text=[f"{v:.1f}%" for v in vals], textposition="outside"))
fig5.update_layout(template=template, title="Churn entre Clientes com Serviços Adicionais",
                    yaxis_title="% de churn", height=380, margin=dict(t=50, b=30))

def fig_to_div(fig, div_id):
    return pio.to_html(fig, include_plotlyjs=False, full_html=False, div_id=div_id)

html_parts = [fig_to_div(fig1, "fig1"), fig_to_div(fig2, "fig2"), fig_to_div(fig3, "fig3"),
              fig_to_div(fig4, "fig4"), fig_to_div(fig5, "fig5")]

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Dashboard - Análise de Churn de Clientes</title>
<script src="https://cdn.plot.ly/plotly-2.32.0.min.js"></script>
<style>
  body {{ background:{BG}; color:#EAF2F8; font-family: Arial, Helvetica, sans-serif; margin:0; padding:0 30px 40px; }}
  h1 {{ font-size: 28px; padding-top: 30px; }}
  p.subtitle {{ color:#8FB0C9; margin-top:-10px; }}
  .kpi-row {{ display:flex; gap:20px; flex-wrap:wrap; margin: 25px 0 35px; }}
  .kpi-card {{ background:#0F2740; border:1px solid #1B3A5C; border-radius:10px; padding:18px 24px; flex:1; min-width:200px; }}
  .kpi-value {{ font-size: 30px; font-weight:700; color:#2DD4BF; }}
  .kpi-label {{ color:#8FB0C9; font-size:13px; letter-spacing:0.5px; text-transform:uppercase; }}
  .grid {{ display:grid; grid-template-columns: 1fr 1fr; gap:20px; }}
  .card {{ background:#0F2740; border:1px solid #1B3A5C; border-radius:10px; padding:10px; }}
  footer {{ color:#5A5A5A; margin-top:30px; font-size:13px; }}
  @media (max-width: 900px) {{ .grid {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
  <h1>📊 Dashboard — Análise de Churn de Clientes</h1>
  <p class="subtitle">Base pública Telco Customer Churn (IBM Sample Data Sets) · {total_clientes:,} clientes analisados</p>

  <div class="kpi-row">
    <div class="kpi-card"><div class="kpi-value">{total_clientes:,}</div><div class="kpi-label">Clientes analisados</div></div>
    <div class="kpi-card"><div class="kpi-value">{churn_rate:.1f}%</div><div class="kpi-label">Taxa de churn geral</div></div>
    <div class="kpi-card"><div class="kpi-value">R$ {receita_mensal:,.0f}</div><div class="kpi-label">Receita mensal total</div></div>
    <div class="kpi-card"><div class="kpi-value">R$ {receita_em_risco:,.0f}</div><div class="kpi-label">Receita mensal em risco (clientes que deram churn)</div></div>
  </div>

  <div class="grid">
    <div class="card">{html_parts[0]}</div>
    <div class="card">{html_parts[1]}</div>
    <div class="card">{html_parts[2]}</div>
    <div class="card">{html_parts[3]}</div>
  </div>
  <div class="card" style="margin-top:20px;">{html_parts[4]}</div>

  <footer>Dashboard desenvolvido por Christian Ferreira · Projeto de portfólio em Análise de Dados · Dataset público, sem dados sensíveis.</footer>
</body>
</html>
"""

with open(BASE + "dashboard/index.html", "w") as f:
    f.write(html)

print("Dashboard gerado em dashboard/index.html")
