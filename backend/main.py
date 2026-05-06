from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import CredoLoan, CreateLoanRequest, StatusUpdateRequest

app = FastAPI(title="Credo API")

# Allow the React frontend to communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

loans_db: list[CredoLoan] = []

@app.get("/api/loans", response_model=list[CredoLoan])
def get_loans():
    return loans_db

@app.post("/api/loans", response_model=CredoLoan, status_code=201)
def create_loan(loan_request: CreateLoanRequest):
    new_loan = CredoLoan(**loan_request.dict())
    loans_db.append(new_loan)
    return new_loan

@app.patch("/api/loans/{loan_id}/status", response_model=CredoLoan)
def update_loan_status(loan_id: str, update: StatusUpdateRequest):
    for loan in loans_db:
        if loan.id == loan_id:
            loan.status = update.status
            return loan
    raise HTTPException(status_code=404, detail="Application not found")