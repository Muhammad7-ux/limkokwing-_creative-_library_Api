"""
Limkokwing Library Management API
PROG315 - Object-Oriented Programming 2
Assignment: Basic API structure with open-software

HOW TO RUN:
  1. Open terminal in VS Code  (View > Terminal)
  2. pip install fastapi uvicorn
  3. uvicorn main:app --reload
  4. Open browser: http://127.0.0.1:8000/docs
"""

import asyncio
from datetime import date, timedelta
from typing import Optional, List, Dict   # FIX: works on ALL Python versions

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI(
    title="Limkokwing Library API",
    description="A simple library management system for PROG315 Assignment",
    version="1.0.0"
)

# ── In-memory data store ──────────────────────────────────────────────────────
books_db: Dict[str, dict] = {
    "b001": {"id":"b001","title":"Clean Code","author":"Robert Martin","category":"Programming","available":True},
    "b002": {"id":"b002","title":"Python Crash Course","author":"Eric Matthes","category":"Programming","available":True},
    "b003": {"id":"b003","title":"The Great Gatsby","author":"F. Scott Fitzgerald","category":"Fiction","available":True},
    "b004": {"id":"b004","title":"Introduction to AI","author":"Stuart Russell","category":"Technology","available":True},
    "b005": {"id":"b005","title":"Digital Marketing","author":"Ryan Deiss","category":"Business","available":False},
}

borrowings_db: Dict[str, dict] = {
    "b005": {
        "user_id": "u099", "book_id": "b005",
        "borrow_date": str(date.today() - timedelta(days=20)),
        "due_date": str(date.today() - timedelta(days=6)),
        "returned": False
    }
}

FINE_PER_DAY: float = 1.00

# ── Pydantic models ───────────────────────────────────────────────────────────
class BorrowRequest(BaseModel):
    user_id: str
    book_id: str

class ReturnRequest(BaseModel):
    user_id: str
    book_id: str

class BookResponse(BaseModel):
    id: str
    title: str
    author: str
    category: str
    available: bool

# ── Helper ────────────────────────────────────────────────────────────────────
def calculate_fine(due_date_str: str) -> float:
    due = date.fromisoformat(due_date_str)
    today = date.today()
    return round((today - due).days * FINE_PER_DAY, 2) if today > due else 0.0

# ── ENDPOINT 1: GET /books ────────────────────────────────────────────────────
@app.get("/books", response_model=List[BookResponse], tags=["Books"])
async def search_books(
    title: Optional[str] = Query(None),
    author: Optional[str] = Query(None),
    category: Optional[str] = Query(None)
) -> List[dict]:
    await asyncio.sleep(0)
    results = list(books_db.values())
    if title:    results = [b for b in results if title.lower() in b["title"].lower()]
    if author:   results = [b for b in results if author.lower() in b["author"].lower()]
    if category: results = [b for b in results if category.lower() in b["category"].lower()]
    return results

# ── ENDPOINT 2: POST /borrow ──────────────────────────────────────────────────
@app.post("/borrow", tags=["Borrowing"])
async def borrow_book(request: BorrowRequest) -> dict:
    await asyncio.sleep(0)
    book = books_db.get(request.book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if not book["available"]:
        raise HTTPException(status_code=400, detail="Book is currently not available")
    for record in borrowings_db.values():
        if record["user_id"] == request.user_id and not record["returned"]:
            raise HTTPException(status_code=400, detail="Return your current book first.")
    borrow_date = date.today()
    due_date = borrow_date + timedelta(days=14)
    books_db[request.book_id]["available"] = False
    borrowings_db[request.book_id] = {
        "user_id": request.user_id, "book_id": request.book_id,
        "borrow_date": str(borrow_date), "due_date": str(due_date), "returned": False
    }
    return {"message": "Book borrowed successfully", "book_title": book["title"],
            "user_id": request.user_id, "borrow_date": str(borrow_date), "due_date": str(due_date)}

# ── ENDPOINT 3: POST /return ──────────────────────────────────────────────────
@app.post("/return", tags=["Borrowing"])
async def return_book(request: ReturnRequest) -> dict:
    await asyncio.sleep(0)
    record = borrowings_db.get(request.book_id)
    if not record:
        raise HTTPException(status_code=404, detail="No borrowing record found")
    if record["user_id"] != request.user_id:
        raise HTTPException(status_code=403, detail="This book was not borrowed by this user")
    if record["returned"]:
        raise HTTPException(status_code=400, detail="Book already returned")
    fine = calculate_fine(record["due_date"])
    books_db[request.book_id]["available"] = True
    borrowings_db[request.book_id]["returned"] = True
    return {"message": "Book returned successfully", "book_id": request.book_id,
            "user_id": request.user_id, "fine_due": "$" + str(fine),
            "note": "No fine!" if fine == 0.0 else "Please pay fine at the library counter."}

# ── ENDPOINT 4: GET /overdue ──────────────────────────────────────────────────
@app.get("/overdue", tags=["Admin"])
async def get_overdue_books(user_id: Optional[str] = Query(None)) -> dict:
    await asyncio.sleep(0)
    overdue_list = []
    for record in borrowings_db.values():
        if record["returned"]:
            continue
        fine = calculate_fine(record["due_date"])
        if fine > 0 and (user_id is None or record["user_id"] == user_id):
            overdue_list.append({
                "user_id": record["user_id"], "book_id": record["book_id"],
                "book_title": books_db[record["book_id"]]["title"],
                "due_date": record["due_date"],
                "days_late": (date.today() - date.fromisoformat(record["due_date"])).days,
                "fine": "$" + str(fine)
            })
    return {"total_overdue": len(overdue_list), "records": overdue_list}

# ── Async demo ────────────────────────────────────────────────────────────────
async def simulate_user(user_id: str, book_id: str) -> None:
    await asyncio.sleep(0.1)
    book = books_db.get(book_id)
    if book and book["available"]:
        books_db[book_id]["available"] = False
        print(f"[{user_id}] SUCCESS — borrowed '{book['title']}'")
    else:
        print(f"[{user_id}] FAILED  — book {book_id} not available")

async def main() -> None:
    print("\n===== ASYNC CONCURRENT BORROW SIMULATION =====\n")
    await asyncio.gather(
        simulate_user("u001", "b001"),
        simulate_user("u002", "b001"),
        simulate_user("u003", "b002"),
        simulate_user("u004", "b003"),
    )
    print("\n===== SIMULATION COMPLETE =====\n")

if __name__ == "__main__":
    asyncio.run(main())
