import os
LINE = "Deprecated: daylight saving time. Migration path: pick one time and keep it. Known issue: half the planet refuses to migrate."
os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')
