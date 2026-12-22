from requirements import Needs, evaluate

CASES = {
    "point of sale in one shop, no network": Needs(runs_without_a_server=True),
    "booking site, five web servers": Needs(many_servers_write=True),
    "login sessions, users may log in again": Needs(
        many_servers_write=True, relations_and_transactions=False, data_may_be_lost=True),
}

if __name__ == "__main__":
    for title, needs in CASES.items():
        print(title, "->", [name for name, reasons in evaluate(needs).items() if not reasons])
