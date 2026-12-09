"""Owner-facing roadmap, append-only transition journal and readable live counters."""
import json
from history_display import counters as history_counters
import threading
import time
from datetime import datetime, timezone

PLAN = (
    ("Recover", (("owner", "Locate owner and verify launch scope"), ("restore", "Restore verified return and checkpoints"), ("rules", "Verify pinned rulebooks"))),
    ("Establish targets", (("archive", "Replay archived native selections"), ("inputs", "Verify schedule seed, source and validation inputs"), ("schedule", "Refresh official fixture census"))),
    ("Issue previews", (("reprice", "Reprice original forecasts on matching contracts"), ("previews", "Capture Kalshi purchase pairs and reprice saved score forecasts"), ("promoted_primary", "Issue the highest-accuracy reviewed winner, spread and total policies"))),
    ("Recover evidence", (("cutoff_quotes", "Update five-day, one-day and one-hour subscription snapshots"), ("native", "Recover pregame snapshots and paired contracts"), ("history", "Finish prior-season quote and grading queues"), ("close", "Refresh fixture status and seal target manifest"))),
    ("Grade", (("grade", "Grade observed and certified contracts"), ("epa", "Evaluate preseason EPA"), ("boards", "Reconcile fixture and forward boards"), ("season_catalog", "Reconcile all official games, provider events and native listings"), ("fits", "Verify chronological model and team fits"), ("compact", "Replay compact challenger"), ("transfer", "Grade registered transfer"), ("multiyear", "Grade multiyear forecast"))),
    ("Check policies", (("leaders_forward", "Grade frozen independent forward picks"), ("saved_weekly", "Evaluate saved weekly rules"), ("policy_audit", "Compare saved settings, ablations and cross-sport votes"), ("qb_error", "Evaluate quarterback error correction"), ("qb", "Evaluate quarterback model"), ("native_curve", "Evaluate native price curve"), ("fbs_pool", "Evaluate registered FBS pool"), ("close_gate", "Evaluate registered close-game rule"))),
    ("Publish", (("checkpoint", "Preserve science and native evidence"), ("scorecard", "Reconcile three-market results and task counts"), ("subscription_ensembles", "Validate direct family votes and weekly market offsets"), ("archive_representatives", "Validate four registered archived-family policies"), ("opponent_scores", "Validate weekly opponent-adjusted score models"), ("menu_consensus", "Validate alternate Kalshi prices on the same contracts"), ("quote_timing", "Validate earlier paid prices against the selected cutoff pair"), ("weekly_experts", "Aggregate archived opinions with weekly evidence"), ("probability_stack", "Fit weekly probability blends from earlier settlements"), ("schedule_heads", "Validate three cross-sport schedule model heads"), ('source_confidence', 'Reprice saved directions by confidence in the same Kalshi contract'), ('team_residual', 'Calibrate each team using outcomes settled before the weekly lock'), ('airport_taf', 'Validate dated airport forecasts with held-season score predictions'), ('points_prior', 'Test preseason point errors on matched spreads and totals'), ('late_receivers', 'Test FBS frozen calibration and NBA playoff score methods'), ('joint_scores', 'Validate alternate spread and total prices jointly'), ('drive_profile', 'Validate opponent-adjusted play-style forecasts'), ("registered_receivers", "Replay registered challenger programs on current contracts"), ("paired_review", "Compare every played contract with the weekly policy, fixed reference and control"), ("cutoff_ranks", "Compare models on the same contracts at five forecast cutoffs"), ("coverage_books", "Audit every fixture and source time at four deadlines"), ("complete_models", "Rank models on all available pregame contracts"), ("frontier_trials", "Validate new model variants and all-game forecasts"), ("winner_tickets", "Compare both purchasable winner tickets against the same prices"), ("empirical_errors", "Fit score-error distributions and grade earlier-settled strategies"), ("projection_sources", "Verify primary score-model identity and the independent reviewed picks"), ("project", "Verify strict validation, fixture census and weekly publication"), ("return", "Write and verify return"))),
)
STEPS = [(key, stage, label, s, i, len(group)) for s, (stage, group) in enumerate(PLAN, 1)
         for i, (key, label) in enumerate(group, 1)]
def stamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def meter(done, total):
    filled = round(14 * min(done, total) / total) if total else 0
    return "━" * filled + "·" * (14 - filled)

class RunProgress:
    def __init__(self, mode="pretty"):
        self.mode = mode
        self.lock = threading.RLock()
        self.cursor = -1
        self.completed = 0
        self.started = time.monotonic()
        self.events = []
        self.path = None
        self.units = None
        self.closed = False
        self.aborted = False
        self.sample_start = None
        self.unit_eta = None
        self.last_counts = {}
        self.samples = {}
        self.reported = {}
        if mode == "pretty":
            print("NFL V15  │  OWNER RUN\n" + "\n".join(
                f"  {n}/{len(PLAN)}  {name}  ·  {len(group)} substages\n" + "\n".join(
                    f"        {i}/{len(group)}   {label}" for i,(_,label) in enumerate(group,1))
                for n,(name,group) in enumerate(PLAN,1)
            ) + f"\n  {len(STEPS)} total steps  ·  live counters below", flush=True)
        self.emit("plan", [{"stage": name, "steps": [label for _,label in group]} for name,group in PLAN])

    def attach(self, folder):
        with self.lock:
            self.path = folder / "progress-events.jsonl"
            with self.path.open("x", encoding="utf-8") as stream:
                for event in self.events:
                    stream.write(json.dumps(event, ensure_ascii=False) + "\n")

            self.render_dashboard()

    def render_dashboard(self):
        if self.path:
            from owner_run_view import write
            write(self.path.parent/"progress.html",PLAN,self.events)

    def view(self):
        with self.lock:
            key, stage, label, s, i, n = STEPS[max(0, self.cursor)]
            earlier_stages = sum(len(group) for _,group in PLAN[:s-1])
            stage_done = min(n, max(0, self.completed-earlier_stages))
            completed_stages = s-1+int(stage_done==n)
            return dict(completed_stages=completed_stages,remaining_stages=len(PLAN)-completed_stages,
                        completed_in_stage=stage_done,remaining_in_stage=n-stage_done,stage=stage, stage_index=s, stage_total=len(PLAN), step=label,
                        step_id=key, step_index=i, steps_in_stage=n, completed_steps=self.completed,
                        total_steps=len(STEPS), remaining_steps=len(STEPS)-self.completed,
                        percent_complete=round(100*self.completed/len(STEPS),1), concurrent_counters=dict(self.last_counts),
                        next_substage=STEPS[self.cursor+1][2] if self.cursor+1<len(STEPS) else None,
                        elapsed_seconds=round(time.monotonic()-self.started), units=self.units,
                        complete=self.closed, failed=self.aborted)

    def emit(self, kind, detail=None):
        event = dict(utc=stamp(), event=kind, **self.view())
        if detail is not None:
            event["detail"] = detail
        self.events.append(event)
        if self.path:
            with self.path.open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(event, ensure_ascii=False) + "\n")
        self.render_dashboard()
        if self.path:
            from t15_support import atomic
            latest=dict(event)
            finished = {e['step_id'] for e in self.events if e['event'] in ('step_done','complete')}
            latest['stage_plan']=[dict(stage=s,total_substages=len(g),done=sum(k in finished for k,_ in g)) for s,g in PLAN]
            atomic(self.path.parent/'progress-live.json',json.dumps(latest,sort_keys=True,ensure_ascii=False).encode())
        if self.mode == "json":
            if kind != "live_counts":
                print(json.dumps(event, ensure_ascii=False), flush=True)
        elif kind=="step_done" and self.units and self.reported.get((self.cursor,self.units['name']),(None,))[0]!=self.units['done']:
            u=self.units
            print(f"  {u['name']:<15} {u['done']:,}/{u['total']:,}  ·  {u['left']:,} left", flush=True)
        elif kind in ("start","complete","failure"):
            marker = {"start":"›","complete":"✓","failure":"!"}[kind]
            print(f"\n{marker} {event['stage_index']}/{len(PLAN)} {event['stage']}  │  "
                  f"{event['step_index']}/{event['steps_in_stage']} {event['step']}\n"
                  f"  {meter(self.completed,len(STEPS))}  {self.completed}/{len(STEPS)} steps complete"
                  f"  ·  {event['percent_complete']}%  ·  {len(STEPS)-self.completed} left  ·  {event['utc']}"
                  f"\n  Stage total      {event['completed_in_stage']}/{event['steps_in_stage']} complete"
                  f"  ·  {event['remaining_in_stage']} left in {event['stage']}"
                  + (f"\n  Next             {event['next_substage']}" if event["next_substage"] and kind=="start" else "") +
                  (f"  ·  {detail}" if detail else ""), flush=True)

    def begin(self, key):
        with self.lock:
            if self.cursor + 1 >= len(STEPS) or STEPS[self.cursor + 1][0] != key:
                raise ValueError(f"Unexpected owner roadmap transition to {key}")
            if self.cursor >= 0:
                self.completed += 1
                self.emit("step_done")
            self.cursor += 1
            self.last_counts = {}
            self.sample_start = None
            self.unit_eta = None
            self.units = None
            self.emit("start")

    def count(self, name, done, total):
        if not 0 <= done <= total:
            raise ValueError("Invalid progress counter")
        with self.lock:
            now = time.monotonic()
            previous = self.samples.get((self.cursor,name))
            if previous is None or previous[:2] != (name,total) or done < previous[2]:
                self.samples[self.cursor,name] = (name,total,done,now)
                self.unit_eta = None
            elif now-previous[3] >= 5 and done>previous[2]:
                self.unit_eta = round((total-done)*(now-previous[3])/(done-previous[2]))
            else:
                self.unit_eta = self.last_counts.get(name,{}).get("measured_eta_seconds")
            self.units = dict(name=name, done=done, total=total, left=total-done, measured_eta_seconds=self.unit_eta)
            self.last_counts[name]=dict(self.units)
            old=self.reported.get((self.cursor,name))
            if total and (not old or (done!=old[0] and (done==total or now-old[1]>=5))):
                self.reported[self.cursor,name]=(done,now)
                self.emit('counter',self.units)
                if self.mode=='pretty':
                    pct=100*done/total if total else 100
                    print(f"  {name:<24} {meter(done,total)}  {done:,}/{total:,}  ·  {pct:.0f}%  ·  {total-done:,} left",flush=True)

    def finish(self, proof, remaining=None):
        with self.lock:
            if self.cursor != len(STEPS)-1 or self.closed:
                raise ValueError("Incomplete owner roadmap")
            self.completed += 1
            self.closed = True
            self.emit("complete")
            if self.mode=="pretty":
                state=proof["invocation_tasks"]
                print(f"  Run finished  ·  {self.completed}/{len(STEPS)} substages  ·  {state['failed']} execution failures"
                      f"  ·  {state['blocked']} source or input gaps  ·  {state['deferred']} deferred tasks",flush=True)
            self.show_tasks("Invocation", proof["invocation_tasks"])
            self.show_tasks("Science", proof["scientific_tasks"])
            self.show_tasks("History", proof["historical_tasks"])
            if remaining and remaining.get('source_dispositions'):
                record=remaining['source_dispositions']
                self.emit('source_dispositions',record)
                if self.mode=='pretty':
                    print(f"  Source records   {record['registered_source_records']:,}/{record['registered_source_records']:,} reviewed"
                          f"  ·  {record['already_graded_by_verified_source']:,} have a verified observed grade"
                          f"  ·  {record['observed_grade_unavailable']:,} lack a grade  ·  public/source-task-dispositions.csv",flush=True)
            if remaining and remaining.get('weekly_validation'):
                self.emit("validation",remaining['weekly_validation'])
                if self.mode=="pretty":
                    print("  2026 weekly validation  ·  latest eligible contract at or before T−15",flush=True)
                    for row in remaining['weekly_validation']:
                        n=row['graded']
                        accuracy=f"{row['correct']/n:.1%}" if n else "ungraded"
                        print(f"    {row['market']:<7} {row['population']:<23} {row['correct']}/{n} ({accuracy})"
                              f"  ·  Kalshi {row['control_correct']}/{n}  ·  {row['additional_correct_for_70']} more for 70%",flush=True)
            if remaining and remaining.get('coverage'):
                self.emit('graded_coverage',remaining['coverage'])
                if self.mode=='pretty':
                    print('  Historical fixture census  ·  all assessed rows have an outcome or an evidence reason',flush=True)
                    for row in remaining['coverage']:
                        print(f"    {row['season']} {row['market']:<7}  {row['rows']}/{row['rows']} examined"
                              f"  ·  {row['graded']}/{row['rows']} graded  ·  {row['rows']-row['graded']} ungraded",flush=True)
            if remaining and remaining['counts']:
                self.emit("open_sources", remaining)
                if self.mode == "pretty":
                    print("  Native exact quote recovery  ·  source gaps by market  ·  remaining-work.json",flush=True)
                    for row in remaining["counts"]:
                        print(f"    {row['season']} {row['market']:<7} {row['rows']:>3}  ·  "
                              +str(row['reason']).replace('_',' ')[:150],flush=True)

    def fail(self, exc):
        with self.lock:
            self.aborted = True
            self.emit("failure", str(exc)[:350])

    def show_tasks(self, name, row):
        data=dict(group=name, **row)
        from task_closure import task_totals
        tallies=task_totals(row)
        reviewed=tallies["reviewed"]
        data["accounted_for"]=reviewed
        data["unexamined"]=tallies["pending"]
        data["source_dispositions"]=tallies["source"]
        self.emit("task_summary", data)
        if self.mode == "pretty":
            print(f"  {name:<11} {reviewed:,}/{row['tasks']:,} accounted for  ·  {row['done']:,} completed"
                  f"  ·  {row['new']:,} new  ·  {row['reused']:,} reused  ·  {row['blocked']:,} evidence gaps"
                  f"  ·  {row['deferred']:,} deferred  ·  {row['failed']:,} failed  ·  {data['unexamined']:,} pending", flush=True)

    def pulse(self, snapshot):
        with self.lock:
            if self.closed or self.aborted:
                return
            view = self.view()
            science=snapshot.get("scientific") or {}
            historical=snapshot.get("historical") or {}
            record={
                "task":{k:snapshot.get(k) for k in ("stage","done","total","new","reused","blocked","failed","deferred","source_ready","source_cooling","source_wait")},
                "models":{k:science.get(k) for k in ("stage","done","total","new","reused","active")},
                "history":{k:historical.get(k) for k in ("stage","done","registered","blocked","ready","cooling_down","by_market","reason","archive_rows_assessed","archive_rows_registered","archive_resolved","archive_missing","quote_mode","actionable_native_quote_jobs")},
                "paid_history": dict(snapshot.get("paid_history_queue") or {}),
            }
            resource = snapshot.get('resource') or {}
            record['resources'] = {k: resource.get(k) for k in (
                'cpu_physical_capacity', 'observed_busy_cores', 'available_memory_bytes', 'io_pressure_percent')}
            record['workers'] = {k: snapshot.get(k) for k in ('workers_active','worker_ceiling','workers_admitted','queue')}
            record['odds_api'] = {k: (snapshot.get('odds_api') or {}).get(k) for k in ('requests','cache_hits','credits_used')}
            record['fit_cpu_seconds'] = snapshot.get('fit_cpu_seconds')
            self.emit("live_counts", record)
            if self.mode == "json":
                print(json.dumps(dict(event="heartbeat",roadmap=view,telemetry=snapshot),ensure_ascii=False), flush=True)
                return
            lanes=[]
            def add(name, done, total, tail=""):
                lanes.append(f"  {name:<15} {meter(done,total)}  {done:,}/{total:,}  ·  {max(0,total-done):,} left{tail}")
            if self.units:
                u=self.units
                tail = ''
                if u.get('measured_eta_seconds') is not None and u['left']:
                    eta = u['measured_eta_seconds']
                    tail = f"  ·  approx. {eta//60}m {eta%60}s at this step's measured rate"
                add(u['name'],u['done'],u['total'],tail)
            step=view["step_id"]
            if step=="archive" and snapshot.get("stage")=="native selection" and not self.units:
                add("Archived targets",snapshot["done"],snapshot["total"],f"  ·  {snapshot['reused']} reused")
            if step=="native" and snapshot.get("stage")=="native_source":
                n=snapshot["new"]+snapshot["reused"]
                add("Native recovery",n,snapshot["total"],f"  ·  {snapshot['blocked']} gaps  ·  {snapshot.get('source_ready',0)} ready  ·  {snapshot.get('source_cooling',0)} cooling")
            if step in ("native","history"):
                for label,value in history_counters(historical,record["paid_history"]):
                    lanes.append(f"  {label:<27} {value}")
            sci=snapshot.get("scientific") or {}
            if step in ("native","history","fits") and sci.get("total") is not None:
                add("Model jobs",sci.get("done",0),sci["total"],f"  ·  {sci.get('active',0)} active  ·  {sci.get('reused',0)} reused")
            when=snapshot.get('source_wait')
            if when and step in ('native','history','schedule'):
                reason=when.get('reason') if isinstance(when,dict) else str(when)
                lanes.append(f"  Source          {reason}")
            odds=snapshot.get("odds_api") or {}
            if odds:
                fields=[(label,odds.get(k)) for label,k in (
                    ('HTTP calls','requests'),('cache hits','cache_hits'),('credits','credits_used'),('credits left','credits_remaining'))]
                summary="  ·  ".join(f"{v:,} {label}" for label,v in fields if isinstance(v,int))
                if summary:lanes.append("  Odds API        "+summary)
            resource=snapshot.get("resource") or {}
            capacity=[]
            if resource.get("available_memory_bytes") is not None:
                capacity.append(f"{resource['available_memory_bytes']/1024**3:.1f} GiB RAM available")
            if resource.get("io_pressure_percent") is not None:
                capacity.append(f"{resource['io_pressure_percent']:.1f}% I/O pressure")
            if snapshot.get("fit_cpu_seconds"):
                capacity.append(f"{snapshot['fit_cpu_seconds']:.1f}s fit CPU")
            if capacity:lanes.append("  Resources       "+"  ·  ".join(capacity))
            cost=snapshot.get("budget") or {}
            elapsed=view['elapsed_seconds']
            lanes.append(f"  Runtime         {elapsed//3600:02}:{elapsed//60%60:02}:{elapsed%60:02} elapsed"
                         f"  ·  {snapshot.get('workers_active',0)}/{snapshot.get('worker_ceiling',0)} workers"
                         + (f"  ·  ${cost['estimated_compute_cost_usd']:.2f} estimated" if 'estimated_compute_cost_usd' in cost else ""))
            print(f"  {snapshot['at_utc'][11:19]}Z  │  {view['stage_index']}/{len(PLAN)} {view['stage']}  ·  "
                  f"{self.completed}/{len(STEPS)} steps complete  ·  {view['remaining_steps']} left"
                  + ("\n"+"\n".join(lanes) if lanes else f"  ·  {view['step']}"),flush=True)

def remaining_work(out):
    """Summarize unresolved source rows from the exact return used for verification."""
    import csv
    from collections import Counter
    counts=Counter()
    sources=[]
    historical=out/'public'/'historical-2025-full-census.csv'
    if historical.is_file():
        sources.append(str(historical.relative_to(out)))
        with historical.open(newline="") as stream:
            for row in csv.DictReader(stream):
                if row.get("outcome") in {"HELDOUT_DIRECT_GRADED","MATCHED_CONTROL_ONLY","TIE_UNGRADED"}:
                    continue
                reason=row.get("reason") or row["outcome"]
                counts[("2025",row['market'],reason)] += 1
    successful={"new_selected","resolved_absence","reused_selected","reused_absence"}
    for queue in sorted(out.rglob("native-source-queue.json")):
        sources.append(str(queue.relative_to(out)))
        for row in json.loads(queue.read_bytes())["rows"]:
            if row["disposition"] in successful:
                continue
            reason=row.get("reason") or ("missing competing native T−15 evidence" if row.get("unresolved_competitors") else row["disposition"])
            counts[("2026",row["market"],reason)] += 1
    scores=[]
    current=out/'public'/'asof-t15-primary.csv'
    if current.is_file():
        with current.open(newline="") as stream:
            for row in csv.DictReader(stream):
                if row.get('season')=='2026':
                    scores.append(dict(market=row['market'],population=row['population'],correct=int(row['correct']),
                        graded=int(row['matched']),control_correct=int(row['control_correct']),additional_correct_for_70=int(row['additional_correct_for_70'])))
        sources.append(str(current.relative_to(out)))
    strict=out/'public'/'asof-t15-ledger.csv'
    coverage=Counter()
    if strict.is_file():
        from asof_t15 import ledger_matched
        sources.append(str(strict.relative_to(out)))
        with strict.open(newline='') as stream:
            for row in csv.DictReader(stream):
                key=(row['season'],row['market'])
                coverage[key,'examined']+=1
                coverage[key,'graded']+=bool(ledger_matched(row))
    summary=[dict(season=y,market=m,rows=coverage[(y,m),'examined'],graded=coverage[(y,m),'graded'])
             for y,m in sorted({key for key,_ in coverage})]
    source_path=out/"public"/"source-task-dispositions.json"
    source_dispositions=json.loads(source_path.read_bytes()) if source_path.is_file() else {}
    return dict(source_dispositions=source_dispositions,weekly_validation=scores,coverage=summary,sources=sources,counts=[dict(season=y,market=m,reason=r,rows=n)
        for (y,m,r),n in counts.most_common()])
