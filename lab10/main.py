from pathlib import Path

from models import Laptop, Product, PC, Printer
from db_config import db_config

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse, FileResponse
from tortoise.contrib.starlette import register_tortoise

import uvicorn


app = Starlette()

register_tortoise(
    app,
    config=db_config,
    generate_schemas=False
)


@app.route("/data", methods=["GET"])
async def list_all(_: Request) -> JSONResponse:
    p = Product.filter(printers__type__icontains="matrix")

    products = await p.values(
        "id",
        product__maker="maker",
        product__type="type"
    )

    return JSONResponse({"products": products})


@app.route("/", methods=["GET"])
async def homepage(request: Request):
    return FileResponse(
        Path(__file__).with_name("index.html")
    )


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=5000
    )
