import os
import google.generativeai as genai

# --- Configuration ---
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("Please set the GEMINI_API_KEY environment variable first.")

genai.configure(api_key=API_KEY)

# Choose a model (update to your preferred valid Gemini model ID)
model = genai.GenerativeModel("gemini-2.5-flash")

def main():
    print("Gemini Chatbot (type 'exit' or 'quit' to stop)")
    print("-" * 40)

    # Start a chat session (keeps conversation history/context)
    chat = model.start_chat(history=[])

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Chatbot: Goodbye!")
            break

        if not user_input:
            continue

        try:
            response = chat.send_message(user_input)
            print(f"Chatbot: {response.text}\n")
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    main()