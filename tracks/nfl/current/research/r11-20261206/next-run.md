# Next NFL run • R12

R12 is ready for the owner to launch. Its main research run has not started. The [published season scorecard](season-to-date.md) comes from R11 and the December 6 Sunday update.

R12 registers 18 policies for weekly evaluation. On the 180-game baseline the main plan can require up to 210 fits. These are planned comparisons. Their accuracy will be available after evaluation.

| Qualification on the owner Space | Elapsed | New fits | Reused fits | Verified return |
| --- | ---: | ---: | ---: | --- |
| Cold start | 585 s | 1 | 0 | 4 parts, each below 51 MB |
| Warm resume | 630 s | 0 | 1 | 4 parts, each below 51 MB |

Both qualification returns passed S3 readback and reconstruction. The package SHA-256 is `d9dc94eda0effbe5bb3eece07d58ab4077285867f558683f15133efb4e54a706` and the combined qualification receipt SHA-256 is `57f592a93582dad9eff141d25013a31ad7992e4887d1bbc8d595574fb034914c`.

Run the following command from the Space home directory. It checks the launcher's SHA-256 before execution.

```bash
printf '%s\n' 'f132d01cecec6f21af6a532afc05b85cbfe662d11934489a17b8df09bcc31b0c  RUN_NFL_V14_T15_R12_f132d01cecec.sh' | sha256sum -c - && bash ./RUN_NFL_V14_T15_R12_f132d01cecec.sh --cores auto --max-workers 42 --max-compute-cost-usd 200 --max-wall-minutes 1380
```
