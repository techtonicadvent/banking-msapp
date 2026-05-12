from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class NotificationRequest(BaseModel):
    message: str


@app.post("/notify")
async def notify(req: NotificationRequest):

    print("NOTIFICATION")
    print(req.message)

    return {
        "message": "Notification sent"
    }