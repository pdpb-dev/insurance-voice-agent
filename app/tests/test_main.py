import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.fixture
def sample_twilio_data():
    return {
        "CallSid": "CA1234567890",
        "From": "+1234567890",
        "To": "+1987654321",
        "CallStatus": "ringing",
        "Direction": "inbound"
    }

def test_twilio_webhook_initial_call(sample_twilio_data):
    """
    Simulate the initial POST from Twilio to your webhook.
    This is typically the start of a call.
    """
    print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
    response = client.post(
        "/voice-bot/voice",
        data=sample_twilio_data,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )

    assert response.status_code == 20
    assert "<Response>" in response.text  # Check TwiML response
    assert "Say" in response.text or "Gather" in response.text  # Bot asks question
