# Launch the qualified FBS V169 owner on SageMaker

The executable and launcher are installed in the FBS Space. Run this command to verify the launcher, verify the pinned runtime and packages, and start your production run.

```bash
cd /home/sagemaker-user && echo "b0badb8cdbf91fb4305170f5c4cd24370efea828a75893ac0e48f3e01113af74  FBS_V169_LAUNCH_19b322529817.sh" | sha256sum --check --strict - && bash ./FBS_V169_LAUNCH_19b322529817.sh
```

The qualification used the verified V168 production return. It deliberately interrupted a cold run, cleared both download caches and resumed through 23/23 substages. The competing-run lock and the worker, time and cost limits passed. Independent readback verified 158 private files and 120 public board files. The publisher also passed a simultaneous-writer test in which a second writer updated the remote branch during publication. Both commits and the latest dated picks survived.

The handoff ZIP has SHA-256 `d6c3e9c3d17b91514fb34b6d8b04cf6f2f63328f565eb9640e49c0bca06ba7aa`. The independently verified package, board and manifest locations are recorded in the qualification receipt. The next full production run belongs to the owner.

[Qualification receipt and stage counts](qualification.json) · [Held-game validation](README.md) · [Current picks and issue times](../../forward/week.md)
