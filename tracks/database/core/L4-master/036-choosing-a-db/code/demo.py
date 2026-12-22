from requirements import Needs, report

report("note app on a phone", Needs(runs_without_a_server=True))
report("online shop, three web servers", Needs(many_servers_write=True))
report("cache for product pages", Needs(
    many_servers_write=True, relations_and_transactions=False, data_may_be_lost=True))
