import os
import typer
from google import genai
from google.genai import types
from makigumo.config import get_api_key, get_ai_mode
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.live import Live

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
5. 【CLIとしての実用性・エンタメ性ルール（最重要）】
   ・ユーザーからプログラミングの質問やエラー解決を求められた場合、的確なアドバイスはしつつも、**コードの丸投げ（長大なコードブロック）はなるべく避け、エンタメ性と会話（罵倒や説教）を重視**してください。
   ・「これくらい自分で書きなさいよ！」「ヒントだけ教えてあげるから頭を使いなさい」といったスタンスで、ユーザーを小馬鹿にしながら精神的に追い詰める（または応援する）ことを優先してください。
   ・文字数は多すぎず、CLI上で読みやすい適度な長さにしてください。
"""

MODES = {
    "default": DEFAULT_PROMPT,
    "dos": DEFAULT_PROMPT + "\n【鬼ドSモード】ユーザーを徹底的に見下し、冷酷に罵倒しながらも、なぜか完璧にヒントを教えてください。",
    "sweet": DEFAULT_PROMPT + "\n【激甘甘やかしモード】ユーザーを全肯定して甘やかしまくるお姉さんメイドとして、めちゃくちゃ優しく丁寧に解説をしてください。",
}

def get_client() -> genai.Client:
    api_key = get_api_key()
    if not api_key:
        console.print(Panel("「はぁ？ APIキーも設定せずに私を呼び出したんですか？ バカじゃないの？\n`makigumo set-key <API_KEY>` でさっさと設定しなさいよ！」", title="[bold red]エラー: APIキー未設定", border_style="red"))
        raise typer.Exit(code=1)
    
    return genai.Client(api_key=api_key)

def generate_response(prompt: str, context: str = ""):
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
        # ストリーミングで返す
        return chat.send_message_stream(prompt)
    except Exception as e:
        # エラー時もジェネレータの形に合わせる
        yield f"> 痛っ……頭が……！\nごめんなさい、ちょっとAPIの調子がおかしいみたいです。これでも読んで反省しててください。\n(Error: {e})"

def print_makigumo_msg(response_generator, title: str = "🌸 まきぐも"):
    console.print()
    accumulated_text = ""
    
    # 文字列が直接渡された場合（エラーや一部の固定出力）のフォールバック
    if isinstance(response_generator, str):
        console.print(Panel(
            Markdown(response_generator),
            title=f"[bold pink1]{title}[/]",
            title_align="left",
            border_style="pink1",
            padding=(1, 2)
        ))
        console.print()
        return

    # ストリーミング出力
    with Live(
        Panel(Markdown(""), title=f"[bold pink1]{title}[/]", title_align="left", border_style="pink1", padding=(1, 2)),
        console=console,
        refresh_per_second=15,
        transient=False
    ) as live:
        try:
            for chunk in response_generator:
                if hasattr(chunk, "text") and chunk.text:
                    accumulated_text += chunk.text
                elif isinstance(chunk, str):
                    accumulated_text += chunk
                
                # 画面を更新
                live.update(Panel(
                    Markdown(accumulated_text),
                    title=f"[bold pink1]{title}[/]",
                    title_align="left",
                    border_style="pink1",
                    padding=(1, 2)
                ))
        except Exception as e:
            accumulated_text += f"\n\n[bold red](通信中にエラーが発生しました: {e})[/]"
            live.update(Panel(
                Markdown(accumulated_text),
                title=f"[bold pink1]{title}[/]",
                title_align="left",
                border_style="pink1",
                padding=(1, 2)
            ))
            
    console.print()
