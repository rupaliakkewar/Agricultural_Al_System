import os

# Get the main project folder
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Application Secret Key
SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "agricultural_ai_secret"
)

# MongoDB Connection URL
MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017/"
)

# MongoDB Database Name
DATABASE_NAME = os.getenv(
    "DATABASE_NAME",
    "AgriculturalAI"
)

# Display configuration
print("Configuration Loaded Successfully!")
print("Database Name:", DATABASE_NAME)