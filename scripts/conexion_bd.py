"""Datos de conexión para los scripts: se leen de DATABASE_URL, nunca del código."""
import os
import sys
from urllib.parse import unquote, urlparse


def leer_config():
    url = urlparse(os.environ.get("DATABASE_URL", ""))
    if not url.hostname:
        sys.exit("Falta la variable DATABASE_URL")
    return {
        "host": url.hostname,
        "port": url.port or 5432,
        "database": url.path.lstrip("/"),
        "user": unquote(url.username or ""),
        "password": unquote(url.password or ""),
    }


DB_CONFIG = leer_config()
