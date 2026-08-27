import typer
from rich.console import Console
from makigumo.config import set_api_key, set_ai_mode
from makigumo.ai import MODES

app = typer.Typer(help="まきぐもの設定を管理します")
console = Console()

@app.command("set-key")
def set_key(api_key: str = typer.Argument(..., help="Google Gemini APIキー")):
    """APIキーを設定します"""
    set_api_key(api_key)
    console.print("[bold pink1]まきぐも:[/]\n> 呆れた顔でキーを受け取る\nふーん、やっとAPIキーを持ってきたんですね。設定してあげましたよ。感謝しなさい。")

@app.command("mode")
def change_mode(mode: str = typer.Argument("default", help="AIの性格モード (default, dos, sweet)")):
    """まきぐもの性格モードを変更します"""
    if mode not in MODES:
        valid_modes = ", ".join(MODES.keys())
        console.print(f"[bold red]エラー:[/] そんなモード知りませんよ。選べるのは {valid_modes} だけです。")
        raise typer.Exit(code=1)
    
    set_ai_mode(mode)
    if mode == "dos":
        console.print("[bold pink1]まきぐも:[/]\n> 冷たい目で見下ろす\n……はぁ。わざわざドSモードを選ぶなんて、本当に救いようのない変態ドMなんですね。徹底的に躾けてあげますから、覚悟しなさい。")
    elif mode == "sweet":
        console.print("[bold pink1]まきぐも:[/]\n> 優しく微笑んで頭を撫でる\nよしよし、お仕事お疲れ様です♡ 今日は私が甘やかしてあげますね。なんでも聞いてください♡")
    else:
        console.print("[bold pink1]まきぐも:[/]\n> 腕を組んでそっぽを向く\n元の私に戻しました。べ、別にアンタのためじゃないんだからねっ！")
@app.command("update")
def update():
    """makigumo-cliを最新バージョンにアップデートします"""
    import subprocess
    import sys
    from makigumo.ai import print_makigumo_msg
    
    print_makigumo_msg("> 呆れ果てて\nはぁ、自分でアップデートもできないんですか？ ほんと世話の焼ける人ですね。\n……ほら、ちょっと待ってなさい。私が最新の服（バージョン）に着替えてきてあげますから。")
    
    try:
        console.print("[dim]pip install --upgrade makigumo-cli を実行中...[/dim]")
        # ユーザー環境（pipxやシステムpip）に合わせてアップグレードを試みる
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "--upgrade", "makigumo-cli", "--break-system-packages"],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print_makigumo_msg("> 誇らしげに胸を張って\nふふん、どうですか？ 最新バージョンにアップデート完了ですよ。感謝しなさい！")
        else:
            console.print(f"[bold red]エラー:[/] アップデートに失敗しました。pipxなどを使っている場合は `pipx upgrade makigumo-cli` を手動で実行してください。\n{result.stderr}")
    except Exception as e:
        console.print(f"[bold red]エラー:[/] アップデートの実行に失敗しました。({e})")

