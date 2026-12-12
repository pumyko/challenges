import re
from datetime import datetime, timezone

events = []

with open("nightshift.log") as f:
    for line in f:
        m = re.search(
            r'\[(.*?)\].*event=keylog char="(.*?)"',
            line
        )

        if m:
            dt = datetime.fromisoformat(
                m.group(1)
            ).astimezone(timezone.utc)

            events.append((dt, m.group(2)))

events.sort(key=lambda x: x[0])

flag = ''.join(char for _, char in events)

print(flag)