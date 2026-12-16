from peewee import *

db = SqliteDatabase('my.db')


class PC(Model):
    code = IntegerField(primary_key=True)
    model = CharField()
    speed = SmallIntegerField()
    ram = SmallIntegerField()
    hd = FloatField()
    cd = CharField()
    price = DecimalField()

    class Meta:
        database = db
        table_name = 'PC'

    def new_model(self):
        return self.model + '+model'

    m = property(new_model)


class Product(Model):
    model = CharField(max_length=50, primary_key=True)
    maker = CharField(max_length=50)
    type = CharField(max_length=50)

    class Meta:
        database = db
        table_name = 'Product'


class Laptop(Model):
    code = IntegerField(primary_key=True)
    model = CharField(max_length=50)
    speed = SmallIntegerField()
    ram = SmallIntegerField()
    hd = FloatField()
    price = DecimalField()
    screen = SmallIntegerField()

    class Meta:
        database = db
        table_name = 'Laptop'


class Printer(Model):
    code = IntegerField(primary_key=True)
    model = CharField(max_length=50)
    color = CharField(max_length=1)
    type = CharField(max_length=10)
    price = DecimalField()

    class Meta:
        database = db
        table_name = 'Printer'
