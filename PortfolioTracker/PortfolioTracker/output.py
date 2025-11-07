from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text
from rich import box
from rich import print
from io import StringIO
from datetime import datetime
import pandas as pd


def create_stock_layout(data):
    console = Console(width=100, height=50)
    layout = Layout()

    # Define top-level layout structure
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="body"),
        # Layout(name="footer"),
    )

    # Body split into left (overview) and right (financials)
    layout["body"].split_row(
        Layout(name="left"),
        Layout(name="right"),
    )

    # Left side: Overview + Market Info
    layout["left"].split_column(
        Layout(name="overview"),
        Layout(name="market"),
    )

    # Right side: Performance + Fundamentals + Analyst Data
    layout["right"].split_column(
        Layout(name="performance"),
        Layout(name="fundamentals"),
        Layout(name="analyst"),
    )

    # --- Header ---
    header_text = Text(f"📈 {data['shortName']} ({data['symbol']})", style="bold cyan")
    layout["header"].update(Panel(header_text, style="bold blue", expand=True))

    # --- Overview Panel ---
    overview = Table.grid(padding=1)
    overview.add_column(justify="right", style="bold")
    overview.add_column(justify="left")
    overview.add_row("Industry:", data.get("industry", "-"))
    overview.add_row("Sector:", data.get("sector", "-"))
    overview.add_row("Beta:", data.get("beta", "-"))
    overview.add_row("Market Cap:", data.get("marketCap", "-"))
    layout["overview"].update(
        Panel(overview, title="Company Overview", box=box.ROUNDED)
    )

    # --- Market Info Panel ---
    market = Table.grid(padding=1)
    market.add_column("Metric", justify="right", style="bold")
    market.add_column("Value", justify="left")
    market.add_row("Previous Close:", data.get("previousClose", "-"))
    market.add_row("Open:", data.get("open", "-"))
    market.add_row("52W Low:", data.get("fiftyTwoWeekLow", "-"))
    market.add_row("52W High:", data.get("fiftyTwoWeekHigh", "-"))
    market.add_row("Volume:", data.get("volume", "-"))
    market.add_row("Avg Volume:", data.get("averageVolume", "-"))
    layout["market"].update(Panel(market, title="Market Data", box=box.ROUNDED, expand=True))

    # --- Performance Panel ---
    performance = Table.grid(padding=1)
    performance.add_column("Metric", justify="right", style="bold")
    performance.add_column("Value", justify="left")
    performance.add_row("Trailing P/E:", data.get("trailingPE", "-"))
    performance.add_row("EPS (TTM):", data.get("trailingEps", "-"))
    performance.add_row("Profit Margins:", data.get("profitMargins", "-"))
    performance.add_row("ROE:", data.get("returnOnEquity", "-"))
    layout["performance"].update(
        Panel(performance, title="Performance", box=box.ROUNDED, expand=True)
    )

    # --- Fundamentals Panel ---
    fundamentals = Table.grid(padding=1)
    fundamentals.add_column("Metric", justify="right", style="bold")
    fundamentals.add_column("Value", justify="left")
    fundamentals.add_row("Total Revenue:", data.get("totalRevenue", "-"))
    fundamentals.add_row("Gross Profits:", data.get("grossProfits", "-"))
    fundamentals.add_row("Debt/Equity:", data.get("debtToEquity", "-"))
    fundamentals.add_row("Price/Book:", data.get("priceToBook", "-"))
    fundamentals.add_row(
        "Price/Sales (TTM):", data.get("priceToSalesTrailing12Months", "-")
    )
    layout["fundamentals"].update(
        Panel(fundamentals, title="Fundamentals", box=box.ROUNDED, expand=True)
    )

    # --- Analyst & Dividend Info ---
    analyst = Table.grid(padding=1)
    analyst.add_column("Metric", justify="right", style="bold")
    analyst.add_column("Value", justify="left")
    analyst.add_row("Dividend Rate:", data.get("dividendRate", "-"))
    analyst.add_row("Dividend Yield:", data.get("dividendYield", "-"))
    analyst.add_row("Payout Ratio:", data.get("payoutRatio", "-"))
    analyst.add_row("Ex-Dividend Date:", data.get("exDividendDate", "-"))
    analyst.add_row("Target Median Price:", data.get("targetMedianPrice", "-"))
    analyst.add_row("Avg Analyst Rating:", data.get("averageAnalystRating", "-"))
    analyst.add_row(
        "Institutional Holding %:", data.get("heldPercentInstitutions", "-")
    )
    layout["analyst"].update(
        Panel(analyst, title="Analyst & Dividend Data", box=box.ROUNDED, expand=True)
    )

    # --- Footer ---
    # layout["footer"].update(
    #     Panel(
    #         Text("test", style="dim italic"),
    #         style="bold black on white",
    #     )
    # )

    return console.print(layout)


def stock_lookup_output(data):
    """output for stock lookup"""
    table = Table(box=box.SIMPLE_HEAVY)
    table.add_column("Symbol")
    table.add_column("Exchange")
    table.add_column("Shortname")
    table.add_column("Market price")
    table.add_column("Industry")
    table.add_column("Type")
    for row in data.itertuples():
        table.add_row(
            str(row.Index),
            str(row.exchange),
            str(row.shortName),
            str(round(row.regularMarketPrice, 2)),
            str(row.industryName),
            str(row.quoteType),
        )
    out = StringIO()
    print(table, file=out)
    print(out.getvalue())


def ticker_traded(row):
    """show the ticker added"""
    table = Table(box=box.SIMPLE_HEAVY)
    table.add_column("Symbol")
    table.add_column("Cost")
    table.add_column("shares")
    table.add_column("type")
    table.add_column("Date")
    table.add_row(
            row["symbol"],
            str(row["cost"]),
            str(row["shares"]),
            row["type"],
            str(row["date_traded"]),
        )
    out = StringIO()
    print(table, file=out)
    print(out.getvalue())
    print("Trade Added!")


def trade_deleted(data):
    """show the ticker added"""
    table = Table(box=box.SIMPLE_HEAVY)
    table.add_column("Symbol")
    table.add_column("Cost")
    table.add_column("shares")
    table.add_column("type")
    table.add_column("Date")
    for row in data.values():
        table.add_row(
            row["symbol"],
            row["cost"],
            row["shares"],
            row["type"],
            datetime.strftime(row["date"]),
        )
    out = StringIO()
    print(table, file=out)
    print(out.getvalue())
    print("Trade DELETED !")


def ticker_show(data: pd.DataFrame):
    """show the ticker added"""
    table = Table(box=box.SIMPLE_HEAVY)
    table.add_column("Symbol")
    table.add_column("Cost")
    table.add_column("shares")
    table.add_column("type")
    table.add_column("Date")
    for index, row in data.iterrows():
        table.add_row(
                row["symbol"],
                str(row["cost"]),
                str(row["shares"]),
                row["type"],
                datetime.strftime(row["date_traded"], "%d/%m/%Y"),
            )
    out = StringIO()
    print(table, file=out)
    print(out.getvalue())
