"""Custom errors + one place that turns them into clean JSON responses."""
import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

log = logging.getLogger(__name__)


class NotFoundError(Exception):          # -> 404
    pass


class ConflictError(Exception):          # -> 409 (duplicate, already used, etc.)
    pass


class BusinessRuleError(Exception):      # -> 422 (valid JSON, but breaks a rule)
    pass


def _error(status: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": code, "message": message})


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(NotFoundError)
    async def not_found(_: Request, exc: NotFoundError):
        log.warning("Not found: %s", exc)
        return _error(404, "NOT_FOUND", str(exc))

    @app.exception_handler(ConflictError)
    async def conflict(_: Request, exc: ConflictError):
        log.warning("Conflict: %s", exc)
        return _error(409, "CONFLICT", str(exc))

    @app.exception_handler(BusinessRuleError)
    async def rule(_: Request, exc: BusinessRuleError):
        log.warning("Business rule failed: %s", exc)
        return _error(422, "BUSINESS_RULE", str(exc))

    @app.exception_handler(RequestValidationError)
    async def bad_input(_: Request, exc: RequestValidationError):
        details = [f"{'.'.join(map(str, e['loc'][1:]))}: {e['msg']}" for e in exc.errors()]
        log.warning("Bad input: %s", details)
        return JSONResponse(status_code=400,
                            content={"error": "BAD_REQUEST", "message": "Invalid input", "details": details})

    @app.exception_handler(Exception)
    async def unexpected(_: Request, exc: Exception):
        log.exception("Unexpected error")   # prints full stack trace to console
        return _error(500, "INTERNAL_ERROR", "Something went wrong")
