from pydantic_settings import BaseSettings
db="postgres"
user="postgres"
password="root"
host="localhost"
port="5433"
class Settings:
    db_url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/"
    key = "random_secret_key"
    alg = "HS256"
    token_expire_minutes = 30


settings = Settings()
