# Ask Notebook CLI

NotebookLM と対話するためのシンプルな CLI ツールです。

## セットアップ

1. 依存ライブラリをインストール:
   ```bash
   pip install -r requirements.txt
   ```

2. `.env` ファイルを作成:
   ```bash
   cp .env.example .env
   # .env に DEFAULT_NOTEBOOK_ID を設定してください
   ```

## 使い方

```bash
python3 ask_notebook.py "質問内容"
```
