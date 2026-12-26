from pathlib import Path
import json
from bounds import enclosure, verify

s = Path("example.json").read_text()
d = json.loads(s)
interval = enclosure()
verify(s, interval)
tests = [
    json.dumps({**d, **c})
    for c in [
        dict(pulse="slow"),
        dict(lower="29.4497955634"),
        dict(upper="29.44979556339"),
        dict(lower=2),
        dict(upper=True),
        dict(lower="NaN"),
        dict(upper="inf"),
        dict(upper="0.1"),
        dict(precision=10),
        dict(upper="100.0"),
        dict(lower="1e-10"),
    ]
] + ["[]", s.replace("{", '{"lower":"0.1",'), "{}"]
for t in tests:
    try:
        verify(t, interval)
    except ValueError:
        continue
    raise AssertionError(t)
print(len(tests), "invalid or false claims rejected")
