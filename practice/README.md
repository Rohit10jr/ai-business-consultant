# practice/

The durable practice profile. Everything `/setup` learns about how this practice works,
and nothing about any specific client.

| File | Writer | Tracked |
|---|---|---|
| `domains.md` | `/setup` | yes |
| `frameworks.md` | `/setup` | yes |
| `tracker.csv` | `/outcome` | **no — gitignored, holds real client names** |

`/setup` builds the two markdown files from the practice's own material in
`documents/practice/` (CV, past engagement summaries, methodology notes). That directory is
gitignored because past engagements name past clients.

`tracker.csv` is created by `/outcome`. Its columns, exactly as `outcome.md` writes them,
so nothing else has to guess:

```
recorded_on,client,sector,size_band,engagement_type,option,finding_slug,finding_type,claim_strength,outcome,pushback,notes
```

`outcome` is one of `accepted`, `modified`, `rejected`, `missed` — `missed` only on a row
whose `option` is `none`, recording a cause the engagement concluded should have been
investigated and was not. A row whose `notes` begins `supersedes <recorded_on>
<finding_slug>` replaces the row it names in `/setup`'s aggregation. The guard in
`tools/check_no_client_data.py` fails if the file is ever staged.
