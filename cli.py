import argparse
from orders import place_order
from logger import setup_logger

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

print("\n=== ORDER REQUEST ===")
print(vars(args))

order = place_order(
    symbol=args.symbol,
    side=args.side,
    order_type=args.type,
    quantity=args.quantity,
    price=args.price
)

if order:
    print("\n=== ORDER SUCCESS ===")
    print(order)
else:
    print("\n❌ Order Failed")