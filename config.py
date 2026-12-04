import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    TOKEN = os.getenv("TOKEN")


class RegisterStates:
    NAME, AGE, PHOTO, LOCATION, PHONE, CONFIRM = range(6)


CHANNELS = [
    {
        "chat_id": "@ns_test_channel",
        "url": "https://t.me/ns_test_channel",
        "name": "NS - TEST",
    },
    {
        "chat_id": "@ns_test_channel",
        "url": "https://t.me/ns_test_channel",
        "name": "NS - TEST",
    },
]


settings = Settings()
