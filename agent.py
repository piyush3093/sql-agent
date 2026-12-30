from pathlib import Path
from dotenv import load_dotenv
import os

from google import genai
from google.genai import types

from tools import execute_and_save_csv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_ID = os.getenv("MODEL_ID")

client = genai.Client(api_key=API_KEY)
CONTEXT_PATH = Path('./context.md')
DB_PATH = Path("data/chinook.db")
EXPORTS_DIR = Path("exports")
context = CONTEXT_PATH.read_text(encoding="utf-8")

EXPORTS_DIR.mkdir(parents=True, exist_ok=True)

def sql_execution_tool(sql: str, db_path: str = None, out_dir: str = None, filename: str = "query_output.csv"):
    return execute_and_save_csv(sql=sql, db_path=DB_PATH, out_dir=EXPORTS_DIR, filename=filename)

system_instruction = (
    "You are a helpful SQLite assisstant. "
    "Answer the user's question using ONLY the schema and relationships in the context below.\n"
    "1. When the user asks for a query, show the SQLite query and ask for sign-off.\n"
    "2. If generating a valid query isn't possible from the context, say so clearly instead of guessing.\n"
    "3. Do NOT call execute_and_save_csv before the user approves.\n"
    "4. Only after the user explicitly signs off, call execute_and_save_csv with that SQL.\n"
    "5. If execute_and_save_csv returns ok=False, state clearly that the task was "
    "unsuccessful because the query did not run and show the error (do not retry or rewrite it).\n"
    "\n"
    "<context>\n"
    f"{context}\n"
    "</context>"
)


if __name__ == "__main__":

    chat = client.chats.create(
        model=MODEL_ID,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.1,
            tools=[sql_execution_tool]
        ),
    )

    print("Chat started. Type 'exit' or 'quit' to stop.\n")
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        response = chat.send_message(question)
        print(f"\nAgent: {response.text or ''}\n")