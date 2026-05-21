from typing import Optional

import requests

TELEGRAM_BASE_URL = "https://api.telegram.org"


class TelegramService:
    def __init__(self, bot_token: str):
        self.bot_token = bot_token
        self.telegram_api_url = f"{TELEGRAM_BASE_URL}/bot{self.bot_token}"

    def connect(self, webhook_url: str, secret_token: Optional[str] = None) -> None:
        url = f"{self.telegram_api_url}/setWebhook"
        params = {"url": webhook_url}
        if secret_token:
            params["secret_token"] = secret_token
        response = requests.post(url, json=params, timeout=30)
        if response.status_code != 200:
            raise ConnectionError(
                "Failed to set webhook: {error}".format(error=response.text)
            )

    def send_message(self, chat_id: str, text: str) -> None:
        url = f"{self.telegram_api_url}/sendMessage"
        payload = {"chat_id": chat_id, "text": text, "parse_mode": "Markdown"}
        response = requests.post(url, json=payload, timeout=30)
        if response.status_code != 200:
            raise ConnectionError(
                "Failed to send message: {error}".format(error=response.text)
            )
