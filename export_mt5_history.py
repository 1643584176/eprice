"""Export read-only XAUUSD M1 history from a locally logged-in MT5 terminal."""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


def parse_utc(value: str) -> datetime:
    """Parse YYYY-MM-DD or an ISO-8601 timestamp and normalize it to UTC."""
    text = value.strip()
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"invalid date/time: {value}") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def main() -> int:
    now = datetime.now(timezone.utc)
    parser = argparse.ArgumentParser(
        description="Export MT5 M1 bars to CSV (read-only; no orders are sent)."
    )
    parser.add_argument("--symbol", default="XAUUSD", help="MT5 symbol, including broker suffix if needed")
    parser.add_argument("--from", dest="date_from", type=parse_utc,
                        default=now - timedelta(days=365 * 5), help="UTC start (YYYY-MM-DD or ISO-8601)")
    parser.add_argument("--to", dest="date_to", type=parse_utc,
                        default=now, help="UTC end (YYYY-MM-DD or ISO-8601)")
    parser.add_argument("--output", type=Path, help="CSV path (default: data/raw/<symbol>_M1_<dates>.csv)")
    args = parser.parse_args()

    if args.date_from >= args.date_to:
        parser.error("--from must be earlier than --to")

    try:
        import MetaTrader5 as mt5
    except ImportError:
        print("Missing dependency. Install it with: py -m pip install MetaTrader5", file=sys.stderr)
        return 2

    if not mt5.initialize():
        print(f"Could not connect to MT5 terminal: {mt5.last_error()}", file=sys.stderr)
        print("Open the MT5 desktop terminal and log in to the demo account first.", file=sys.stderr)
        return 2

    try:
        account = mt5.account_info()
        if account is None:
            print(f"Could not read account status: {mt5.last_error()}", file=sys.stderr)
            return 2
        print(f"Connected server: {account.server}; login: {account.login}")
        symbol = args.symbol
        info = mt5.symbol_info(symbol)
        if info is None:
            candidates = mt5.symbols_get("*XAU*") or ()
            names = [item.name for item in candidates if "USD" in item.name.upper()]
            print(f"Symbol '{symbol}' was not found.", file=sys.stderr)
            if names:
                print("Available XAU/USD-like symbols: " + ", ".join(names), file=sys.stderr)
            else:
                print("No XAU symbols found. Check the broker's symbol list.", file=sys.stderr)
            return 2

        if not info.visible and not mt5.symbol_select(symbol, True):
            print(f"Could not enable symbol {symbol}: {mt5.last_error()}", file=sys.stderr)
            return 2

        rates = mt5.copy_rates_range(symbol, mt5.TIMEFRAME_M1, args.date_from, args.date_to)
        if rates is None:
            print(f"MT5 history request failed: {mt5.last_error()}", file=sys.stderr)
            return 2
        if len(rates) == 0:
            print("MT5 returned no M1 bars for this range.", file=sys.stderr)
            return 1

        output = args.output or Path("data/raw") / (
            f"{symbol}_M1_{args.date_from:%Y%m%d}_{args.date_to:%Y%m%d}.csv"
        )
        output.parent.mkdir(parents=True, exist_ok=True)
        columns = ("time", "open", "high", "low", "close", "tick_volume", "spread", "real_volume")
        timestamps = []
        with output.open("w", newline="", encoding="utf-8-sig") as handle:
            writer = csv.writer(handle)
            writer.writerow(("datetime_utc", "open", "high", "low", "close", "tick_volume", "spread", "real_volume"))
            for row in rates:
                stamp = int(row["time"])
                timestamps.append(stamp)
                dt = datetime.fromtimestamp(stamp, tz=timezone.utc)
                writer.writerow((dt.strftime("%Y-%m-%dT%H:%M:%SZ"), *(row[name].item() for name in columns[1:])))

        first = datetime.fromtimestamp(min(timestamps), tz=timezone.utc)
        last = datetime.fromtimestamp(max(timestamps), tz=timezone.utc)
        print(f"Saved {len(rates):,} M1 bars to: {output.resolve()}")
        print(f"Data range (UTC): {first:%Y-%m-%d %H:%M} .. {last:%Y-%m-%d %H:%M}")
        print("Note: available history depends on broker data and MT5's Max. bars in chart setting.")
        return 0
    finally:
        mt5.shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
