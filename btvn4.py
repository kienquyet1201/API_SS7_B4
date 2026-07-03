from fastapi import FastAPI, HTTPException, status, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]

orders_dict = {order["id"]: order for order in orders_list}

class PaymentResponse(BaseModel):
    payment_status: str
    method: str

@app.exception_handler(Exception)
def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"message": "Đã xảy ra lỗi hệ thống, vui lòng thử lại sau."}
    )

@app.get("/orders/{order_id}/payment", response_model=PaymentResponse)
def get_order_payment(order_id: int):
    try:
        if order_id not in orders_dict:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Đơn hàng không tồn tại"
            )
        return orders_dict[order_id]
    except HTTPException:
        raise
    except Exception:
        raise Exception("System crash simulation")