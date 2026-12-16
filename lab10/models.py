from tortoise import fields, models


class Product(models.Model):
    id = fields.CharField(max_length=50, pk=True)
    maker = fields.CharField(max_length=50)
    type = fields.CharField(max_length=50)

    class Meta:
        table = "product"


class Laptop(models.Model):
    id = fields.IntField(pk=True)

    product = fields.ForeignKeyField(
        "models.Product",
        related_name="laptops",
        db_constraint=False
    )

    speed = fields.SmallIntField()
    ram = fields.SmallIntField()
    hd = fields.FloatField()
    price = fields.DecimalField(10, 2)
    screen = fields.SmallIntField()

    class Meta:
        table = "laptop"

class PC(models.Model):
    id = fields.IntField(pk=True)

    product = fields.ForeignKeyField(
        'models.Product',
        related_name='pcs'
    )

    speed = fields.SmallIntField()
    ram = fields.SmallIntField()
    hd = fields.FloatField()
    cd = fields.CharField(max_length=10)
    price = fields.DecimalField(10, 2)

    class Meta:
        table = "pc"

class Printer(models.Model):
    id = fields.IntField(pk=True)

    product = fields.ForeignKeyField(
        'models.Product',
        related_name='printers'
    )

    color = fields.CharField(max_length=1)
    type = fields.CharField(max_length=10)
    price = fields.DecimalField(10, 2)

    class Meta:
        table = "printer"
