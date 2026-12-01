

def show_table(title, columns, rows):
    """columns = ["ID", "Title"], rows = [[1, "Python"], ...] (numbers are converted to str)"""
    table = Table(title=title, box=box.ROUNDED, header_style="bold magenta")
    for column in columns:
        table.add_column(column)
    for row in rows:
        table.add_row(*[str(cell) for cell in row]) # str() avoids a common rich error
        console.print(table)