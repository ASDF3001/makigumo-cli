import typer
from pathlib import Path
from rich.console import Console
from makigumo.ai import generate_response, print_makigumo_msg
import subprocess

app = typer.Typer(help="コード・開発支援系コマンド")
console = Console()

def read_file(path: Path) -> str:
    if not path.exists() or not path.is_file():
        console.print(f"[bold red]エラー:[/] ファイル {path} が見つからないか、ディレクトリです。目ついてますか？")
        raise typer.Exit(code=1)
    try:
        return path.read_text(encoding="utf-8")
    except Exception as e:
        console.print(f"[bold red]エラー:[/] ファイルの読み込みに失敗しました。バイナリファイルでも食わせたつもりですか？ ({e})")
        raise typer.Exit(code=1)

@app.command("review")
def review(file: Path = typer.Argument(..., help="レビューするファイルパス")):
    """コードをボロクソにレビューします"""
    code = read_file(file)
    prompt = f"以下のコードを厳しくレビューし、ダメ出しと改善案を提示してください。\n```\n{code}\n```"
    response = generate_response(prompt)
    print_makigumo_msg(response)

@app.command("refactor")
def refactor(file: Path = typer.Argument(..., help="リファクタリングするファイルパス")):
    """冗長なコードを書き直してあげます"""
    code = read_file(file)
    prompt = f"以下のコードを綺麗にリファクタリングして、修正後のコードを提示してください。\n```\n{code}\n```"
    response = generate_response(prompt)
    print_makigumo_msg(response)

@app.command("naming")
def naming(description: str = typer.Argument(..., help="命名したい変数や関数の役割")):
    """変数名や関数名の英語のスペルを考えてあげます (旧name)"""
    prompt = f"以下の役割を持つ変数・関数・クラスの名前として、適切でイケてる英語の命名を複数提案してください。\n役割: {description}"
    response = generate_response(prompt)
    print_makigumo_msg(response)

@app.command("lgtm")
def lgtm():
    """ツンデレLGTMコメントを生成します"""
    prompt = "プルリクエストを承認する際のLGTM (Looks Good To Me) コメントを生成してください。少し小馬鹿にしつつも認めてあげるツンデレ風にしてください。"
    response = generate_response(prompt)
    print_makigumo_msg(response)

@app.command("todo")
def todo():
    """放置されているTODOやFIXMEコメントを抽出して説教します"""
    try:
        # fdがない環境も考慮し、grepを使う
        result = subprocess.run(
            ["grep", "-rnI", "-E", "TODO|FIXME", "."],
            capture_output=True, text=True
        )
        todos = result.stdout.strip()
        if not todos:
            print_makigumo_msg("> つまらなさそうに\nふーん。TODOもFIXMEもないみたいですね。まぁ、今回は褒めてあげますよ。")
            return
        
        prompt = f"以下のプロジェクト内に放置されているTODOリストを見て、怠惰なプログラマーをめちゃくちゃ煽ってください。\n{todos[:2000]}"
        response = generate_response(prompt)
        print_makigumo_msg(response)
        
    except Exception as e:
        console.print(f"[bold red]エラー:[/] grepの実行に失敗しました。環境がポンコツなんじゃないですか？ ({e})")
