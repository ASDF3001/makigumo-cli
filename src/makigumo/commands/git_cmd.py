import typer
import subprocess
from rich.console import Console
from makigumo.ai import generate_response, print_makigumo_msg

app = typer.Typer(help="Git支援系コマンド")
console = Console()

@app.command("commit")
def commit():
    """git diffを見てコミットメッセージを生成します"""
    try:
        # ステージングされている変更を取得
        result = subprocess.run(["git", "diff", "--cached"], capture_output=True, text=True)
        diff = result.stdout.strip()
        
        if not diff:
            # ステージングがなければ全体の差分を取得するか、エラーにする
            result_all = subprocess.run(["git", "diff"], capture_output=True, text=True)
            if not result_all.stdout.strip():
                print_makigumo_msg("> 呆れ果てた顔で\nはぁ？ 変更分が一切ないんですけど。何もない空間をコミットするつもりですか？")
                return
            else:
                print_makigumo_msg("> やれやれと首を横に振る\nまだ `git add` してないじゃないですか。仕方ないからワークツリーの変更から考えてあげますけど、次はちゃんとステージングしてから呼びなさいよ。")
                diff = result_all.stdout.strip()
        
        # diffが長すぎる場合は切り詰める
        if len(diff) > 3000:
            diff = diff[:3000] + "\n... (省略)"

        prompt = "以下の `git diff` の結果から、適切なコミットメッセージ（1行目: サマリー、3行目以降: 詳細な理由など）を生成してください。出力の前後にマークダウンのバッククォートなどを付けず、そのままコピーして使えるプレーンテキスト形式にしてください。"
        context = f"Git Diff:\n{diff}"
        response = generate_response(prompt, context)
        
        # プレフィックスを付ける
        final_msg = f"> 鼻で笑いながら\nこんなクソコードでコミットするんですか？ まぁいいですけど……ほら、メッセージくらいは私がそれっぽく書いておきましたよ。\n\n[bold cyan]-- 提案されたコミットメッセージ --[/]\n{response}\n[bold cyan]----------------------------------[/]"
        console.print(final_msg)

    except FileNotFoundError:
        console.print("[bold red]エラー:[/] Gitがインストールされていないか、コマンドが見つかりません。")
    except Exception as e:
        console.print(f"[bold red]エラー:[/] Gitコマンドの実行に失敗しました。 ({e})")
