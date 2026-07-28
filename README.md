# 📊 Análise e Predição de Churn de Clientes

Projeto completo de análise de dados: exploração, dashboard interativo e modelo preditivo de churn (cancelamento), usando uma base pública real de **7.043 clientes** de uma operadora de telecomunicações.

> 📌 Dataset público: [Telco Customer Churn (IBM Sample Data Sets)](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv) — dados reais anonimizados, amplamente usado em análises de retenção de clientes.

## 🎯 Objetivo

Identificar os principais fatores que levam um cliente a cancelar o serviço (churn) e construir um modelo preditivo capaz de sinalizar clientes com alto risco, orientando ações de retenção antes do cancelamento.

## 🖥️ Dashboard interativo

O projeto inclui um **dashboard interativo em HTML** (Plotly), com KPIs e gráficos navegáveis: [`dashboard/index.html`](dashboard/index.html)

Para visualizar: baixe o arquivo e abra no navegador, ou publique via **GitHub Pages** (Settings → Pages → Branch: main → pasta `/dashboard`).

## 🛠️ Stack utilizada

| Ferramenta | Uso no projeto |
|---|---|
| **Python** (pandas, matplotlib, scikit-learn) | Tratamento de dados, EDA e modelo preditivo |
| **SQL** (T-SQL / SQL Server) | Consultas analíticas equivalentes ([`sql/queries.sql`](sql/queries.sql)) |
| **Plotly** | Dashboard interativo standalone |
| **Jupyter Notebook** | Documentação completa da análise |

## 📁 Estrutura do repositório

```
customer-churn-analytics/
├── data/
│   ├── telco_customer_churn.csv        # dataset original (público, IBM)
│   └── telco_customer_churn_limpo.csv  # dataset após limpeza
├── notebooks/
│   ├── eda.py                          # script de análise exploratória
│   └── analise_churn_clientes.ipynb    # notebook completo (EDA + modelo)
├── model/
│   └── modelo_churn.py                 # regressão logística + métricas
├── dashboard/
│   ├── gerar_dashboard.py
│   └── index.html                      # dashboard interativo (Plotly)
├── sql/
│   └── queries.sql                     # consultas SQL Server
├── images/                             # gráficos exportados da análise
└── README.md
```

## 🔍 Principais insights

- **Taxa de churn geral: 26,6%** dos 7.032 clientes analisados (após limpeza).
- **Contrato mensal** tem 42,7% de churn vs. **2,8%** em contratos de 2 anos — o fator de maior impacto isolado.
- **Primeiros 6 meses** de relacionamento concentram 53,3% de churn — período crítico de retenção.
- **Pagamento via cheque eletrônico** tem quase 3x mais churn que cartão automático (45,3% vs. 15,3%).
- Clientes com **Suporte Técnico ativo** têm churn de apenas 15,2%, bem abaixo da média geral.

## 🤖 Modelo preditivo

Regressão Logística com balanceamento de classes, atingindo:

| Métrica | Valor |
|---|---|
| ROC-AUC | 0.840 |
| Acurácia | 0.733 |
| Recall | 0.797 |

O modelo identifica **tenure, mensalidade, tipo de contrato e tipo de internet** como os fatores de maior peso na predição de churn — em linha com os insights da análise exploratória.

## 💡 Recomendações de negócio geradas pela análise

1. Incentivar migração de contratos mensais para planos anuais/bianuais.
2. Reforçar acompanhamento e sucesso do cliente nos primeiros 6 meses.
3. Incentivar métodos de pagamento automático em vez de cheque eletrônico.
4. Oferecer Suporte Técnico e Segurança Online proativamente, especialmente a clientes de fibra óptica.
5. Usar o modelo para gerar mensalmente uma lista de clientes de alto risco, direcionando ações de retenção.

Análise completa, com gráficos e código comentado, no [notebook](notebooks/analise_churn_clientes.ipynb).

## 👤 Sobre mim

Sou Analista de Sistemas ERP com experiência prática em suporte técnico avançado, implantação de módulos, ITSM e automação de processos, em transição de carreira para Análise de Dados. Pós-graduado em Ciência de Dados e Engenharia da Computação.

[LinkedIn](https://www.linkedin.com/in/christian-ferreira-202570204/) · christiansf1234@gmail.com
