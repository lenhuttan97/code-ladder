# module: rule out databases by hard requirements, and keep the reason for each decision.
from dataclasses import dataclass


@dataclass(frozen=True)
class Needs:
    many_servers_write: bool = False
    relations_and_transactions: bool = True
    runs_without_a_server: bool = False
    data_may_be_lost: bool = False


def evaluate(needs):
    """Return {database: list of reasons against it}; an empty list means it is still in."""
    against = {"SQLite": [], "PostgreSQL": [], "MySQL": [], "document store": [], "Redis": []}
    if needs.many_servers_write:
        against["SQLite"].append("the file lives on one machine")
    if needs.runs_without_a_server:
        for name in ("PostgreSQL", "MySQL", "document store", "Redis"):
            against[name].append("needs a server process")
    if needs.relations_and_transactions:
        against["document store"].append("joins and foreign keys move into your code")
        against["Redis"].append("no joins, no foreign keys")
    if not needs.data_may_be_lost:
        against["Redis"].append("default persistence can lose the last writes")
    return against


def report(title, needs):
    print(title)
    for name, reasons in evaluate(needs).items():
        print(f"  {'keep' if not reasons else 'drop'} {name}" + "".join(f"; {r}" for r in reasons))
