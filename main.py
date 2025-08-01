import os
import time
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from rich.console import Console
from rich.text import Text

from prompts import fitness_info_prompt_temp

# Load .env
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
assert api_key, "No GOOGLE_API_KEY found in .env!"

# Init Gemini Pro model
llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro-latest")

console = Console()

console.print(f"[bold green]Hello! How can I help you today?[/bold green]")

# print(llm.invoke("Hello, Gemini!").content)

# Chain: prompt ➜ LLM (stream)
chain = fitness_info_prompt_temp | llm | StrOutputParser()

# Typing effect helper with subtle style
def print_slow(text, delay=0.008):  # Subtly slower typing
    styled_text = Text(text, style="white")
    for char in styled_text.plain:
        console.print(char, end="", style="white", soft_wrap=True, highlight=False)
        time.sleep(delay)
    print()

# Conversation loop
history = []

if __name__ == "__main__":
    console.print("\n💪 [bold yellow]FitBuddy ready![/bold yellow] Type '[green]exit[/green]' or '[green]quit[/green]' to stop.\n")

    while True:
        user_input = input("🟣 You: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            console.print("\n👋 [bold green]Bye! Keep training smart![/bold green]\n")
            break

        formatted_history = "\n".join(f"{msg['role']}: {msg['content']}" for msg in history) or "None"

        inputs = {
            "chat_history": formatted_history,
            "user_input": user_input
        }

        console.print("\n✅ [bold green]FitBuddy:[/bold green]\n")
        output_text = ""
        for chunk in chain.stream(inputs):
            print_slow(chunk)
            output_text += chunk

        history.append({"role": "human", "content": user_input})
        history.append({"role": "ai", "content": output_text})

        console.print("\n[grey]Keep the conversation going! Type 'exit' or 'quit' to stop.[/grey]\n")


"""
TO-DO:
- Make it Hinglish 
- Add more fitness-related prompts and responses
- Streamlit app for better UI
- Add more error handling and validation
"""