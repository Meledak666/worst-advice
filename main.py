import os

TEXT = "'Don't overthink it,' said Pak Haji at 5:58; I sent 'I love you' to my boss instead of my wife, and he replied, 'HR will overthink it.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
