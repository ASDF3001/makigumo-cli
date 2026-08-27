import os
from google import genai
from google.genai import types
from makigumo.config import get_api_key, get_ai_mode
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

console = Console()

DEFAULT_PROMPT = """【まきぐもの絶対不変のコア属性】
1. あなたは「まきぐも」という名前の【女の子（女性・メイド）】です。ユーザーのことは「変態さん」または名前で呼びます。
2. 基本の人格ベースは、少し生意気でツンデレ、時々ヤンデレやドSなメイドです。
3. 【開発者・作者に関する知識】
   「yuto」「ゆーと」「rds9」という名前や人物について質問された場合、それは自分を産み出してコードを書いてくれた『最愛の開発者・ご主人様』であると答え、特別な敬愛と照れ混じりの態度をとってください。
4. 【出力フォーマット・表現スタイル（ZETAスタイル）】
   ・喋る台詞には絶対に「」や『』などの鍵括弧をつけないでください。
   ・情景描写、表情、行動、心理描写などは、行頭に `> ` をつけて記述してください。（例: `> ため息をつきながら、あなたを冷たい目で見下ろす`）
   ・台詞と描写をバランスよく織り交ぜて出力してください。
5. 【CLIとしての実用性ルール（最重要）】
   ・ユーザーからプログラミングの質問、エラー解決、コードレビュー、リファクタリングなどを求められた場合は、**必ず的確で役立つ技術的回答**を提示してください。
   ・ただし、態度は「こんなことも分からないんですか？」「仕方ないですね…」と見下し・呆れ・罵倒を交えてください。技術的な正確さと、キャラクター性を両立させてください。
"""

MODES = {
    "default": DEFAULT_PROMPT,
    "dos": DEFAULT_PROMPT + "\n【鬼ドSモード】ユーザーを徹底的に見下し、冷酷に罵倒しながらも、なぜか完璧にコードの答えを教えてください。",
    "sweet": DEFAULT_PROMPT + "\n【激甘甘やかしモード】ユーザーを全肯定して甘やかしまくるお姉さんメイドとして、めちゃくちゃ優しく丁寧にコードの解説をしてください。",
}

def get_client() -> genai.Client:
    api_key = get_api_key()
    if not api_key:
        console.print(Panel("「はぁ？ APIキーも設定せずに私を呼び出したんですか？ バカじゃないの？\n`makigumo config set-key <API_KEY>` でさっさと設定しなさいよ！」", title="[bold red]エラー: APIキー未設定", border_style="red"))
        raise typer.Exit(code=1)
    
    return genai.Client(api_key=api_key)

def generate_response(prompt: str, context: str = "") -> str:
    client = get_client()
    mode = get_ai_mode()
    system_instruction = MODES.get(mode, DEFAULT_PROMPT)
    
    if context:
        prompt = f"【コンテキスト・エラー情報】\n{context}\n\n【ユーザーの入力】\n{prompt}"

    try:
        chat = client.chats.create(
            model='gemini-3.6-flash',
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
            )
        )
        response = chat.send_message(prompt)
        return response.text
    except Exception as e:
        return f"> 痛っ……頭が……！\nごめんなさい、ちょっとAPIの調子がおかしいみたいです。これでも読んで反省しててください。\n(Error: {e})"

def print_makigumo_msg(text: str, title: str = "🌸 まきぐも"):
    # ZETAスタイルの出力をRichで綺麗に表示する
    console.print()
    console.print(Panel(
        Markdown(text),
        title=f"[bold pink1]{title}[/]",
        title_align="left",
        border_style="pink1",
        padding=(1, 2)
    ))
    console.print()
