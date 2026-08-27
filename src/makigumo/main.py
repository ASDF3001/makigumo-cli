import sys
import typer
from rich.console import Console
from makigumo.commands import config, fun, code, dev, git_cmd

app = typer.Typer(
    name="makigumo",
    help="黒い画面から美少女に罵られる実用(?)CLIツール",
    add_completion=False,
    no_args_is_help=True
)

# 各機能グループをサブコマンドとして登録するのではなく、ルートのコマンドとしてフラットに登録する
app.registered_commands += config.app.registered_commands
app.registered_commands += fun.app.registered_commands
app.registered_commands += code.app.registered_commands
app.registered_commands += dev.app.registered_commands
app.registered_commands += git_cmd.app.registered_commands

console = Console()

def custom_exception_handler(exc_type, exc_value, exc_traceback):
    if issubclass(exc_type, typer.Exit):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return
    
    console.print(f"\n[bold pink1]まきぐも:[/]\n> 頭を抱えながら\nはぁ……またバグらせたんですか？ ほんっとに使えないですね……\n[dim](System Error: {exc_value})[/dim]")

sys.excepthook = custom_exception_handler

@app.command("help")
def show_help(ctx: typer.Context, command_name: str = typer.Argument(None, help="ヘルプを見たいコマンド名")):
    """コマンドのヘルプ（使い方）を表示します"""
    from makigumo.ai import print_makigumo_msg
    import subprocess
    
    if command_name:
        print_makigumo_msg(f"> 呆れ顔で\nはぁ、`{command_name}` コマンドの使い方も分からないんですか？ ほら、よく読みなさい。")
        subprocess.run(["makigumo", command_name, "--help"])
    else:
        print_makigumo_msg("> 呆れたようにため息をつく\nはぁ……`--help` じゃなくて `help` って打つあたり、本当にポンコツですね。\n仕方ないから今回だけ特別に全体の使い方を教えてあげます。よく読みなさいよ。\n\n[dim]※本来は `makigumo --help` を使ってくださいね！[/dim]")
        subprocess.run(["makigumo", "--help"])

if __name__ == "__main__":
    app()
