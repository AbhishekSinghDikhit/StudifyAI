import base64
import json
import logging
import os

import firebase_admin
from firebase_admin import auth, credentials
from dotenv import load_dotenv

load_dotenv()

firebase_b64 = os.getenv("FIREBASE_CONFIG_B64")
if not firebase_admin._apps:
    if firebase_b64:
        firebase_json = json.loads(base64.b64decode(firebase_b64).decode())
        firebase_admin.initialize_app(credentials.Certificate(firebase_json))
    else:
        firebase_admin.initialize_app()


def verify_token(id_token):
    try:
        return auth.verify_id_token(id_token)
    except (auth.InvalidIdTokenError, ValueError):
        logging.info("Invalid Firebase ID token")
        return None
