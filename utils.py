from telegram import (
    Update,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    User,
)
from telegram.ext import CallbackContext

from config import CHANNELS


def require_subscription(update: Update, context: CallbackContext):
    buttons = []
    for channel in CHANNELS:
        buttons.append(
            [
                InlineKeyboardButton(
                    text=channel["name"],
                    url=channel["url"],
                )
            ]
        )

    buttons.append(
        [InlineKeyboardButton(text="Tekshirish", callback_data="check_subscription")]
    )

    text = (
        "Botgan foydalanish uchun ushubu kanallarga azo boling\n\n"
        "azo bolganingizdan keyin tekshirish buttonni bosing"
    )

    if update.callback_query:
        update.callback_query.message.reply_text(
            text=text, reply_markup=InlineKeyboardMarkup(buttons)
        )
    else:
        update.message.reply_text(text=text, reply_markup=InlineKeyboardMarkup(buttons))


def check_subscription(user: User, context: CallbackContext) -> bool:
    for channel in CHANNELS:
        try:
            member = context.bot.get_chat_member(
                chat_id=channel["chat_id"], user_id=user.id
            )
            print(member.status)
            if member.status not in ["administrator", "member", "creator"]:
                return False
        except:
            return False

    return True
