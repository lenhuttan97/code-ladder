from settings import ConfigError, load

good = {"APP_ENV": "dev", "DATABASE_URL": "postgresql://app:s3cret@localhost/shop", "DEBUG": "true"}
print(load(good))

try:
    load({"APP_ENV": "prod", "PORT": "80a", "DEBUG": "true"})
except ConfigError as error:
    print("ConfigError:", error)
