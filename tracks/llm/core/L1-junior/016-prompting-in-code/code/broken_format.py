import sys

sys.tracebacklimit = 0

template = 'Trả về JSON dạng {"label": "..."} cho cửa hàng {shop}.'
print(template.format(shop="Nắng"))
