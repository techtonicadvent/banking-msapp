from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

accounts = {
    "A": 10000,
    "B": 5000
}


class TransactionRequest(BaseModel):
    account: str
    amount: int


@app.get("/balance/{account}")
async def get_balance(account: str):

    if account not in accounts:
        raise HTTPException(status_code=404, detail="Account not found")

    return {
        "account": account,
        "balance": accounts[account]
    }


@app.post("/debit")
async def debit(req: TransactionRequest):

    if req.account not in accounts:
        raise HTTPException(status_code=404, detail="Account not found")

    if accounts[req.account] < req.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    accounts[req.account] -= req.amount

    return {
        "message": f"Debited {req.amount} from {req.account}",
        "balance": accounts[req.account]
    }


@app.post("/credit")
async def credit(req: TransactionRequest):

    if req.account not in accounts:
        raise HTTPException(status_code=404, detail="Account not found")

    accounts[req.account] += req.amount

    return {
        "message": f"Credited {req.amount} to {req.account}",
        "balance": accounts[req.account]
    }