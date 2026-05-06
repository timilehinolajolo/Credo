from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime
import uuid

LoanStatus = Literal['PENDING', 'APPROVED', 'REJECTED']

class CreateLoanRequest(BaseModel):
    borrowerName: str
    amount: float
    purpose: str
    durationMonths: int

class CredoLoan(CreateLoanRequest):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    status: LoanStatus = 'PENDING'
    createdAt: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")

class StatusUpdateRequest(BaseModel):
    status: LoanStatus