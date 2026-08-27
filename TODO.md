# 📦 makigumo-cli 開発ロードマップ (PyPI公開向け)

## 🎯 概要
「黒い画面から美少女に罵られる」をコンセプトにした、実用（？）CLIツール。
PyPIに `makigumo` または `makigumo-cli` として公開し、`pip install makigumo` で世界中のエンジニアがインストールできるようにします！

---

## 📝 やるべきことリスト (TODO)

### 1. プロジェクトの初期セットアップ
- [ ] `pyproject.toml` の作成 (パッケージのメタデータ、依存関係の定義)
- [ ] `src/makigumo/` などのディレクトリ構造の作成
- [ ] MIT LICENSE の作成（完了）
- [ ] `README.md` の作成（PyPIの表紙になるため、可愛い＆面白い説明を書く）

### 2. コア機能（CLI）の開発
Pythonの `Typer` または `Click` ライブラリを使用して実装します。
- [ ] `makigumo --help`: 可愛いヘルプメッセージの実装
- [ ] `makigumo chat "メッセージ"`: Gemini API (またはローカル/モック) を使ったAI会話機能
- [ ] `makigumo status`: ダミーのシステムステータス（「ちゃんと動いてますよ変態！」）
- [ ] `makigumo aegi`: CLI上でランダムなボイス（テキスト）を出力するおふざけ機能
- [ ] (オプション) `makigumo config set-key`: APIキーなどの設定を `~/.makigumo` などに保存する機能

### 3. ビルドとテスト
- [ ] `pip install -e .` でローカル環境にインストールして動作確認
- [ ] ターミナルで `makigumo` と打って正しく動作するかテスト

### 4. PyPI への公開準備
- [ ] PyPI (https://pypi.org/) のアカウント作成
- [ ] APIトークンの発行
- [ ] `build` および `twine` を使ったパッケージのビルド
  - `python3 -m build`
  - `twine check dist/*`

### 5. 世界へリリース！
- [ ] `twine upload dist/*` でPyPIにアップロード！
- [ ] 自分のPCで `pip install makigumo-cli` を実行してインストールできるか感動のテスト！

---

## 🛠️ 推奨技術スタック
- **CLIフレームワーク**: `Typer` (型ヒントベースで書きやすく、色付き出力 `Rich` と相性が良い)
- **パッケージ管理**: `setuptools` & `pyproject.toml`
- **AI連携**: `google-genai` (※ユーザー自身のAPIキーを登録させる方式が安全)
