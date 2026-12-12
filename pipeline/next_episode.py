"""Print the oldest episode folder on this branch that has no posted.json yet (empty if none)."""
import glob, os
for d in sorted(glob.glob("episodes/[0-9]*")):
    if not os.path.exists(os.path.join(d, "posted.json")):
        print(d); break
