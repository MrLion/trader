"""Legacy synthetic-trade filtering used by portfolio CLI tools.

These heuristics preserve existing behavior; they are not a general
classification of invalid trades or the engine's test-event policy.
"""

def is_legacy_test_trade(trade: dict) -> bool:
    """Detect test trades using metadata patterns."""
    meta = trade.get('_meta', {})
    ticker = trade.get('ticker', '')
    price = trade.get('entry_price', 0)

    # Explicit test mode flag
    if meta.get('test_mode'):
        return True

    # Known test pattern: AAPL at exactly $150.00 (synthetic test price)
    if ticker == 'AAPL' and price == 150.0:
        return True

    # Known test patterns in validation failures
    if meta.get('validation_failed'):
        if ticker in ('MSFT', 'GOOGL', 'STOCK0', 'STOCK1', 'STOCK2'):
            return True
    return False

