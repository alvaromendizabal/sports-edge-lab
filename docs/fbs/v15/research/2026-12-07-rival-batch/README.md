# Exact-cutoff rival quote check

On December 7, the Kalshi batch candlestick endpoint returned all 24 requested contracts in ten successful calls. None had a native candle ending at the verified T−15 second. These 24 spread or total selections retain their prior proof status.

The input was the 24 most recent complete 2026 menus with a single unresolved rival, ordered by cutoff, game ID, and market descending. Each request included the six minutes before and one minute after cutoff. Only a real candle ending exactly at cutoff could supply a new pair. The selection used no scores or model sides.

[Request URLs, cutoffs, HTTP statuses and receipt hashes](requests.json) · [All unresolved rivals](../../current/rival-quote-gaps.csv.gz)
