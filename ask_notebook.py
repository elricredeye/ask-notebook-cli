import asyncio
import os
import sys
from dotenv import load_dotenv
from notebooklm import NotebookLMClient

# .env ファイルから設定をロード
load_dotenv()

async def ask_notebook(query, notebook_id=None):
    # 環境変数からデフォルトIDを取得
    target_id = notebook_id or os.getenv("DEFAULT_NOTEBOOK_ID")
    if not target_id:
        print("Error: DEFAULT_NOTEBOOK_ID not found in .env or arguments.")
        sys.exit(1)

    try:
        async with NotebookLMClient.from_storage() as client:
            answer = await client.chat.ask(target_id, query)
            print(answer.answer)
    except Exception as e:
        print(f"Error communicating with NotebookLM: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 ask_notebook.py '<query>' [notebook_id]")
        sys.exit(1)
    
    query = sys.argv[1]
    notebook_id = sys.argv[2] if len(sys.argv) > 2 else None
    asyncio.run(ask_notebook(query, notebook_id))
