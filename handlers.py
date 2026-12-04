from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    User,
)
from telegram.ext import CallbackContext, ConversationHandler

from config import RegisterStates, CHANNELS
from utils import check_subscription, require_subscription


def start(update: Update, context: CallbackContext) -> None:
    if not check_subscription(update.effective_user, context):
        require_subscription(update, context)
        return

    update.message.reply_text(
        "Salom botga hush kelibsiz! \n\nbotdan foydalanish uchun ro'yxatdan o'tish tugmasini bosing.",
        reply_markup=ReplyKeyboardMarkup(
            [[KeyboardButton("Ro'yxatdan o'tish")]], resize_keyboard=True
        ),
    )


def check_subscription_handler(update: Update, context: CallbackContext) -> None:
    if check_subscription(update.effective_user, context):
        update.callback_query.answer("siz botdan foydalanasangiz boladi.")
    else:
        update.callback_query.message.reply_text("kanallarga azo boling")


def start_register(update: Update, context: CallbackContext) -> int:
    if not check_subscription(update.effective_user, context):
        require_subscription(update, context)
        return

    context.chat_data.clear()
    update.message.reply_text(
        "Ismingiz?",
        reply_markup=ReplyKeyboardMarkup(
            [[KeyboardButton("Bekor qilish"), KeyboardButton("Qayta boshlash")]],
            resize_keyboard=True,
        ),
    )

    return RegisterStates.NAME


def set_name(update: Update, context: CallbackContext) -> int:
    context.chat_data["name"] = update.message.text.title()
    update.message.reply_text("Yoshingiz?")

    return RegisterStates.AGE


def set_age(update: Update, context: CallbackContext) -> int:
    if not update.message.text.isdigit():
        update.message.reply_text("Son kiring!")
        return RegisterStates.AGE

    context.chat_data["age"] = update.message.text
    update.message.reply_text("Rasmingiz?")

    return RegisterStates.PHOTO


def set_photo(update: Update, context: CallbackContext) -> int:
    context.chat_data["photo_file_id"] = update.message.photo[0].file_id
    update.message.reply_text(
        "Lakatsiyangiz?",
        reply_markup=ReplyKeyboardMarkup(
            [[KeyboardButton("Lakatsiya", request_location=True)]]
        ),
    )

    return RegisterStates.LOCATION


def set_location(update: Update, context: CallbackContext) -> int:
    context.chat_data["location"] = {
        "lat": update.message.location.latitude,
        "lon": update.message.location.longitude,
    }
    update.message.reply_text(
        "Telefon Nomeringiz?",
        reply_markup=ReplyKeyboardMarkup(
            [[KeyboardButton("Telefon Nome", request_contact=True)]]
        ),
    )

    return RegisterStates.PHONE


def set_phone(update: Update, context: CallbackContext) -> int:
    context.chat_data["phone"] = update.message.contact.phone_number
    data = context.chat_data

    text = f"""{data["name"]}\n{data["age"]}\n{data["phone"]}\n\nTasdiqlaysizmi?"""

    update.message.reply_photo(
        photo=data["photo_file_id"],
        caption=text,
        reply_markup=ReplyKeyboardMarkup([[KeyboardButton("Tasdiqlayman")]]),
    )

    return RegisterStates.CONFIRM


def confirm(update: Update, context: CallbackContext) -> int:
    # db save (context.chat_data)
    update.message.reply_text("Siz muvaffaqiyatli royxatdan otdingiz")
    return ConversationHandler.END


def cancel_register(update: Update, context: CallbackContext) -> int:
    update.message.reply_text("Bekor qilindi")
    return ConversationHandler.END
