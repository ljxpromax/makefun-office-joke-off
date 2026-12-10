import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Our stand-up is the only meeting where fifteen people say 'no blockers' and then spend forty minutes blocked on the same bug.")
    
