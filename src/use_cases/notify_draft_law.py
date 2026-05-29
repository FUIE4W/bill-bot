from pathlib import Path

from config import Config
from dao.telegram_user import TelegramUserDAO
from models.draft_laws import DraftLawsModel
from models.kenesh import KeneshModel
from services.telegram_service import TelegramService

_templates_path = (
    Path(__file__).parent.parent / "services" / "message" / "message_templates.md"
)
_kenesh_templates_path = (
    Path(__file__).parent.parent
    / "services"
    / "message"
    / "kenesh_message_templates.md"
)


class DraftLawNotificationService:
    def _send(self, chat_id: int, text: str) -> None:
        telegram = TelegramService(bot_token=Config.TELEGRAM_SEND_BOT_TOKEN)
        try:
            telegram.send_message(str(chat_id), text)
        except Exception as e:
            print(f"Ошибка отправки: {e}")

    def _context(self, row: DraftLawsModel) -> dict:
        return {
            "title": row.title or "—",
            "project_type": row.project_type or "—",
            "developer": row.developer or "—",
            "published_at": (
                row.published_at.strftime("%d.%m.%Y") if row.published_at else "—"
            ),
            "discussion_end": (
                row.discussion_end.strftime("%d.%m.%Y") if row.discussion_end else "—"
            ),
            "site_id": row.site_id or "—",
            "url": row.url or "—",
        }

    def _kenesh_context(self, row: KeneshModel) -> dict:
        return {
            "title": row.title or "—",
            "published_at": (
                row.published_at.strftime("%d.%m.%Y") if row.published_at else "—"
            ),
            "url": row.url or "—",
        }

    def notify_new(self, row: DraftLawsModel | KeneshModel) -> None:
        if isinstance(row, KeneshModel):
            text = _kenesh_templates_path.read_text(encoding="utf-8").format(
                **self._kenesh_context(row)
            )
        else:
            text = _templates_path.read_text(encoding="utf-8").format(
                **self._context(row)
            )
        for user in TelegramUserDAO().get_all():
            self._send(user.chat_id, text)
