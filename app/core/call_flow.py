import os
import json
from typing import Optional

from app.core.session import session_store
from app.core.telephony import transfer_to_agent_message
from app.core.ai_assistant import generate_question
from app.core import vector_store

# Constants
CONFIDENCE_THRESHOLD = 0.75  # Tune this as needed

# Load question flow once
def load_question_flow() -> list[dict]:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    questions_path = os.path.join(base_dir, "..", "data", "questions.json")
    with open(questions_path, "r") as f:
        return json.load(f)

QUESTION_FLOW = load_question_flow()


def get_current_step(call_sid: str) -> int:
    session = session_store.get(call_sid)
    return session.get("question-index", 0)


def get_scripted_question(step: int) -> Optional[str]:
    if step < len(QUESTION_FLOW):
        return QUESTION_FLOW[step]["audio-file-path"]
    return None


async def get_next_question(call_sid: str, user_response: Optional[str] = None) -> str:
    step = get_current_step(call_sid)

    if user_response:
        """
        matches = vector_store.search(user_response)
        

        if not matches or matches[0].score < CONFIDENCE_THRESHOLD:
            return await generate_question(user_response)
        """


    audio_path = get_scripted_question(step)

    if audio_path:
        return audio_path

    return transfer_to_agent_message()
