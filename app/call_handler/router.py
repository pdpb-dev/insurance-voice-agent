from fastapi import APIRouter, Request, Form
from fastapi.responses import PlainTextResponse
from app.call_handler.handlers import handle_call
from app.config import settings
from urllib.parse import urljoin

call_router = APIRouter()


@call_router.api_route("/voice", methods=["POST"], tags=["audio-bot"])
async def voice_call(request: Request) -> PlainTextResponse:
    """
    form = await request.form()
    speech_result = form.get("SpeechResult")
     
    if not speech_result:
        # First POST from Twilio - return greeting and Gather
        audio_url = urljoin(settings.BASE_URL, "static/tts/greeting.mp3")
        twiml = f
        <Response>
            <Gather input="speech" action="{settings.BASE_URL}voice-bot/voice" method="POST">
                <Play>{audio_url}</Play>
            </Gather>
        </Response>
        
        return PlainTextResponse(content=twiml.strip(), media_type="text/xml")

    else:
    """
        # Second POST - user response (speech)
    return await handle_call(request)
