from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db  
from helpers.utils import get_current_user
from models.app import Transaction
from models.auth import User
from permissions import has_permission
from schemas.app import TransactionCreate, TransactionSchema

transaction_router = APIRouter(prefix="/transactions", tags=["transactions"])

@transaction_router.post("/", response_model=TransactionSchema, status_code=status.HTTP_201_CREATED)
async def create_transaction(transaction_in: TransactionCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not autorized")
    transaction = Transaction(
        type=transaction_in.type,
        amount=transaction_in.amount,
        description=transaction_in.description,
        user_id = user.id
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction

@transaction_router.get("/balance", status_code=status.HTTP_200_OK, dependencies=[Depends(has_permission("read_transactions"))])
def get_balance(db: Session = Depends(get_db)):
    income = db.query(Transaction).filter(Transaction.type == "Income").all()
    expense = db.query(Transaction).filter(Transaction.type == "Expence").all()
    
    total_income = sum(item.amount for item in income)
    total_expense = sum(item.amount for item in expense)
    balance = total_income - total_expense
    
    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance
    }



@transaction_router.get("/", response_model=List[TransactionSchema],dependencies=[Depends(has_permission("read_transactions"))])
async def list_transactions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    transactions = db.query(Transaction).offset(skip).limit(limit).all()
    return transactions

@transaction_router.get("/{transaction_id}", response_model=TransactionSchema, dependencies=[Depends(has_permission("read_transactions"))])
async def get_transaction(transaction_id: int, db: Session = Depends(get_db)):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction

@transaction_router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(has_permission("delete_transactions"))])
async def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    db.delete(transaction)
    db.commit()
    return

@transaction_router.put("/{transaction_id}", response_model=TransactionSchema, dependencies=[Depends(has_permission("update_transactions"))], )
async def update_transaction(transaction_id: int, transaction_in: TransactionCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    transaction.type = transaction_in.type
    transaction.amount = transaction_in.amount
    transaction.description = transaction_in.description
    transaction.user_id = user.id

    db.commit()
    db.refresh(transaction)
    return transaction


