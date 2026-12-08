# Qualified NFL owner release · December 7, 2026

The 12,630,985-byte NFL executable passed cold and warm qualification in the owner Space at 4:43 p.m. Pacific. Each return contained 2,337 independently verified files and all 353 scientific tasks completed. The new production run is reserved for the owner. [Qualification receipt](qualification.json)

## Owner command

Run this command in the owner Space. The SHA-256 check gates execution and unbuffered output displays progress as it happens. Automatic worker selection is capped at 42. The compute guard is $200 and the maximum wall time is 1,380 minutes.

```bash
cd /home/sagemaker-user && printf '%s  %s\n' ef4acc6b1310ec2104a2541e0a1948fc58af6d404271de14a8f18562b60592e2 NFL_V15_T15_THREE_MARKET_ef4acc6b1310.pyz | sha256sum -c - && python3 -u NFL_V15_T15_THREE_MARKET_ef4acc6b1310.pyz --cores auto --max-workers 42 --max-compute-cost-usd 200 --max-wall-minutes 1380
```

The executable’s SHA-256 is `ef4acc6b1310ec2104a2541e0a1948fc58af6d404271de14a8f18562b60592e2`. Its package manifest verifies 179 members. The cold/warm source receipt has SHA-256 `cd859d2da420248f5d4495f4c23f8f53cb2e67d4cc3f7897f3682e65e730dede`.

| Owner-Space check | Return | Science complete | New / reused | Verified return files | Exit |
|---|---|---:|---:|---:|---:|
| Cold | `20261208T004158Z-a03d2657b9` | 353/353 | 26 / 327 | 2,337 | 0 |
| Warm | `20261208T004245Z-a6041832ae` | 353/353 | 3 / 350 | 2,337 | 0 |

The production return pointer was `20261207T204004Z-73278d93e9` before and after these two checks. Qualification used isolated invocations and preserved the owner’s existing process.

## Progress in the terminal

The default display starts with seven numbered phases and 30 steps. It shows the current phase and step, a completion bar and the number left. The invocation counter includes all tasks that reached a recorded state, including evidence gaps and deferred tasks. The science line reports the separate scientific work. This excerpt comes from the local cold replay of the identical executable at 4:40:51 p.m. Pacific.

```text
✓ 7/7 Publish  │  4/4 Write and verify return
  ━━━━━━━━━━━━━━  30/30 steps complete  ·  0 left  ·  2026-12-08T00:40:51+00:00
  Invocation  1,626/1,626 accounted for  ·  932 completed  ·  559 new  ·  373 reused  ·  36 evidence gaps  ·  658 deferred  ·  0 failed
  Science     353/353 accounted for  ·  353 completed  ·  173 new  ·  180 reused  ·  0 evidence gaps  ·  0 deferred  ·  0 failed
  History     855/855 accounted for  ·  192 completed  ·  0 new  ·  192 reused  ·  5 evidence gaps  ·  658 deferred  ·  0 failed
```

## Validation and game cards

The registered 2026 weekly rule scored 125/191 winners, 94/192 observed spreads and 105/192 observed totals. The fixed same-contract shorter-payout control scored 129/191, 99/192 and 101/192. Combined nearest-pregame coverage accounts for all 192 2026 finals, 575 binary grades and one tied winner. The 2025 validation combines 192 verified native grades with 97 additional provider grades, yielding 289 of 855 potential game-markets. The 2024 search yielded zero verified pairs. [Registered historical results and the separate 70% search](../v15-nearest-pregame-20261207/README.md) · [Source validation and fixture clocks for 2024–26](../v15-odds-api-nearest-pregame-20261207/README.md)

The game cards show winner, spread and total for every December 7–14 fixture. Each quoted market includes a timestamp. Current team YES indications, earlier complete native pairs, and independent policy issues keep their original clocks. [Interactive NFL game cards](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [GitHub share cards and detailed ledger](../../upcoming-game-cards/README.md) · [V15 NFL owner master](../../../../../protocols/v15/nfl/owner.md)
