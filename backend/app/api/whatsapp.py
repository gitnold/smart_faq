from fastapi import APIRouter, Request, HTTPException, Query

from app.core.parser import classify_query
from app.core.responses import get_response
from app.services.whatsapp import send_message, verify_token

whatsapp_router = APIRouter()


@whatsapp_router.get("/webhook")
async def verify_webhook(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_token: str = Query(None, alias="hub.token"),
    hub_challenge: str = Query(None, alias="hub.challenge"),
):
    if hub_mode == "subscribe" and verify_token(hub_token):
        return int(hub_challenge)
    raise HTTPException(status_code=403, detail="Verification failed")


@whatsapp_router.post("/webhook")
async def handle_message(request: Request):
    body = await request.json()
    entry = body.get("entry", [])
    for ent in entry:
        changes = ent.get("changes", [])
        for change in changes:
            value = change.get("value", {})
            messages = value.get("messages", [])
            for msg in messages:
                if msg.get("type") == "text":
                    from_number = msg.get("from", "")
                    text = msg.get("text", {}).get("body", "")
                    category = classify_query(text)
                    response = get_response(category) if category else get_response("general")
                    if response:
                        send_message(from_number, response)
    return {"status": "ok"}
