"""App entry point: logging setup + error handlers + routes."""
import logging

from fastapi import FastAPI

from app.errors import register_error_handlers
from app.routes import router

logging.basicConfig(
    level=logging.INFO, #shows info, warning and err
    format="%(asctime)s %(levelname)-7s [%(name)s] %(message)s",
)

app = FastAPI(title="Interview?")
register_error_handlers(app)
app.include_router(router)

# main -> models -> routes -> services -> repo -> routes