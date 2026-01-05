from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box

console = Console()

COMMAND_INFO = {
    "list": {
        "desc": "List top 50 cryptocurrencies by market cap.",
        "usage": "list"
    },
    "price": {
        "desc": "Show price & market data for a specific coin.",
        "usage": "price [COIN_ID]"
    },
    "trending": {
        "desc": "Show 15 trending cryptocurrencies.",
        "usage": "trending"
    },
    "compare": {
        "desc": "Compare two coins by price & market cap side-by-side.",
        "usage": "compare [COIN_ID1] [COIN_ID2]"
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

def help_command():
    
    table = Table(show_header=True, header_style="bold magenta", box=None, padding=(0, 2))
    table.add_column("Command", style="cyan bold")
    table.add_column("Usage", style="green") # New Column
    table.add_column("Description", style="white")

    # Sort keys so 'help' is not always last or random, or just use list order
    order = ["help", "list", "price", "trending", "compare", "global"]
    
    for cmd in order:
        info = COMMAND_INFO.get(cmd)
        table.add_row(cmd, info["usage"], info["desc"])

    panel = Panel(
        table, 
        title="[bold white]Commands[/bold white]", 
        title_align="left",
        border_style="grey50",
        box=box.ROUNDED
    )
    console.print(panel)
