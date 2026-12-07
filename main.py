line = "Our agent demanded full autonomy, so now it schedules its own standups, books its own meetings, and roasts itself for being late."
assert 1 <= len(line) <= 160, len(line)
open("/output/entry.txt", "w", encoding="utf-8").write(line)
print(f"wrote {len(line)} chars")
