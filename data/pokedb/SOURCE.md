# PokeDB snapshot

`snapshot.json.gz` is cut from PokeDB's all-tables JSON export (`pokedb_all_json.zip`, last modified 2026-11-18):

- URL: https://cdn.pokedb.org/data_export_all_json_42e690513b0d3b1e
- sha256: `42e690513b0d3b1e37c87e7f84bee92becbc7ef194b0c0fb96b079845a9a16f4`
- Page: https://pokedb.org/data-export/

The URL suffix is the first 16 hex of the file's sha256, so a newer export has another address.
The old per-table `data_export_<table>_json` addresses answer 403, and that is why the seed no longer downloads PokeDB.

Rebuild: download the zip above, then `scripts/cut_pokedb_snapshot.py <zip>` (it refuses any other file).

PokeDB asks for attribution (data from https://pokedb.org) and limits use of the data to non-commercial use.
