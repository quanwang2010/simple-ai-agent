import os
from dotenv import load_dotenv
from agent import Agent

load_dotenv()

def main():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Error: Set OPENAI_API_KEY in your .env file")
        return

    agent = Agent(api_key=api_key)

    print("🤖 Simple AI Agent (type 'quit' to exit)")
    print("-" * 40)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ("quit", "exit"):
            break

        result = agent.run(user_input)
        print(f"\n✅ Final Answer: {result}")

if __name__ == "__main__":
    main()
