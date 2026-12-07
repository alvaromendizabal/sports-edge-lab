# V160 owner qualification

V159 remains the newest verified completed production owner. Its immutable manifest is `3d32123b774d8641c0b165b46782793e514ed2a8321a1bdec077d6a599c3cf41`. That run took 4,204 seconds and completed 29 target and grading passes. The 16-second V153 log in the earlier report belongs to a prior saved-model regrade.

V156 supplied the earlier completed owner baseline. V157 stopped while restoring an auxiliary cache member. V158 recovered all 2,681 auxiliary task slots in qualification and subsequently completed its production run in 7,116 seconds. The later V159 owner is the production source for the records here. [Preserved V156–V158 recovery evidence](../../../v14/owner-status.md)

V160 completed bounded qualification on the existing FBS owner Space. Its main invocation is reserved for the owner. The public production and qualification pointers use separate namespaces.

| Check | Observed result |
|---|---|
| Cold startup | The process reached a verified checkpoint and returned the planned resumable exit 75 after 34.3 seconds. |
| Resume with the local cache set aside | The process restored 3 S3 checkpoint groups and exited 0 after 25.7 seconds. |
| Native source and target proof | The qualification processed 1,540 of 2,901 registered source jobs and revised 1,517 historical menu records. |
| Saved-model lookup | Repriced 53 policies on Texas Tech–Utah, validated five market/proof rows and settlements, and reproduced the same prediction hash on the second lookup. |
| Runtime limits | Invalid cost, wall and worker ceilings were rejected. Tests used a four-worker ceiling. The launcher defaults to automatic core detection, at most 42 workers, 24 hours and a USD 200 rate-based compute limit. |
| Reconstruction | Verified all 39 private members and 30 public files against immutable receipts. The return part contains 13,939,894 bytes. |
| Cost | Cold and resumed qualification rate estimates were USD 0.0082 and 0.0061. Actual billed charges are unavailable. |

The 1,517 proof changes cover 1,266 prelisting winner and total records in the 2024 season and 251 absent spread and total catalogs in 2025. These changes add zero 2026 graded games. Source certificates, validation records, and future issues keep separate clocks. [Qualified target counts by season](qualified-target-coverage.json) · [Source work and remaining queue](qualified-source-coverage.json)

| Artifact | SHA-256 |
|---|---|
| Guarded launcher | `fd71524ab19dc67ec85f2d3d4268aa23fba1e3cc9b6349eb44acc4a55d6c2381` |
| Executable | `037363ed66924fad89dcf4e8c2a6869c857b1a277c8ee0d629e65aeecdbae1f0` |
| Qualified manifest | `3a6d1ee94cf3da40c6a6f820ddde7c37bedef34bf3b8afa8493fb7168381b444` |
| Qualified public board | `bc3af5a837f4f99726e60c216ab109dec0bff73315c6b42d8d400b292def1fc3` |
| Independent qualification receipt | `4d278b2fd6e195b24f48b6684ddee1966b6f8eb9f0e9794b807c536dbb4fbf58` |
