-- Finance Database schema 

-- symbol: core stock info 

CREATE TABLE IF NOT EXISTS symbols (
    id                        INTEGER PRIMARY KEY AUTOINCREMENT,
    symbol                    TEXT UNIQUE NOT NULL,
    name                      TEXT,
    sector                    TEXT,
    industry                  TEXT,
    market_cap                BIGINT,
    beta                      NUMERIC(2,2),
    exchange                  TEXT,
    long_business_summary     TEXT
);

-- daily or historical price data

CREATE TABLE IF NOT EXISTS pricing(
    symbol                    TEXT NOT NULL,
    date_update               DATE NOT NULL,
    open                      NUMERIC(20, 10),
    close                     NUMERIC(20, 10),
    high                      NUMERIC(20, 10),
    low                       NUMERIC(20, 10),
    volume                    BIGINT,
    averageVolume             INT,
    previous_close            NUMERIC(20, 10),
    fifty_two_weeks_low       NUMERIC(20, 10),
    fifty_two_weeks_high      NUMERIC(20, 10),
    PRIMARY KEY (symbol, date_update),
    FOREIGN KEY (symbol) REFERENCES symbols(symbol)
);

-- financial: company perforamnce
CREATE TABLE IF NOT EXISTS financials (
    symbol                      TEXT,
    trailing_pe                 NUMERIC(20, 10),
    trailing_eps                NUMERIC(20, 10),
    price_to_book               NUMERIC(20, 10),
    price_to_sales_trailing_12m NUMERIC(20, 10),
    enterprise_to_revenue       NUMERIC(20, 10),
    payout_ratio                NUMERIC(20, 10),
    total_revenue               NUMERIC(20, 10),
    gross_profits               NUMERIC(20, 10),
    profit_margins              NUMERIC(20, 10),
    return_on_equity            NUMERIC(20, 10),
    debt_to_equity              NUMERIC(20, 10),
    target_median_price         NUMERIC(20, 10),
    average_analyst_price       TEXT,
    held_percent_inst           NUMERIC(20, 10),
    date_update                 DATE,
    FOREIGN KEY(date_update) REFERENCES  pricing(date_update),
    FOREIGN KEY(symbol) REFERENCES symbols(symbol)
    
);

-- Dividends: dividend & yield data

CREATE TABLE IF NOT EXISTS dividends (
    symbol              TEXT,
    dividend_rate       NUMERIC(20, 10),
    dividend_yield      NUMERIC(20, 10),
    ex_dividend_date    DATE,
    date_update         DATE,
    FOREIGN KEY(date_update) REFERENCES  pricing(date_update),
    FOREIGN KEY(symbol) REFERENCES symbols(symbol)
);

--  Accounts: user-level tracking

-- CREATE TABLE IF NOT EXISTS accounts (
--     id          INTEGER PRIMARY KEY,
--     name        TEXT,
--     holdings    NUMERIC(20, 10),
--     total       NUMERIC(20, 10),
--     returns     DOUBLE
-- );

-- Portfolio: trades and positions
-- -----------------------------
CREATE TABLE IF NOT EXISTS portfolio (
    id              INTEGER,
    account_id      INTEGER,
    symbol          TEXT,
    shares          NUMERIC(20, 10),
    cost            NUMERIC(20, 10),
    type            TEXT,
    date_traded     DATE,
    FOREIGN KEY(account_id) REFERENCES accounts(id),
    FOREIGN KEY(symbol) REFERENCES symbols(symbol)
);

-- Views: simplified analytics

CREATE VIEW IF NOT EXISTS company_overview AS
SELECT 
    s.symbol,
    s.name,
    s.sector,
    s.industry,
    p.close AS last_close,
    f.trailing_pe,
    f.trailing_eps,
    f.price_to_book,
    d.dividend_yield
FROM symbols s
LEFT JOIN pricing p ON s.symbol = p.symbol
LEFT JOIN financials f ON s.symbol = f.symbol
LEFT JOIN dividends d ON s.symbol = d.symbol;

CREATE VIEW IF NOT EXISTS portfolio_summary AS
SELECT 
    a.name AS account_name,
    p.symbol,
    SUM(p.shares) AS total_shares,
    SUM(p.cost) AS total_cost
FROM portfolio p
JOIN accounts a ON a.id = p.account_id
GROUP BY a.name, p.symbol;

