from fastapi import APIRouter

router = APIRouter()

@router.post("/payments")
async def get_payments(request: dict):
    return {"message": "Payments created successfully"}


@router.get("payments-summary")
async def get_payments_summary():
    return {"message": "Payments summary retrieved successfully"}
