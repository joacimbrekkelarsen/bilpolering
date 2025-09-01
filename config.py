import os
from dotenv import load_dotenv

# Last inn .env-filen
load_dotenv()

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Flask
    SECRET_KEY = os.getenv("SECRET_KEY", "bytt_til_noe_sikkert")

    # Database
    # Hvis DATABASE_URL finnes i .env (f.eks. Render/Postgres), brukes den
    # Ellers brukes lokal SQLite i data/site.db
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///" + os.path.join(basedir, "data", "site.db")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # E-post (valgfritt)
    MAIL_SERVER = os.getenv("MAIL_SERVER")
    MAIL_PORT = int(os.getenv("MAIL_PORT", 587))
    MAIL_USE_TLS = os.getenv("MAIL_USE_TLS", "true").lower() in ["true", "1", "yes"]
    MAIL_USERNAME = os.getenv("MAIL_USERNAME")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")
    MAIL_DEFAULT_SENDER = os.getenv("MAIL_DEFAULT_SENDER")
