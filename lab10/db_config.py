import os

db_config = {
    "connections": {
        "default": {
            "engine": "tortoise.backends.asyncpg",
            "credentials": {
                "database": os.environ["PGDATABASE"],
                "host": os.environ["PGHOST"],
                "password": os.environ["PGPASSWORD"],
                "port": int(os.environ.get("PGPORT", 5432)),
                "user": os.environ["PGUSER"],
                "ssl": False,
                "max_inactive_connection_lifetime": 3,
            }
        }
    },
    "apps": {
        "models": {
            "models": ["models"],
            "default_connection": "default",
        }
    },
}
