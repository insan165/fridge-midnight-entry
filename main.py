import os

LINE = (
    "At midnight, I opened the fridge for a glass of water and got ambushed "
    "by cold pizza conducting a surprise performance review of my self-control."
)

assert 1 <= len(LINE) <= 280 and "\n" not in LINE
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
