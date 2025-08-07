# Insurance AI Outbound Call Bot

## Setup

1. Create environment:
   conda create -n insurance_bot_env python=3.11
   conda activate insurance_bot_env

2. Install dependencies:
   pip install -r requirements.txt

3. Create `.env` with your credentials.

4. Run:
   uvicorn app.main:app --reload --port 8000
