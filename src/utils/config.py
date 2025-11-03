from decouple import config

class Config:
    SECRET_KEY = config("SECRET_KEY")


class DevelopmentConfig:
    DEBUG = True
    PGSQL_HOST = "localhost"
    PGSQL_PORT = 5432
    PGSQL_USER = "pyrhon_flask"
    PGSQL_PASSWORD = "mysecretpassword"
    PGSQL_DATABASE = "Proyecto"


config = {
    "development" : DevelopmentConfig
}
