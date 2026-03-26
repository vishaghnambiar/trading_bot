# 🤖 Binance Futures Trading Bot

A Python CLI bot to place **MARKET** and **LIMIT** orders on Binance Futures Testnet (USDT-M) with interactive prompts, structured logging, and clean error handling.

---

## Setup

**1. Install dependencies**
```bash
pip install -r requirements.txt
```

**2. Get API keys**
- Register at [testnet.binancefuture.com](https://testnet.binancefuture.com)
- Go to API Management → Generate **HMAC-SHA256** key with `TRADE` + `USER_DATA` permissions

**3. Create `.env` in the project root**
```env
BINANCE_API_KEY=your_key_here
BINANCE_SECRET_KEY=your_secret_here
```

---

## How to Run

```bash
# Interactive mode (recommended)
python cli.py

# Or with direct CLI flags
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 95000
```

The bot is fully interactive — just follow the prompts:

```
Enter symbol     → BTCUSDT
Select side      → 1. BUY  2. SELL
Select type      → 1. MARKET  2. LIMIT
Enter quantity   → 0.002
Confirm order?   → y
```

---

## Example Output

```
📦 Order Response:
  Order ID     : 3422107960
  Status       : FILLED
  Qty Executed : 0.002
  Avg Price    : 87542.30

✅ Order placed successfully!
```

---

## Logs

All requests, responses, and errors are saved to `logs/trading_bot.log` automatically.

---

## Assumptions

- Binance Futures Testnet only (no real funds)
- Minimum order value: **$100** (use qty ≥ 0.002 for BTC)
- LIMIT orders use `timeInForce = GTC`
- Requires HMAC-SHA256 API keys
