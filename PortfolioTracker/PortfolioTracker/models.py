from datetime import date as _date
from typing import Optional, Literal
from pydantic import BaseModel, Field
from decimal import Decimal


class SymbolModel(BaseModel):
    """Core stock information model, mapping to the 'symbols' table."""
    id: Optional[int] = Field(None, description="Primary Key ID")
    symbol: str = Field(..., description="Stock Ticker Symbol (Primary Key)")
    name: str = Field(None)
    sector: str = Field(None)
    industry: str = Field(None)
    market_cap: int = Field(..., description="Market capitalization (BIGINT)")
    beta: Decimal = Field(None)
    exchange: str = Field(None)
    long_business_summary: str = Field(None)


class PricingModel(BaseModel):
    """Daily or historical price data, mapping to the 'pricing' table."""
    symbol: str = Field(..., description="Foreign Key to symbols table")
    date_update: _date = Field(..., description="Date of the price data")
    open: Decimal
    close: Decimal
    high: Decimal
    low: Decimal
    volume: int = Field(..., description="Trading volume")
    averageVolume: int
    previous_close: Decimal
    fifty_two_weeks_low: Decimal
    fifty_two_weeks_high: Decimal


class FinancialsModel(BaseModel):
    """Company performance and valuation data, mapping to the 'financials' """
    symbol: str = Field(..., description="Foreign Key to symbols table")
    date_update: _date = Field(description="Foreign Key pricing.date_update")
    trailing_pe: Optional[Decimal] = None
    trailing_eps: Optional[Decimal] = None
    price_to_book: Optional[Decimal] = None
    price_to_sales_trailing_12m: Optional[Decimal] = None
    enterprise_to_revenue: Optional[Decimal] = None
    payout_ratio: Optional[Decimal] = None
    total_revenue: Optional[Decimal] = None
    gross_profits: Optional[Decimal] = None
    profit_margins: Optional[Decimal] = None
    return_on_equity: Optional[Decimal] = None
    debt_to_equity: Optional[Decimal] = None
    target_median_price: Optional[Decimal] = None
    average_analyst_price: Optional[Decimal] = None
    held_percent_inst: Optional[Decimal] = None


class DividendModel(BaseModel):
    """Dividend and yield data, mapping to the 'dividends' table."""
    symbol: str = Field(..., description="Foreign Key to symbols table")
    dividend_rate: Decimal
    dividend_yield: Decimal
    ex_dividend_date: _date
    date_update: _date = Field(description="Foreign Key pricing.date_update")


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
    """ user inputs for searching the symbol and adding trade """
    symbol: str = Field(description='symbol/name ticker')
    cost: Decimal = Field(None, description='cost of the shares ')
    shares: Decimal = Field(None, description='shares user bougth')
    type: Literal['buy', 'sell'] = Field('buy', description='buy or sell ')
    date: _date = Field(_date.today(),)
