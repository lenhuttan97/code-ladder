from dataclasses import dataclass


@dataclass
class Settings:
    environment: str
    database_url: str


print("starting with", Settings("prod", "postgresql://app:s3cret@db/shop"))
