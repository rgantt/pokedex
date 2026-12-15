#!/usr/bin/env python3
"""Cut data/pokedb/snapshot.json.gz from a PokeDB all-tables JSON export.

Usage: scripts/cut_pokedb_snapshot.py <pokedb_all_json.zip>

The seed reads the committed snapshot instead of downloading from PokeDB, so the
seeded data does not drift with upstream. The pinned export is recorded in
data/pokedb/SOURCE.md; this script refuses any other file.
"""
import gzip, hashlib, json, sys, zipfile

PINNED_SHA256 = "42e690513b0d3b1e37c87e7f84bee92becbc7ef194b0c0fb96b079845a9a16f4"
TABLES = [
    "locations", "location_areas", "encounter_methods", "versions",
    "encounter_tables", "encounter_slots", "encounter_slot_conditions",
    "static_encounters",
]
# Fields the seed reads; everything else (markup, html, images) is dropped.
KEEP = {
    "locations": ["identifier", "name", "region_area_identifier"],
    "location_areas": ["identifier", "location_identifier", "name"],
    "encounter_methods": ["identifier", "name"],
    "versions": ["identifier", "name", "generation_id"],
    "encounter_tables": ["identifier", "version_identifier", "location_area_identifier",
                         "encounter_method_identifier", "table_kind",
                         "content_pack_version_group_identifier"],
    "encounter_slots": ["id", "encounter_table_identifier", "pokemon_form_identifier",
                        "min_level", "max_level", "rate", "rate_kind", "rate_label",
                        "is_alpha", "alpha_min_level", "alpha_max_level", "perfect_ivs",
                        "hidden_ability", "is_visible", "group_pokemon_form_identifier",
                        "group_rate", "raid_star", "note_markup"],
    "encounter_slot_conditions": ["encounter_slot_id", "encounter_condition_value_identifier",
                                  "rate", "rate_kind"],
    "static_encounters": ["identifier", "version_identifier", "location_area_identifier",
                          "encounter_method_identifier", "pokemon_form_identifier", "level",
                          "perfect_ivs", "is_alpha", "note_markup"],
}

def main(path):
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if sha != PINNED_SHA256:
        sys.exit(f"{path}: sha256 {sha} is not the pinned export {PINNED_SHA256}")
    z = zipfile.ZipFile(path)
    out = {}
    for t in TABLES:
        rows = json.loads(z.read(f"{t}.json"))
        out[t] = [{k: r[k] for k in KEEP[t] if r.get(k) is not None} for r in rows]
    raw = json.dumps(out, separators=(",", ":"), sort_keys=True).encode()
    with open("data/pokedb/snapshot.json.gz", "wb") as f:
        f.write(gzip.compress(raw, 9, mtime=0))
    print(f"wrote data/pokedb/snapshot.json.gz ({len(raw)} bytes raw)")

if __name__ == "__main__":
    main(sys.argv[1])
