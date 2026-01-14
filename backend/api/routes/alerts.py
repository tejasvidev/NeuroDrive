from fastapi import APIRouter
from backend.emergency.call import trigger_call
from backend.emergency.sms import send_sms

router = APIRouter()

@router.get("/emergency")
def send_alert():
    trigger_call()
    send_sms("Driver may be unconscious. Please check immediately!")
    return {"status": "alert_sent"}
