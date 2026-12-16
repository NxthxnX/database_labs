from pyramid.view import view_config
from models import *


@view_config(renderer="templates/index.pt")
def index_view(request):
    return {}


@view_config(renderer="templates/pc.pt", name="pc")
def pc_view(request):
    pcs = list(PC.select())

    for pc in pcs:
        print(pc, flush=True)
        pc.m2 = pc.m + '+view'

    return {"pcs": pcs}


@view_config(renderer="templates/product.pt", name="product")
def product_view(request):
    return {"products": Product.select()}


@view_config(renderer="templates/laptop.pt", name="laptop")
def laptop_view(request):
    return {"laptops": Laptop.select()}


@view_config(renderer="templates/printer.pt", name="printer")
def printer_view(request):
    return {"printers": Printer.select()}
