from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


class SRException(Exception):
    pass


class SRRequestValidationError(Exception):
    def __init__(self, field, message):
        super().__init__(field, message)
        self.field = field
        self.message = message


class SRValueError(ValueError):
    def __init__(self, *args, **kwargs):
        super().__init__(*args)
        self.field = kwargs["field"]


def exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"error": "server_error"}
    )

def validate_exc_handler(request, exc):
    detail = {}
    for error in exc.errors():
        ctx_error = error.get("ctx", {}).get("error")
        if ctx_error:
            key = ".".join(list(error["loc"]) + [ctx_error.field])
            detail[key] = str(ctx_error)
        else:
            key = ".".join(error["loc"])
            detail[key] = error["msg"]

    return JSONResponse(
        status_code=400,
        content={"error": "validate_fail", "detail": detail}
    )

def validate_custom_exc_handler(request, exc):
    detail = {exc.field: exc.message}
    return JSONResponse(
        status_code=400,
        content={"error": "validate_fail", "detail": detail}
    )

def register_exception_handlers(app):
    app.add_exception_handler(SRException, exception_handler)
    app.add_exception_handler(RequestValidationError, validate_exc_handler)
    app.add_exception_handler(SRRequestValidationError, validate_custom_exc_handler)
