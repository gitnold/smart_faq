from app.config import settings


def send_message(to: str, text: str) -> bool:
    if not settings.whatsapp_api_token or not settings.whatsapp_phone_number_id:
        print(f"[WhatsApp] Would send to {to}: {text[:60]}...")
        return True

    from twilio.rest import Client
    try:
        client = Client(settings.whatsapp_api_token, settings.whatsapp_phone_number_id)
        client.messages.create(
            body=text,
            from_=f"whatsapp:{settings.whatsapp_phone_number_id}",
            to=f"whatsapp:{to}",
        )
        return True
    except Exception as e:
        print(f"[WhatsApp] Error sending message: {e}")
        return False


def verify_token(token: str) -> bool:
    return token == settings.whatsapp_api_token
