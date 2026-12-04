from telegram.ext import (
    Updater,
    CommandHandler,
    ConversationHandler,
    MessageHandler,
    Filters,
    CallbackQueryHandler,
)

from config import settings, RegisterStates
from handlers import (
    start,
    start_register,
    set_name,
    set_age,
    set_photo,
    set_location,
    set_phone,
    confirm,
    cancel_register,
    check_subscription_handler,
)


def main() -> None:
    updater = Updater(settings.TOKEN)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(
        CallbackQueryHandler(check_subscription_handler, pattern="check_subscription")
    )

    dispatcher.add_handler(
        handler=ConversationHandler(
            entry_points=[
                MessageHandler(
                    filters=Filters.text("Ro'yxatdan o'tish"), callback=start_register
                )
            ],
            states={
                RegisterStates.NAME: [
                    MessageHandler(filters=Filters.text, callback=set_name)
                ],
                RegisterStates.AGE: [
                    MessageHandler(filters=Filters.text, callback=set_age)
                ],
                RegisterStates.PHOTO: [
                    MessageHandler(filters=Filters.photo, callback=set_photo)
                ],
                RegisterStates.LOCATION: [
                    MessageHandler(filters=Filters.location, callback=set_location)
                ],
                RegisterStates.PHONE: [
                    MessageHandler(filters=Filters.contact, callback=set_phone)
                ],
                RegisterStates.CONFIRM: [
                    MessageHandler(
                        filters=Filters.text("Tasdiqlayman"), callback=confirm
                    )
                ],
            },
            fallbacks=[
                MessageHandler(
                    filters=Filters.text("Bekor qilish"), callback=cancel_register
                ),
                MessageHandler(
                    filters=Filters.text("Qayta boshlash"), callback=start_register
                ),
            ],
        )
    )

    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()
