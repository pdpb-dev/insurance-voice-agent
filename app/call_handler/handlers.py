from fastapi import Request
from fastapi.responses import Response
from app.core.session import session_store
from app.core.user_prompt_flow import UserPrompts
from app.core import stt
from app.core.telephony import twiml_response
import logging

logger = logging.getLogger("insurance_bot")
async def handle_call(request: Request) -> Response:
    form = await request.form()

    call_sid = form.get("CallSid")
    speech_result = form.get("SpeechResult")
    recording_url = form.get("RecordingUrl")
    logger.debug("call_sid {}",call_sid)
    logger.debug("speech_result {}",speech_result)
    if not call_sid:
        return twiml_response("Sorry, something went wrong. Please try again later.")

    # Determine user input
    user_input = None
    if speech_result:
        user_input = speech_result.strip()
    elif recording_url:
        user_input = await stt.SpeechToText.transcribe(recording_url)

    # initialize the session and greet the user
    """
    if user_input is None:
        session = session_store.get(call_sid)
    else:
        session_store.update(call_sid, user_input)
    """
    prompt_handler = UserPrompts()
    next_question = prompt_handler.get_user_input(call_sid,user_input)
    logger.debug("next_question {}",next_question)
    return twiml_response(next_question)
