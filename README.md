# HTX Job Board — export

`board.json` is a read-only snapshot of the HTX Auto Solutions WIP board (every vehicle on the lot plus released ones), refreshed by a scheduled task every morning.

- `exported_at` — when the snapshot was taken (Houston time)
- `vehicles[]` — one object per car: year, make, model, vin, owner, carrier, claim, adjuster, ro, date (intake), status, bal (balance through `through`), rate ($/day), through, due, next, notes, fees (line selections), version, updatedAt
- `open` / `open_balance` — cars not yet Released and their combined balance

The live board is the source of truth; edits go there, not here. Contains customer phone numbers, VINs and claim numbers — keep this repository private.
