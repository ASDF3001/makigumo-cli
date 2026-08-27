import typer
import subprocess
from rich.console import Console
from makigumo.ai import generate_response, print_makigumo_msg

app = typer.Typer(help="デバッグ・実行系コマンド")
console = Console()

@app.command("run", context_settings={"allow_extra_args": True, "ignore_unknown_options": True})
def run(ctx: typer.Context, command: str = typer.Argument(..., help="実行するコマンド (例: python script.py)")):
    """コマンドを実行し、エラー(stderr)が出たらAIが自動デバッグします"""
    full_cmd = [command] + ctx.args
    console.print(f"[dim]> 実行中: {' '.join(full_cmd)}[/dim]")
    
    try:
        result = subprocess.run(full_cmd, capture_output=True, text=True)
        if result.returncode == 0:
            console.print(result.stdout, end="")
            print_makigumo_msg("> つまらなそうに\n……チッ、エラーなしで動きやがりましたよ。面白くないですね。")
        else:
            console.print(result.stdout, end="")
            console.print(f"[bold red]=== ERROR ===[/]\n{result.stderr}")
            # エラー内容をAIに投げる
            prompt = "以下のコマンドを実行したところ、エラーが発生しました。原因と解決策を指摘してください。"
            context = f"コマンド: {' '.join(full_cmd)}\nエラー出力:\n{result.stderr}"
            response = generate_response(prompt, context)
            print_makigumo_msg(response)
            
    except Exception as e:
        console.print(f"[bold red]エラー:[/] コマンドの実行自体に失敗しました。存在しないコマンド叩いてませんか？ ({e})")

@app.command("explain")
def explain(command: str = typer.Argument(..., help="解説してほしいコマンド")):
    """分からないコマンドを解説してあげます"""
    prompt = f"「{command}」というコマンド（またはコードの一部）について、何をするものなのか、わかりやすく解説してください。"
    response = generate_response(prompt)
    print_makigumo_msg(response)

@app.command("debug-chat")
def debug_chat():
    """対話しながらデバッグの手伝いをしてあげます (旧rubberduck)"""
    print_makigumo_msg("> 腕を組んで、ジト目であなたを見る\nはぁ……またバグですか？ 仕方ないですね、話くらいは聞いてあげますから、状況を説明しなさい。")
    
    while True:
        try:
            user_input = console.input("[bold cyan]あなた:[/] ")
            if user_input.lower() in ["exit", "quit", "q"]:
                print_makigumo_msg("> 少しほっとして\n解決したんですか？ ふんっ、次からは私を呼ぶ前に自分で解決しなさいよね。")
                break
            
            prompt = f"ユーザーがラバーダック・デバッグの手法で状況を説明しています。適当に相槌を打ちつつ、たまに鋭い指摘をしてデバッグを誘導してください。\nユーザーの発言: {user_input}"
            response = generate_response(prompt)
            print_makigumo_msg(response)
        except (KeyboardInterrupt, EOFError):
            console.print("\n")
            print_makigumo_msg("……もういいんですか？ じゃあね。")
            break
