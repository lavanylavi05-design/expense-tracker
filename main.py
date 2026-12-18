from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

expenses = []

@app.get("/")
def home():
    return {"message": "Expense Tracker Started!"}

@app.post("/add-expense")
def add_expense(amount: int, reason: str):
    expenses.append({"amount": amount, "reason": reason})
    return {"message": "Expense Added!", "expenses": expenses}

@app.get("/expenses")
def get_expenses():
    return {"expenses": expenses}

@app.get("/total")
def get_total():
    total = 0
    for e in expenses:
        total += e["amount"]
    return {"total_expense": total}

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Expense(BaseModel):
    amount: float
    reason: str

expenses = []

@app.get("/")
def home():
    return {"message": "Expense Tracker API is running"}

@app.post("/add")
def add_expense(expense: Expense):
    expenses.append(expense)
    return {"message": "Expense added", "expense": expense}

@app.get("/expenses")
def get_expenses():
    return {"expenses": expenses}

@app.get("/total")
def get_total():
    total = 0
    for e in expenses:
        if isinstance(e, dict):
            total += e.get("amount", 0)
        else:
            total += e.amount
    return {"total_expense": total}

@app.delete("/delete/{index}")
def delete_expense(index: int):
    if 0 <= index < len(expenses):
        deleted = expenses.pop(index)
        return {"message": "Deleted", "deleted": deleted}
    return {"message": "Not found"}

@app.delete("/clear")
def clear_all():
    expenses.clear()
    return {"message": "All cleared"}

@app.get("/app")
def serve_app():
    return FileResponse("index.html")

@app.post("/add-expense")
def add_expense_alias(amount: int, reason: str):
    expenses.append({"amount": amount, "reason": reason})
    return {"message": "Expense added"}