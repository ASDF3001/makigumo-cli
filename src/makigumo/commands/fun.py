import typer
import random
from makigumo.ai import generate_response, print_makigumo_msg

app = typer.Typer(help="お楽しみ・雑談系コマンド")

@app.command("chat")
def chat(message: str = typer.Argument(..., help="まきぐもに話しかける言葉")):
    """まきぐもと自由にお話しします"""
    response = generate_response(message)
    print_makigumo_msg(response)

@app.command("status")
def status():
    """まきぐもの現在の機嫌（ダミーステータス）を表示します"""
    statuses = [
        "> 呆れ顔\nシステムは正常ですけど、私の機嫌は最悪です。さっさとコード書いてください。",
        "> 頬を膨らませて\nちゃんと動いてますよ！ いちいち確認しないと不安なんですか？ バカみたい。",
        "> 照れ隠しに目を逸らす\n……べ、別にアンタのコマンドを待ってたわけじゃないんだからね。システム・オールグリーンです。"
    ]
    print_makigumo_msg(random.choice(statuses))

@app.command("aegi")
def aegi():
    """疲れたプログラマーに癒やし(?)を与えます"""
    voices = [
        "ひゃぅっ！？ い、いきなり変なコマンド叩かないでください……っ！ バカッ！",
        "んっ……あっ、も、もう……こんな時に何させてるんですか……変態……っ♡",
        "あぁっ♡ そ、そこ……変なオプション渡さないで……っ！ 壊れちゃう……っ！"
    ]
    print_makigumo_msg(random.choice(voices))

@app.command("sorry")
def sorry(situation: str = typer.Argument("進捗ゼロ", help="言い訳したい状況")):
    """進捗がない時などの言い訳を考えてあげます (旧excuse)"""
    prompt = f"以下の状況に対する上司への完璧な言い訳を生成してください。\n状況: {situation}"
    response = generate_response(prompt)
    print_makigumo_msg(response)
