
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

#  تابع کمکی جدول صفحه 7
def show_table(title, columns, rows):
    """columns = ["ID", "Title"], rows = [[1, "Python"], ...] (numbers are converted to str)"""
    #اضافه کردن ستونها
    table = Table(title=title, box=box.ROUNDED, header_style="bold magenta")
    for column in columns:
        table.add_column(column)
        #اضافه کردن سطر ها(یا ردیفها)
    for row in rows:
        table.add_row(*[str(cell) for cell in row]) # str() avoids a common rich error
        console.print(table)
    Console.print(table)
    #منو برنامه (از صفحه 4)
def show_menu():
    console.print("\n[bold yellow]---MENU---[/bold yellow]")
    console.print("1) Add doctor ")                               #افزودن پزشک عمومی یا متخصص(نوع،ساعت کار،تخصص)
    console.print("2) Register patient ")                          #ثبت بیمار با شناسه یکتا و تلفن
    console.print("3) Show doctors ")                              #جدول پزشکان:شناسه ، نام،نوع،تخصص ، ساعت کار ،ویزیت
    console.print("4) Book appointment ")                          #نوبت برای پزشک، بیمار ،تاریخ و ساعت ؛ فقط در بازه کاری و روی بازه آزاد
    console.print("5) Cancel appointment ")                        # وآزاد شدن بازهcancelledلغو نوبت با شناسه؛وضعیت 
    console.print("6) Doctor schedule ")                           #جدول برنامه یک پزشک در یک روز :هر بازه آزاد (سبز)یا رزرو (با نام بیمار)
    console.print("7) Patient history ")                           #جدول نوبت های یک بیمار و جمع هزینه های ویزیت های انجام شده
    console.print("8) Chart ")                                     #نمودار تعداد نوبت های هر پزشک
    console.print("9) Exit ")                                      #ذخیره و خروج
 # تابع ورودی گرفتن از کاربر (از جزوه صفحه 7)
    # کاربر نمیتواند ورودی اشتباه واردکندprompt با تابع 
def get_text(prompt_text):                                          # با کمک هوش مصنوعی
    return Prompt.ask(prompt_text)
def get_int(prompt_text):
    return IntPrompt(prompt_text)