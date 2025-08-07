import yaml
import os
from enum import Enum
from dateparser import parse as parse_date
from app.core.session import session_store

class BotState(Enum):
    OPENING = "opening"
    REPEAT_LAST = "repeat_opening"
    AFTER_POSITIVE = "after_positive"
    SMOKING_STATUS = "ask_smoker"
    BIRTH_DATE_CAPTURE = "ask_birthdate"
    REASSURE_SMOKING_STATUS = "reassure_smoking_status"
    END = "end"

class UserPrompts:
    def __init__(self, audio_config_path="prompt_audio_map.yaml"):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        audio_config_path = os.path.join(base_dir, "..", "data", audio_config_path)
        self.audio_map = self.load_prompt_audio_map(audio_config_path)
        self.state = BotState.OPENING
        self.last_prompt = BotState.OPENING
        self.user_name = None  # optional for personalization

    def load_prompt_audio_map(self, path):
        with open(path, 'r') as file:
            return yaml.safe_load(file)["audio_prompts"]

    def get_audio_file(self) -> str:
        """Return audio file path for current state."""
        return self.audio_map[self.state.value]["file"]

    def get_user_input(self, call_sid: str,user_input: str) -> str:
        
        """Process the user's input and return next audio file path."""
        if not user_input or user_input.strip() == "":
            # First-time call or silence — greet and start conversation
            self.state = BotState.OPENING
            self.last_prompt = self.state
            session_store.get(call_sid)
            return self.get_audio_file()

        bot_state = session_store.get(call_sid)["state"]
        self.state = BotState(bot_state)
        print(self.state)
        normalized = user_input.strip().lower()

        if self.state == BotState.OPENING:
            if self.is_repeat_request(normalized):
                self.state = BotState.REPEAT_LAST
            elif self.is_insured_for_self_or_loved_one(normalized):
                self.state = BotState.AFTER_POSITIVE
            else:
                    # Unclear response – re-ask clearly
                self.state = BotState.REPEAT_LAST

        elif self.state == BotState.AFTER_POSITIVE:
            if self.is_smoking_answer(normalized):
                self.state = BotState.BIRTH_DATE_CAPTURE
            elif self.is_negative_decline(normalized):
                self.state = BotState.REASSURE_SMOKING_STATUS
            else:
                    # Re-ask smoker/non-smoker
                self.state = BotState.AFTER_POSITIVE

        elif self.state == BotState.BIRTH_DATE_CAPTURE:
            if self.is_valid_birthdate(normalized):
                    # Optionally save birthdate here
                self.state = BotState.END
            else:
                    # Repeat date question
                self.state = BotState.BIRTH_DATE_CAPTURE

        else:
                # Catch-all fallback — for unknown states
            self.state = BotState.OPENING

        session_store.update(call_sid,user_input,self.state.value)
        self.last_prompt = self.state
        return self.get_audio_file()

    def is_repeat_request(self, user_input: str) -> bool:
        return any(phrase in user_input for phrase in ["what", "who is this", "what is this about"])

    def is_insured_for_self_or_loved_one(self, user_input: str) -> bool:
        return any(phrase in user_input for phrase in ["myself", "for me", "my husband", "my wife", "loved one"])

    def is_smoking_answer(self, user_input: str) -> bool:
        return "smoker" in user_input or "non smoker" in user_input or "non-smoker" in user_input

    def is_negative_decline(self, user_input: str) -> bool:
        return any(phrase in user_input for phrase in [
            "i already took care", "i don't need", "not interested", "no thanks", "not now"
        ])
    def is_valid_birthdate(self, user_input: str) -> bool:
        parsed_date = parse_date(user_input, settings={'PREFER_DATES_FROM': 'past'})
        return parsed_date is not None
