
# pip install rich
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from rich.prompt import Prompt, Confirm, IntPrompt, FloatPrompt
from rich import print
console = Console()

# ---- banner (replaces the old ASCII art) ----             # (7بنر برنامه (از جزوه صفحه 
def showbanner():
    console.print(Panel.fit("[bold cyan]CLINIC[/bold cyan]\n[dim]Final Project - Grop -B- [/dim]",
    border_style="cyan", box=box.DOUBLE, padding=(1, 6)))

# ---- colored messages ----                  # چاپ پیام رنگی(از جزوه صفحه 7) 
def printSuccess(messages):
    console.print(f"[bold green]Success:[/bold green] book added.")
def printWarning(messages):
    console.print("[yellow]Warning:[/yellow] only 1 copy left.")
def printError():
    console.print("[bold red]Error:[/bold red] member not found.")


def show_table(title, columns, rows):
    """columns = ["ID", "Title"], rows = [[1, "Python"], ...] (numbers are converted to str)"""
    table = Table(title=title, box=box.ROUNDED, header_style="bold magenta")
    for column in columns:
        table.add_column(column)
    for row in rows:
        table.add_row(*[str(cell) for cell in row]) # str() avoids a common rich error
        console.print(table)