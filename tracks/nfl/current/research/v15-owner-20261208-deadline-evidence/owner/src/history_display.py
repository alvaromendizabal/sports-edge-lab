"""Consistent labels for historical evidence coverage and actual provider work."""
def counters(history, paid):
    rows=[]
    def add(label, done, total):
        if isinstance(done,int) and isinstance(total,int) and total>=done>=0 and total:
            rows.append((label, f"{done:,}/{total:,}  ·  {total-done:,} left"))
    assessed=history.get("archive_rows_assessed")
    count=history.get("archive_rows_registered")
    if count:
        add("2025 archive rows examined", assessed, count)
        resolved=history.get("archive_resolved",0)
        rows.append(("Archive coverage", f"{resolved:,} resolved  ·  {max(0,(assessed or 0)-resolved):,} examined without complete evidence"))
        for market, values in sorted((history.get("by_market") or {}).items()):
            completed, total = values.get("done"), values.get("total")
            if isinstance(completed, int) and isinstance(total, int) and total >= completed:
                rows.append((f"2025 {market} evidence", f"{completed:,}/{total:,} resolved  ·  {total-completed:,} lack complete evidence"))
        if history.get("quote_mode")=="retained native archive":
            jobs = history.get("actionable_native_quote_jobs")
            if isinstance(jobs, int):
                rows.append(("Archive queue", f"{jobs:,} actionable native quote jobs"))
    if paid:
        rows.append(("Paid history", str(paid.get("phase") or "The Odds API")))
        add(str(paid.get("phase") or "Current operation"),paid.get("phase_done"),paid.get("phase_total"))
        if paid.get("probes_attempted"):
            rows.append(("Earlier-menu outcomes", f"{paid['probes_attempted']:,} completed attempts  ·  {paid.get('probes_completed',0):,} menus returned"))
        if paid.get("probe_candidates"):
            rows.append(("Candidates in current earlier-menu round",f"{paid['probe_candidates']:,} games"))
        if isinstance(paid.get("games_registered"),int) and isinstance(paid.get("market_rows_registered"),int):
            rows.append(("Paid cohort", f"{paid['games_registered']:,} games  ·  {paid['market_rows_registered']:,} fixture-markets"))
        if isinstance(paid.get("market_rows_paired"),int) and isinstance(paid.get("market_rows_unpaired"),int):
            rows.append(("Paid coverage",f"{paid['market_rows_paired']:,} with a pair  ·  {paid['market_rows_unpaired']:,} without a pair"))
        if isinstance(paid.get("wire_requests"),int):
            cap=paid.get("wire_budget")
            limit=f"/{cap:,}" if isinstance(cap,int) else ""
            rows.append(("Paid requests",f"{paid['wire_requests']:,}{limit} HTTP  ·  {paid.get('cache_hits',0):,} cache hits  ·  {paid.get('transport_failures',0):,} failed attempts"))
        if paid.get("stop_reason"):
            rows.append(("Paid work disposition",str(paid["stop_reason"])))
    return rows


def heartbeat_fields(history, paid):
    """Describe only measured progress in the currently running historical operation."""
    if paid.get('phase'):
        d = {'substage': paid['phase']}
        if paid.get('phase_total') is not None:
            completed, total = paid['phase_done'], paid['phase_total']
            d.update(done=completed,total=total,remaining=max(0,total-completed))
        return d
    if not history.get('registered'):
        return {}
    assessed, total = history.get('archive_rows_assessed'), history.get('archive_rows_registered')
    d = {'substage': history['stage']}
    if isinstance(assessed,int) and isinstance(total,int):
        d.update(done=assessed,total=total,remaining=max(0,total-assessed))
    for source, target in (('new','new'),('reused','reused'),('blocked','blocked'),
                           ('cooling_down','deferred'),('remaining','queue'),('reason','source_wait'),
                           ('ready','source_ready'),('request_calls','source_wire_requests'),
                           ('next_game','source_job'),('next_market','source_market')):
        if source in history:
            d[target]=history[source]
    return d
