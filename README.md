# Gemini Terminal Chatbot & Heritage Trip Planner

A Python command-line chatbot powered by the Google Gemini API with multi-turn conversation history, paired with a sample 5-day travel itinerary covering Delhi, Gwalior, and Orchha.

## Project Files

- `chatbot.py` — Interactive CLI chatbot using the Gemini API with session memory.
- `delhi_5day_trip_plan.md` — Detailed 5-day Delhi & Madhya Pradesh heritage itinerary with attractions, entry fees, transport rates, and budget estimates.
- `requirements.txt` — Python package dependencies.

## Prerequisites

- Python 3.8 or higher
- A Google Gemini API key from Google AI Studio

## Setup & Usage

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your Gemini API key:**
   - **Windows (PowerShell):**
     ```powershell
     $env:GEMINI_API_KEY="your_api_key_here"
     ```
   - **macOS / Linux:**
     ```bash
     export GEMINI_API_KEY="your_api_key_here"
     ```

3. **Run the chatbot:**
   ```bash
   python chatbot.py
   ```
   Type `exit` or `quit` anytime to end the conversation.

## Sample Output

Check out [`delhi_5day_trip_plan.md`](./delhi_5day_trip_plan.md) to view the 5-day heritage trip plan covering Old & New Delhi, Gwalior Fort, Jai Vilas Palace, and Orchha.
