# MC Stock Charts Scraper

Daily and historical modes are provided by one script, `scripts/mcstock_scraper.py`.
The former historical scraper was merged into this command.

Requires `MCSTOCK_USER` and `MCSTOCK_PASS` in the environment or local `.env`.

## Daily report

```bash
python3 scripts/mcstock_scraper.py --mode single
python3 scripts/mcstock_scraper.py --mode single --date 2026-04-06
```

## Historical reports

```bash
python3 scripts/mcstock_scraper.py --mode historical --start 2026-04-01 --end 2026-04-30
```

Historical mode requires both date bounds. It emits weekly ticker membership
for date-aware backtests. Daily mode emits trade ideas; the formats differ.
Use `--help` for current options rather than the removed script's flags.

See [Backtesting Guide](../BACKTESTING_GUIDE.md) and
[Watchlist Manager](watchlist_manager.md).
