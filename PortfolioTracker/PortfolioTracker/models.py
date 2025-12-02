from datetime import date as _date
from datetime import datetime
from typing import Optional, Literal, Union, Any
from pydantic import BaseModel, Field, field_validator
from decimal import Decimal


class SymbolModel(BaseModel):
    """Core stock information model, mapping to the 'symbols' table."""

    # id: Optional[int] = Field(None, description="Primary Key ID")
    symbol: str = Field(..., description="Stock Ticker Symbol (Primary Key)")
    name: str = Field(None, alias="shortName")
    sector: str = Field(None)
    exchange: str = Field(None, alias="fullExchangeName")
    industry: str = Field(None)
    market_cap: int = Field(..., alias="marketCap")
    beta: Decimal = Field(None)
    long_business_summary: str = Field(None, alias="longBusinessSummary")


class PricingModel(BaseModel):
    """Daily or historical price data, mapping to the 'pricing' table."""

    symbol: str = Field(..., description="Foreign Key to symbols table")
    # date_update: datetime = Field(
    #     default_factory=datetime, description="Date of the price data"
    # )
    price: Decimal = Field(None, alias="regularMarketPrice")
    open: Decimal = Field(None)
    close: Decimal = Field(alias="previousClose")
    high: Decimal = Field(None, alias="dayHigh")
    low: Decimal = Field(None, alias="dayLow")
    volume: int = Field(..., description="Trading volume")
    average_volume: int = Field(..., alias="averageVolume")
    previous_close: Decimal = Field(alias="previousClose")
    fifty_two_weeks_low: Decimal = Field(alias="fiftyTwoWeekLow")
    fifty_two_weeks_high: Decimal = Field(alias="fiftyTwoWeekHigh")


class FinancialsModel(BaseModel):
    """Company performance and valuation data, mapping to the 'financials'"""

    symbol: str = Field(..., description="Foreign Key to symbols table")
    # date_update: _date = Field(description="Foreign Key pricing.date_update")
    trailing_pe: Optional[Decimal] = Field(..., alias="trailingPE")
    trailing_eps: Optional[Decimal] = Field(..., alias="trailingEps")
    price_to_book: Optional[Decimal] = Field(..., alias="priceToBook")
    price_to_sales_trailing_12m: Optional[Decimal] = Field(
        alias="priceToSalesTrailing12Months"
    )
    enterprise_to_revenue: Optional[Decimal] = Field(alias="enterpriseToRevenue")
    payout_ratio: Optional[Decimal] = Field(..., alias="payoutRatio")
    total_revenue: Optional[Decimal] = Field(..., alias="totalRevenue")
    gross_profits: Optional[Decimal] = Field(..., alias="grossProfits")
    profit_margins: Optional[Decimal] = Field(..., alias="profitMargins")
    return_on_equity: Optional[Decimal] = Field(..., alias="returnOnEquity")
    debt_to_equity: Optional[Decimal] = Field(..., alias="debtToEquity")
    target_median_price: Optional[Decimal] = Field(alias="targetMedianPrice")
    average_analyst_price: str = Field(..., alias="averageAnalystRating")
    held_percent_inst: Optional[Decimal] = Field(alias="heldPercentInstitutions")


class DividendModel(BaseModel):
    """Dividend and yield data, mapping to the 'dividends' table."""

    symbol: str = Field(..., description="Foreign Key to symbols table")
    dividend_rate: Union[Decimal, None, str] = Field(None, alias="dividendRate")
    dividend_yield: Union[Decimal, None, str] = Field(None, alias="dividendYield")
    ex_dividend_date: Optional[_date] = Field(None, alias="exDividendDate")
    
    @field_validator("dividend_rate", "dividend_yield", mode="before")
    @classmethod
    def convert_none_to_zero(cls, value):
        if value in (None, "", "None", "nan", "NaN"):
            return Decimal("0")
        try:
            return Decimal(str(value))
        except Exception:
            return Decimal("0")

    @field_validator("ex_dividend_date", mode="before")
    def parse_date(cls, v):
        if v in (None, "", "None", "nan", "NaN"):
            return None
        if isinstance(v, (datetime, _date)):
            return v.date() if isinstance(v, datetime) else v
        try:
            # Try to parse date string automatically
            return datetime.fromisoformat(v).date()
        except Exception:
            return None


class AccountModel(BaseModel):
    """User-level account tracking, mapping to the 'accounts' table."""

    id: int = Field(..., description="Primary Key ID")
    name: str
    holdings: Decimal = Field(description="Total number of distinct holdings")
    total: Decimal = Field(description="Total current value of the account")
    returns: Decimal = Field(..., description="Account returns")


class PortfolioModel(BaseModel):
    """Trades and positions, mapping to the 'portfolio' table."""

    id: Optional[int] = Field(None, description="Trade/Position ID")
    account_id: int = Field(..., description="Foreign Key to accounts table")
    symbol: str = Field(..., description="Foreign Key to symbols table")
    shares: Decimal
    cost: Decimal = Field(description="Total cost basis of the transaction")
    type: str = Field(..., description="e.g., 'BUY', 'SELL', 'ADJUST'")
    date_traded: _date


class UserInputModel(BaseModel):
    """user inputs for searching the symbol and adding trade"""

    symbol: str = Field(description="symbol/name ticker")
    cost: Decimal = Field(None, description="cost of the shares ")
    shares: Decimal = Field(None, description="shares user bougth")
    type: Literal["buy", "sell"] = Field("buy", description="buy or sell ")
    # date: _date
    date_traded: Optional[_date]

    @field_validator("date_traded", mode="before")
    def parse_date_str(cls, value: Any) -> Any:
        if value is None or (isinstance(value, str) and value.strip() == ""):
            # no date provided → use today
            return _date.today()

        if isinstance(value, str):
            try:
                # Enforce strict format: YYYY-MM-DD
                return datetime.strptime(value, "%Y-%m-%d").date()
            except ValueError:
                # if invalid format (e.g. "2025" or "2025-11"), raise error
                raise ValueError(
                    f"Invalid date format '{value}'.\
                                    Expected format: YYYY-MM-DD"
                )
        return value


class UserdeleteModel(BaseModel):
    """user for deleting a trade"""

    symbol: str = Field(description="symobl")
    id: int
