from fastapi.responses import JSONResponse


class SRException(Exception):
    pass


def exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"error": "server_error"}
    )


def register_exception_handlers(app):
    app.add_exception_handler(SRException, exception_handler)
