from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text
from rich import box


def create_stock_layout(data):
    console = Console()
    layout = Layout()

    # Define top-level layout structure
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="body"),
        Layout(name="footer", size=3),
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
    layout["overview"].update(Panel(overview, title="Company Overview", box=box.ROUNDED))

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
    layout["market"].update(Panel(market, title="Market Data", box=box.ROUNDED))

    # --- Performance Panel ---
    performance = Table.grid(padding=1)
    performance.add_column("Metric", justify="right", style="bold")
    performance.add_column("Value", justify="left")
    performance.add_row("Trailing P/E:", data.get("trailingPE", "-"))
    performance.add_row("EPS (TTM):", data.get("trailingEps", "-"))
    performance.add_row("Profit Margins:", data.get("profitMargins", "-"))
    performance.add_row("ROE:", data.get("returnOnEquity", "-"))
    layout["performance"].update(Panel(performance, title="Performance", box=box.ROUNDED))

    # --- Fundamentals Panel ---
    fundamentals = Table.grid(padding=1)
    fundamentals.add_column("Metric", justify="right", style="bold")
    fundamentals.add_column("Value", justify="left")
    fundamentals.add_row("Total Revenue:", data.get("totalRevenue", "-"))
    fundamentals.add_row("Gross Profits:", data.get("grossProfits", "-"))
    fundamentals.add_row("Debt/Equity:", data.get("debtToEquity", "-"))
    fundamentals.add_row("Price/Book:", data.get("priceToBook", "-"))
    fundamentals.add_row("Price/Sales (TTM):", data.get("priceToSalesTrailing12Months", "-"))
    layout["fundamentals"].update(Panel(fundamentals, title="Fundamentals", box=box.ROUNDED))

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
    analyst.add_row("Institutional Holding %:", data.get("heldPercentInstitutions", "-"))
    layout["analyst"].update(Panel(analyst, title="Analyst & Dividend Data", box=box.ROUNDED))

    # --- Footer ---
    layout["footer"].update(
        Panel(
            Text("test", style="dim italic"),
            style="bold black on white",
        )
    )

    return console.print(layout)


# Example usage (mock data)
if __name__ == "__main__":
    # mock_data = {
    #     "symbol": "AAPL",
    #     "shortName": "Apple Inc.",
    #     "industry": "Consumer Electronics",
    #     "sector": "Technology",
    #     "beta": 1.2,
    #     "marketCap": "2.8T",
    #     "previousClose": 174.5,
    #     "open": 175.2,
    #     "fiftyTwoWeekLow": 148.5,
    #     "fiftyTwoWeekHigh": 198.2,
    #     "volume": 51234000,
    #     "averageVolume": 58000000,
    #     "trailingPE": 28.5,
    #     "trailingEps": 6.12,
    #     "profitMargins": "24%",
    #     "returnOnEquity": "146%",
    #     "totalRevenue": "$385B",
    #     "grossProfits": "$170B",
    #     "debtToEquity": 1.5,
    #     "priceToBook": 35.2,
    #     "priceToSalesTrailing12Months": 7.3,
    #     "dividendRate": 0.96,
    #     "dividendYield": "0.55%",
    #     "payoutRatio": "15%",
    #     "exDividendDate": "2024-11-09",
    #     "targetMedianPrice": 200,
    #     "averageAnalystRating": "1.8 (Buy)",
    #     "heldPercentInstitutions": "62%",
    # }

    create_stock_layout()
