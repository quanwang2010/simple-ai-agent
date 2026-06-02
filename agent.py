import json
from openai import OpenAI
from tools import TOOLS

SYSTEM_PROMPT = """You are a helpful AI agent. You can use tools to help answer questions.

Available tools:
- calculator(expression): Evaluate math expressions
- get_weather(city): Get weather for a city
- search_wikipedia(query): Search Wikipedia

To use a tool, respond with JSON in this exact format:
{"tool": "tool_name", "args": {"param": "value"}}

When you have the final answer, respond with:
{"answer": "your final answer here"}

Think step by step. Use tools when needed, then provide a final answer.
"""

class Agent:
    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        self.max_iterations = 10

    def run(self, user_input: str) -> str:
        """Run the agent loop for a user query."""
        self.messages.append({"role": "user", "content": user_input})

        for i in range(self.max_iterations):
            # Get LLM response
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages,
                temperature=0.1,
            )
            assistant_msg = response.choices[0].message.content
            self.messages.append({"role": "assistant", "content": assistant_msg})

            print(f"\n--- Iteration {i+1} ---")
            print(f"Agent: {assistant_msg}")

            # Parse the response
            try:
                parsed = json.loads(assistant_msg)
            except json.JSONDecodeError:
                # If not valid JSON, treat as final answer
                return assistant_msg

            # Check if it's a final answer
            if "answer" in parsed:
                return parsed["answer"]

            # Execute tool call
            if "tool" in parsed:
                tool_name = parsed["tool"]
                tool_args = parsed.get("args", {})

                if tool_name in TOOLS:
                    result = TOOLS[tool_name](**tool_args)
                    print(f"Tool [{tool_name}] → {result}")

                    # Feed observation back to agent
                    self.messages.append({
                        "role": "user",
                        "content": f"Tool result from {tool_name}: {result}"
                    })
                else:
                    self.messages.append({
                        "role": "user",
                        "content": f"Error: Unknown tool '{tool_name}'"
                    })

        return "Agent reached maximum iterations without a final answer."
