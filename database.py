from pymongo import MongoClient
from pymongo.errors import PyMongoError

from config import MONGO_URI, DATABASE_NAME


client = None
db = None


def connect_database():

    global client, db

    try:

        client = MongoClient(
            MONGO_URI,
            serverSelectionTimeoutMS=3000
        )

        client.admin.command("ping")

        db = client[DATABASE_NAME]

        print("MongoDB Connected Successfully!")

        return True

    except PyMongoError as error:

        print("MongoDB Connection Error:", error)

        client = None
        db = None

        return False


def get_database():

    global db

    if db is None:

        if not connect_database():
            return None

    return db


def close_database():

    global client, db

    if client is not None:

        client.close()

        client = None
        db = None