import json
import os
from pathlib import Path
from typing import Dict, Any

CONFIG_PATH = Path.home() / ".makigumo_config.json"

def load_config() -> Dict[str, Any]:
    if not CONFIG_PATH.exists():
        return {}
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def save_config(config: Dict[str, Any]) -> None:
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4, ensure_ascii=False)

def get_api_key() -> str:
    # まず環境変数をチェック
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        return api_key
    # 環境変数がなければ設定ファイルから
    config = load_config()
    return config.get("api_key", "")

def set_api_key(api_key: str) -> None:
    config = load_config()
    config["api_key"] = api_key
    save_config(config)

def get_ai_mode() -> str:
    config = load_config()
    return config.get("ai_mode", "default")

def set_ai_mode(mode: str) -> None:
    config = load_config()
    config["ai_mode"] = mode
    save_config(config)
