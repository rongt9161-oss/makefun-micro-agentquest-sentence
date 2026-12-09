import os

# Entry for make.fun: One Sentence to Grow AgentQuest.
# Writes exactly one line — the entry — to /output/entry.txt.
# Visible badge levels: missing a day costs status, not just a number.
LINE = "Give every check-in streak a visible badge level that friends can see, so missing a day costs status, not just a number."
# 120 characters — inside the 240-character gate.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
