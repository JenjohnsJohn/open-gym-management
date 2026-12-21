# open-gym-management

Manage membership expiry and daily gym attendance.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `python app.py` with Python 3.12 from a fresh working directory. Commands use shell-style quoting. Enter one per line.

`join ID END_DATE | visit ID DATE | visits ID`

```text
join t1 2026-03-01
visit t1 2026-02-14
visit t1 2026-02-14
visits t1
show
backup
quit
```

Expected last application result before show — `1`. Restart in the same folder to reopen `open-gym-management.json`. Use `backup` to replace the previous snapshot, then `restore` to replace current state with that snapshot. Restore only trusted local files.

## Limitations

One attendance record per day through the inclusive end date. No billing. One local writer. State and backup are plaintext. Keep private data and credentials out of both files.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
