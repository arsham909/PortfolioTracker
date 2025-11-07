import io
import sys
import yfinance as yf
import pandas as pd
from typing import List


class SymbolNotFoundError(Exception):
    """Custom exception for not found symbols."""
    pass


# columns list to get the information from the yfinance what we need
columns_list = [
    'symbol', 'industry', 'sector', 'longBusinessSummary',
    'shortName', 'previousClose', 'open', 'beta', 'volume', 'averageVolume',
    'marketCap', 'fiftyTwoWeekLow', 'fiftyTwoWeekHigh', 'dividendRate',
    'dividendYield', 'payoutRatio', 'exDividendDate', 'trailingPE',
    'trailingEps', 'enterpriseToRevenue', 'priceToBook',
    'totalRevenue', 'grossProfits', 'profitMargins', 'returnOnEquity',
    'debtToEquity', 'targetMedianPrice', 'averageAnalystRating',
    'heldPercentInstitutions', 'priceToSalesTrailing12Months',
    'dayLow', 'dayHigh', 'fullExchangeName', 'regularMarketPrice'
    ]

lookup_list = [
    'exchange', 'shortName', 'regularMarketPrice', 'industryName', 'quoteType'
    ]


def wanted_columns(df, columns: list = columns_list):
    ticker_info = {}
    for i in columns:
        ticker_info[i] = df[i].values.tolist()
    return ticker_info


def convert_to_dict(data, col: List = columns_list):
    '''convert hte data to string and dictionary '''
    result = {}
    for i in col:
        result[i] = str(data.get(f"{i}", None))
    return result


def symbol_fetch(symbol: str):
    ''' find the symbol if the symbol not there give an error
        block the error that yfinance send to terminal      '''

    stdout_backup = sys.stdout
    stderr_backup = sys.stderr
    sys.stdout = io.StringIO()
    sys.stderr = io.StringIO()
    try:
        ticker = yf.Ticker(symbol)
        data = ticker.info  # may trigger HTTP 404 internally

        # Restore stdout/stderr before processing further
        # it will catch the http error from the terminal
        sys.stdout = stdout_backup
        sys.stderr = stderr_backup

        if not data or "shortName" not in data:
            raise SymbolNotFoundError(f"Symbol '{symbol}' not found.")
        return convert_to_dict(data)

    except Exception as e:
        # Restore stdout/stderr before raising
        sys.stdout = stdout_backup
        sys.stderr = stderr_backup

        # Detect symbol not found inside the exception
        if "Quote not found" in str(e) or "HTTP Error 404" in str(e):
            raise SymbolNotFoundError(f"Symbol '{symbol}' not found.")
        else:
            # Re-raise clean generic error
            raise RuntimeError(
                f"Unexpected error fetching '{symbol}': {e}") from None


def lookup_symbol(query: str) -> pd.DataFrame:
    ''' find the symbol if the symbol not there give an error
        block the error that yfinance send to terminal      '''

    try:
        data = yf.Lookup(query).all
        return data[lookup_list]

    except Exception as e:

        # Detect symbol not found inside the exception
        if "Quote not found" in str(e) or "HTTP Error 404" in str(e):
            raise SymbolNotFoundError(f"Symbol '{query}' not found.")
        else:
            # Re-raise clean generic error
            raise RuntimeError(
                f"Unexpected error fetching '{query}': {e}") from None
