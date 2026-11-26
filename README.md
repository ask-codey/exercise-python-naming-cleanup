# Exercise: Clean Up the Bakery's Names (Python)

Exercise code for the lesson **Exercise: Clean Up the Bakery's Names (Python)** in the Python Standards: Naming Conventions course on [ask-codey.com](https://www.ask-codey.com).

Maple Street Bakery's order program works: run it and it prints the right totals. But three developers wrote it, each with their own habits, and its names break PEP 8 all over the place. Your job is to rename every one of them the way PEP 8 says, without changing what the program does. You're done when Ruff, with its N naming rules on, finds nothing, and every test passes.

## What's here

- `orders.py`: the orders: the sales tax rate, an order line, the stock check and the order itself. For you to finish: every name in it needs renaming.
- `OrderRepository.py`: keeps the saved orders and finds a customer's orders. For you to finish: the names inside it, and the file's own name.
- `main.py`: runs one morning's orders and prints what happened. Ready to use, except that it has to use the new names too.
- `tests/`: three test files. `test_orders.py` and `test_order_repository.py` reach your code by the names PEP 8 gives it; `test_names.py` runs Ruff and runs `main.py`. You don't need to change them.
- `pyproject.toml`: turns on Ruff's N rules, the PEP 8 naming checks. Ready to use.
- `requirements.txt`: the two packages the tests need, pytest and Ruff, at exact versions. Ready to use.
- `pytest.ini`: tells pytest where the tests are. Ready to use.
- `.gitignore`: tells Git to leave out the virtual environment and the files Python, pytest and Ruff make as they run. Ready to use.

## Before you start

The tests need pytest and Ruff, and they go in a virtual environment: a private set of packages for this folder only. In VS Code's terminal, in this folder, run these three commands.

On Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

On a Mac (zsh):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

- The first command makes the virtual environment, in a folder named `.venv`.
- The second turns it on for this terminal: the prompt starts with `(.venv)` from then on, and on a Mac plain `python` works too.
- The third installs the packages `requirements.txt` lists into it: pytest and Ruff.

If PowerShell answers that running scripts is disabled on this system, run this once, then run the second command again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Each new terminal starts with the virtual environment off. If the prompt doesn't start with `(.venv)`, run the second command again.

## Run it

```bash
python main.py
```

It prints three lines, and it should print the same three when you're done:

```text
Maya's order: $21.06, paid: True
Jordan's order: $8.10, paid: False
Can't take that order: Only 5 Cranberry scone left
```

## Check your work

Run the naming check:

```bash
ruff check
```

At first it finds 25 problems, one line each, such as ``orders.py:16:7: N801 Class name `order_line` should use CapWords convention``. Each line gives the file, the line and column, the rule's code, the name and what PEP 8 expects.

Then run the tests:

```bash
pytest
```

At first 14 of the 15 tests fail: that is expected. Each test reaches your code by its PEP 8 name, so it turns green once you've renamed that name. A failing test says which one, for example *orders.py has no OrderLine yet. Rename the class order_line to OrderLine.* The last test, which runs `main.py`, passes from the start: it's there to tell you if a rename breaks the program.

## The names to fix

Every name below is in the wrong style. The words stay the same; write them the way PEP 8 writes that kind of name. One is worked for you: `salesTaxRate` is a constant at the top of a module, with the words *sales tax rate*, so it becomes `SALES_TAX_RATE`.

In `orders.py`:

| Now | What it is | Its words |
|---|---|---|
| `salesTaxRate` | A constant at the top of the module | sales tax rate |
| `out_of_stock` | An exception class, and it is an error | out of stock |
| `order_line` | A class | order line |
| `Product`, `Quantity`, `unitPrice` | `order_line`'s parameters, and the instance variables `self.Product`, `self.Quantity`, `self.unitPrice` | product, quantity, unit price |
| `LineTotal` | A method | line total |
| `this` | `LineTotal`'s first parameter | (a method's first parameter has one standard name) |
| `CheckStock` | A function | check stock |
| `Line`, `inStock` | `CheckStock`'s parameters | line, in stock |
| `RoundMoney`, `Amount` | A function only this file uses, and its parameter | round money (internal), amount |
| `Customer` | `Order`'s parameter, and the instance variable `self.Customer` | customer |
| `self.Lines` | An instance variable | lines |
| `self.Paid` | An instance variable that's true or false | is paid |
| `AddLine`, `Line` | A method, and its parameter | add line, line |
| `MarkPaid`, `CalculateTotal` | Methods | mark paid, calculate total |
| `Subtotal`, `Line` | Variables inside `CalculateTotal` | subtotal, line |

In `OrderRepository.py`:

| Now | What it is | Its words |
|---|---|---|
| `OrderRepository.py` | The file: a module's name | order repository |
| `orderRepository` | A class | order repository |
| `self.SavedOrders` | An instance variable | saved orders |
| `Save`, `newOrder` | A method, and its parameter | save, new order |
| `FindByCustomer`, `customerName` | A method, and its parameter | find by customer, customer name |
| `Order` | The variable inside `FindByCustomer`'s list | order |

`Order`, the class in `orders.py`, is already right: leave it as it is.

## The rules

- Rename only: don't change what any line does. `main.py` must still print the same three lines.
- Every name in the two tables gets renamed, and its new name is the one PEP 8 gives its words.
- `main.py` uses the new names too.
- Don't change the tests, `pyproject.toml` or `requirements.txt`.

## Tips

- **Use Rename, not retyping.** Put the cursor on a name and press **F2** in VS Code: it renames the name and every place that uses it, in every file, at once.
- **Rename the file in VS Code's Explorer** (right-click it, **Rename**), then change its name by hand in `main.py`'s `import` line and everywhere `main.py` uses it.
- **Work through Ruff's list from the top.** Rerun `ruff check` after a few renames: the list gets shorter.
- **Some names Ruff can't judge.** Ruff doesn't know `salesTaxRate` is a constant, that `RoundMoney` is only for this file, or what an instance variable should be called. The tables and the tests cover those.
- **Run `python main.py` often,** so a rename that breaks something is never far from where you're working.

## Hand it in

When it works, push your solution to a public repo of your own on GitHub, then paste that repo's address into **Submit your exercise** on the lesson page at [ask-codey.com](https://www.ask-codey.com). That's what completes the lesson. The lesson page shows the Git commands, step by step.
