-- ============================================================
-- Projeto: Análise de Churn de Clientes (Telco)
-- Consultas em T-SQL / SQL Server sobre a tabela clientes_churn,
-- equivalente ao CSV usado na análise em Python.
-- ============================================================

CREATE TABLE clientes_churn (
    customer_id        VARCHAR(20)   PRIMARY KEY,
    gender              VARCHAR(10),
    senior_citizen      BIT,
    partner             VARCHAR(5),
    dependents          VARCHAR(5),
    tenure              INT,
    phone_service       VARCHAR(5),
    internet_service    VARCHAR(20),
    online_security     VARCHAR(20),
    tech_support        VARCHAR(20),
    contract            VARCHAR(20),
    payment_method       VARCHAR(30),
    monthly_charges     DECIMAL(8,2),
    total_charges       DECIMAL(10,2),
    churn                VARCHAR(5)
);

-- ------------------------------------------------------------
-- 1) Taxa de churn geral e por tipo de contrato
-- ------------------------------------------------------------
SELECT
    contract,
    COUNT(*)                                                    AS total_clientes,
    SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END)              AS clientes_churn,
    CAST(100.0 * SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*) AS DECIMAL(5,1)) AS pct_churn
FROM clientes_churn
GROUP BY contract
ORDER BY pct_churn DESC;

-- ------------------------------------------------------------
-- 2) Churn por faixa de tempo de casa (tenure)
-- ------------------------------------------------------------
SELECT
    CASE
        WHEN tenure <= 6  THEN '0-6m'
        WHEN tenure <= 12 THEN '7-12m'
        WHEN tenure <= 24 THEN '13-24m'
        WHEN tenure <= 48 THEN '25-48m'
        ELSE '49-72m'
    END                                                          AS faixa_tenure,
    COUNT(*)                                                     AS total_clientes,
    CAST(100.0 * SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*) AS DECIMAL(5,1)) AS pct_churn
FROM clientes_churn
GROUP BY
    CASE
        WHEN tenure <= 6  THEN '0-6m'
        WHEN tenure <= 12 THEN '7-12m'
        WHEN tenure <= 24 THEN '13-24m'
        WHEN tenure <= 48 THEN '25-48m'
        ELSE '49-72m'
    END
ORDER BY MIN(tenure);

-- ------------------------------------------------------------
-- 3) Receita mensal em risco (clientes que deram churn)
-- ------------------------------------------------------------
SELECT
    SUM(CASE WHEN churn = 'Yes' THEN monthly_charges ELSE 0 END) AS receita_mensal_em_risco,
    SUM(monthly_charges)                                          AS receita_mensal_total,
    CAST(100.0 * SUM(CASE WHEN churn = 'Yes' THEN monthly_charges ELSE 0 END)
         / SUM(monthly_charges) AS DECIMAL(5,1))                  AS pct_receita_em_risco
FROM clientes_churn;

-- ------------------------------------------------------------
-- 4) Churn por método de pagamento, ordenado do pior para o melhor
-- ------------------------------------------------------------
SELECT
    payment_method,
    COUNT(*)                                                     AS total_clientes,
    CAST(100.0 * SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*) AS DECIMAL(5,1)) AS pct_churn
FROM clientes_churn
GROUP BY payment_method
ORDER BY pct_churn DESC;

-- ------------------------------------------------------------
-- 5) Efeito de serviços adicionais (segurança online, suporte técnico) no churn
-- ------------------------------------------------------------
SELECT
    online_security,
    tech_support,
    COUNT(*)                                                     AS total_clientes,
    CAST(100.0 * SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*) AS DECIMAL(5,1)) AS pct_churn
FROM clientes_churn
GROUP BY online_security, tech_support
ORDER BY pct_churn DESC;

-- ------------------------------------------------------------
-- 6) Top 10 clientes de maior mensalidade que já deram churn
--    (priorização de win-back / campanhas de retenção)
-- ------------------------------------------------------------
SELECT TOP 10
    customer_id,
    contract,
    monthly_charges,
    tenure
FROM clientes_churn
WHERE churn = 'Yes'
ORDER BY monthly_charges DESC;
