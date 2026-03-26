import os
from pathlib import Path
from dotenv import load_dotenv
from bot.client import BinanceClient
from bot.orders import place_order
from bot.validators import validate_inputs

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

def print_banner():
    print("""
╔══════════════════════════════════════╗
║     Binance Futures Trading Bot      ║
║         Testnet (USDT-M)             ║
╚══════════════════════════════════════╝
""")

def prompt_choice(prompt, choices):
    while True:
        print(f"\n{prompt}")
        for i, c in enumerate(choices, 1):
            print(f"  {i}. {c}")
        val = input("Enter number: ").strip()
        if val.isdigit() and 1 <= int(val) <= len(choices):
            return choices[int(val) - 1]
        print("❌ Invalid choice. Please try again.")

def prompt_text(prompt, validator=None):
    while True:
        val = input(f"{prompt}: ").strip()
        if not val:
            print("❌ This field cannot be empty.")
            continue
        if validator:
            error = validator(val)
            if error:
                print(f"❌ {error}")
                continue
        return val

def validate_quantity(val):
    try:
        if float(val) <= 0:
            return "Quantity must be greater than 0"
    except ValueError:
        return "Quantity must be a valid number"

def validate_price(val):
    try:
        if float(val) <= 0:
            return "Price must be greater than 0"
    except ValueError:
        return "Price must be a valid number"

def print_response(response: dict):
    print("\n📦 Order Response:")
    print(f"  Order ID     : {response.get('orderId', 'N/A')}")
    print(f"  Symbol       : {response.get('symbol', 'N/A')}")
    print(f"  Status       : {response.get('status', 'N/A')}")
    print(f"  Side         : {response.get('side', 'N/A')}")
    print(f"  Type         : {response.get('type', 'N/A')}")
    print(f"  Qty Ordered  : {response.get('origQty', 'N/A')}")
    print(f"  Qty Executed : {response.get('executedQty', 'N/A')}")
    print(f"  Avg Price    : {response.get('avgPrice', 'N/A')}")

def main():
    print_banner()

    # Load keys
    api_key = os.getenv("BINANCE_API_KEY")
    secret_key = os.getenv("BINANCE_SECRET_KEY")
    if not api_key or not secret_key:
        print("❌ API keys not found. Check your .env file.")
        return

    while True:
        # Collect inputs interactively
        symbol = prompt_text("Enter symbol (e.g. BTCUSDT)",
                             lambda v: None if v.isalpha() else "Symbol must be letters only (e.g. BTCUSDT)")
        symbol = symbol.upper()

        side = prompt_choice("Select side:", ["BUY", "SELL"])
        order_type = prompt_choice("Select order type:", ["MARKET", "LIMIT"])
        quantity = prompt_text("Enter quantity (min ~0.002 for BTC)", validate_quantity)

        price = None
        if order_type == "LIMIT":
            price = prompt_text("Enter limit price (USDT)", validate_price)

        # Summary confirmation
        print("\n📋 Order Summary:")
        print(f"  Symbol : {symbol}")
        print(f"  Side   : {side}")
        print(f"  Type   : {order_type}")
        print(f"  Qty    : {quantity}")
        if price:
            print(f"  Price  : {price}")

        confirm = input("\n✅ Confirm order? (y/n): ").strip().lower()
        if confirm != "y":
            print("⚠️  Order cancelled.")
        else:
            try:
                client = BinanceClient(api_key, secret_key)
                response = place_order(
                    client,
                    symbol=symbol,
                    side=side,
                    order_type=order_type,
                    quantity=quantity,
                    price=price,
                )
                if "orderId" in response:
                    print_response(response)
                    print("\n✅ Order placed successfully!")
                else:
                    print(f"\n❌ Order failed: {response.get('msg', 'Unknown error')}")
            except Exception as e:
                print(f"\n❌ Error: {e}")

        again = input("\n🔄 Place another order? (y/n): ").strip().lower()
        if again != "y":
            print("\n👋 Goodbye!")
            break

if __name__ == "__main__":
    main()