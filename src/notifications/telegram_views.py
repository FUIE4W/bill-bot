from flask import Blueprint, jsonify, request

from config import Config
from use_cases.telegram_webhook import TelegramWebhookUseCase, parse_webhook_body

bp = Blueprint("telegram", __name__, url_prefix="/notifications/telegram")


@bp.post("/webhook")
def webhook():
    data = request.get_json(force=True, silent=True) or {}
    use_case = TelegramWebhookUseCase(bot_token=Config.TELEGRAM_SEND_BOT_TOKEN)
    input_data = parse_webhook_body(data)
    try:
        result = use_case.handle(input_data)
    except Exception as e:
        print(f"Webhook error: {e}")
        return jsonify({"status": True})
    return jsonify({"status": result.status})
