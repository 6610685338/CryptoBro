import typer
import click
from click import UsageError

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box

from api import CoinGeckoClient
from commands.help import help_command
from commands.price import price_feature
from commands.trending import trending_feature
from commands.compare import compare_feature
from commands.global_market import global_feature
from tabulate import tabulate

app = typer.Typer(help="CoinCLI — Cryptocurrency Data via CoinGecko API",add_help_option=False)

console = Console()

def display_error_message(title: str, message: str, style: str = "red"):
    """Helper to display styled messages in a Panel."""
    text = Text.from_markup(message, justify="center")
    
    panel = Panel(
        text,
        title=f"[bold {style}]{title}[/bold {style}]",
        title_align="left",
        border_style=style,
        box=box.ROUNDED,
        padding=(1, 2),
        expand=False 
    )
    console.print(panel)

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """
    Main callback that runs before commands.
    """
    if ctx.invoked_subcommand is None:
        display_error_message("Missing Command", "No command. Use [bold cyan]help[/bold cyan] to view existing commands.")


@app.command()
def help():
    help_command()


@app.command()
def list(
    limit: int = typer.Option(50, help="Number of coins to list", hidden=True),
    vs_currency: str = typer.Option("usd", help="Fiat currency to use", hidden=True),
):
    """List top cryptocurrencies by market cap."""

    typer.echo("List top cryptocurrencies by market cap.")
    client = CoinGeckoClient(vs_currency=vs_currency)
    try:
        coins = client.top_coins(per_page=limit)
    except Exception as e:
        typer.echo(f"Error: {e}")
        raise typer.Exit(code=1)

    rows = [
        [
            c.get("id"),
            c.get("name"),
            c.get("symbol"),
            c.get("market_cap_rank"),
            c.get("market_cap"),
        ]
        for c in coins
    ]
    headers = ["ID", "Name", "Symbol", "Rank", f"Market Cap ({vs_currency})"]

    typer.echo(tabulate(rows, headers=headers, tablefmt="fancy_grid"))


@app.command()
def price(coin_id: str, vs_currency: str = typer.Option("usd", hidden=True)):
    price_feature(coin_id, vs_currency)

@app.command()
def trending(vs_currency: str = typer.Option("usd", hidden=True)):
    trending_feature(vs_currency)

@app.command()
def compare(coin1: str, coin2: str, vs_currency: str = typer.Option("usd", hidden=True)):
    compare_feature([coin1, coin2], vs_currency)

@app.command(name="global")
def global_market(vs_currency: str = typer.Option("usd", hidden=True)):
    global_feature(vs_currency)

COMMAND_INFO = {
    "list": {
        "desc": "List top cryptocurrencies by market cap.",
        "usage": "list [OPTIONS]"
    },
    "price": {
        "desc": "Show price & market data for a specific coin.",
        "usage": "price [COIN_ID]"
    },
    "trending": {
        "desc": "Show trending cryptocurrencies.",
        "usage": "trending"
    },
    "compare": {
        "desc": "Compare two coins by price & market cap.",
        "usage": "compare [COIN1] [COIN2]"
    },
    "global": {
        "desc": "Show global cryptocurrency market data.",
        "usage": "global"
    },
    "help": {
        "desc": "View this help message.",
        "usage": "help"
    }
}

if __name__ == "__main__":
    try:
        # standalone_mode=False prevents Typer from auto-printing its own error messages
        app(standalone_mode=False)
        
    except click.exceptions.UsageError as e:
        failed_command = e.ctx.info_name if e.ctx else None
        
        if failed_command in COMMAND_INFO:
            # Right command but missing arguments
            usage_hint = COMMAND_INFO[failed_command]["usage"]
            msg = f"Invalid Syntax for [bold cyan]{failed_command}[/bold cyan].\n\nCorrect Usage: [bold green]{usage_hint}[/bold green]"
            display_error_message("Incorrect Syntax", msg, style="yellow")
            
        else:
            # invalid command
            display_error_message(
                "Invalid Command", 
                "Command not found.\nUse [bold cyan]help[/bold cyan] to view existing commands."
            )
            
    except SystemExit as e:
        # Clean exit (exit code 0) usually happens after --help, but we disabled default help
        if e.code != 0:
            display_error_message("Error", "An unexpected error occurred.")