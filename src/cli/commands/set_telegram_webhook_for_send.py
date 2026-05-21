import logging

import click

from config import Config
from services.telegram_service import TelegramService

logger = logging.getLogger(__name__)


@click.command(
    name="set_telegram_webhook",
    help="Set Telegram webhook URL for send report bot",
)
def set_telegram_webhook():
    webhook_url = f"{Config.APP_BASE_URL}/notifications/telegram/webhook"
    telegram_service = TelegramService(Config.TELEGRAM_SEND_BOT_TOKEN)
    telegram_service.connect(webhook_url, Config.TELEGRAM_SEND_SECRET_TOKEN)
    logger.info(f"Telegram webhook URL for send report bot set to {webhook_url}")
