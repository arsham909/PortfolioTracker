-- Finance Database schema 

-- symbol: core stock info 

CREATE TABLE IF NOT EXISTS symbols (
    symbol                    TEXT PRIMARY KEY NOT NULL,
    name                      TEXT,
    sector                    TEXT,
    industry                  TEXT,
    market_cap                BIGINT,
    beta                      NUMERIC(4,2),
    exchange                  TEXT,
    long_business_summary     TEXT
);

-- daily or historical price data

CREATE TABLE IF NOT EXISTS pricing(
    symbol                    TEXT PRIMARY KEY NOT NULL,
    price                     NUMERIC(20, 10),
    open                      NUMERIC(20, 10),
    close                     NUMERIC(20, 10),
    high                      NUMERIC(20, 10),
    low                       NUMERIC(20, 10),
    volume                    BIGINT,
    average_volume             INT,
    previous_close            NUMERIC(20, 10),
    fifty_two_weeks_low       NUMERIC(20, 10),
    fifty_two_weeks_high      NUMERIC(20, 10),
);

-- financial: company perforamnce
CREATE TABLE IF NOT EXISTS financials (
    symbol                      TEXT PRIMARY KEY NOT NULL,
    trailing_pe                 NUMERIC(20, 10),
    trailing_eps                NUMERIC(20, 10),
    price_to_book               NUMERIC(20, 10),
    price_to_sales_trailing_12m NUMERIC(20, 10),
    enterprise_to_revenue       NUMERIC(20, 10),
    payout_ratio                NUMERIC(20, 10),
    total_revenue               NUMERIC(30, 10),
    gross_profits               NUMERIC(30, 10),
    profit_margins              NUMERIC(20, 15),
    return_on_equity            NUMERIC(20, 10),
    debt_to_equity              NUMERIC(20, 10),
    target_median_price         NUMERIC(20, 10),
    average_analyst_price       TEXT,
    held_percent_inst           NUMERIC(20, 10),
    date_update                 DATE,
    FOREIGN KEY(symbol) REFERENCES symbols(symbol)
    
);

-- Dividends: dividend & yield data

CREATE TABLE IF NOT EXISTS dividends (
    symbol              TEXT,
    dividend_rate       NUMERIC(20, 10),
    dividend_yield      NUMERIC(20, 10),
    ex_dividend_date    DATE,
    date_update         DATE,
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
CREATE SEQUENCE my_id_seq START 1;
CREATE TABLE IF NOT EXISTS portfolio (
    id              INTEGER PRIMARY KEY DEFAULT nextval('my_id_seq'),
    symbol          TEXT NOT NULL,
    shares          NUMERIC(20, 10) NOT NULL,
    cost            NUMERIC(20, 10) NOT NULL,
    type            TEXT NOT NULL,
    date_traded     DATE NOT NULL,
    FOREIGN KEY(symbol) REFERENCES symbols(symbol)
);

-- Views: simplified analytics

CREATE VIEW IF NOT EXISTS company_overview AS
SELECT 
    s.symbol,
    s.name,
    s.sector,
    s.industry,
    s.market_cap,
    s.beta,
    s.exchange,
    pr.close AS last_close,
    pr.open,
    pr.low,
    pr.high,
    f.trailing_pe AS pe,
    f.trailing_eps As EPS,
    pr.fifty_two_weeks_low ,
    pr.fifty_two_weeks_high ,
    pr.average_volume,
    d.dividend_yield
FROM symbols s
LEFT JOIN pricing pr ON s.symbol = pr.symbol
LEFT JOIN financials f ON s.symbol = f.symbol
LEFT JOIN dividends d ON s.symbol = d.symbol;

CREATE VIEW IF NOT EXISTS portfolio_summary AS
SELECT
    p.symbol,
    pr.price AS current_price,
    pr.close,
    --Total Shares Held (Buy - Sell)
    SUM(CASE WHEN p.type = 'sell' THEN p.shares * -1 ELSE p.shares END) AS total_shares_held, 
    SUM(CASE WHEN p.type = 'buy' THEN p.shares * p.cost ELSE 0 END) AS total_buy_cost,
    total_buy_cost / NULLIF(total_shares_held, 0) AS ac_share,
    --Total Cost (Investment for shares currently held)
    ac_share * total_shares_held AS total_cost,
    --Market Value
    total_shares_held * pr.price AS market_value,
    -- day gain unrealize 
    total_shares_held * (current_price - pr.close) AS day_gain_UNRL,
    -- day gain unrealize (%)
    day_gain_UNRL / pr.close * 100 AS day_gain_UNRLp,
    -- total gain unrealize 
    market_value - total_cost AS total_gain_UNRL,
    -- total gain unrealize (%)
    total_gain_UNRL / total_cost * 100 AS total_gain_UNRLp,
FROM 
    portfolio p
LEFT JOIN 
    pricing pr ON p.symbol = pr.symbol
GROUP BY 
    p.symbol,
    pr.close,
    pr.price;
