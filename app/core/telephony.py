from fastapi.responses import Response
import os
from app.config import settings
from urllib.parse import urljoin

def twiml_response(audio_url: str) -> Response:
    """
    Returns a TwiML response that speaks the given text and records user's reply.
    """
    audio_file_path = f"static/tts/{audio_url}"
    audio_url = urljoin(settings.BASE_URL, audio_file_path)
    twiml = f"""
    <Response>
        <Gather input="speech" timeout="2" action="{settings.BASE_URL}voice-bot/voice" method="POST">
           <Play>{audio_url}</Play>
        </Gather>
    </Response>
    """
    return Response(content=twiml.strip(), media_type="application/xml")


def transfer_to_agent_message() -> str:
    """
    Message to say before escalating the call to a live agent.
    """
    return "Thank you. Please hold while we connect you to a live agent."
