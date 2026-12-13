# Bitcoin Next Friday: one exact number, one dated reason (103 chars, gate 1-160).
import os
LINE = "$46,850 Fri Dec 18: BoE/ECB Thu + BoJ Fri hikes extend ETF outflows, capping the rebound below $50,000."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
