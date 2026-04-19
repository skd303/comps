import glob
from datetime import datetime

print("Current time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("\nFiles in directory:")
for f in sorted(glob.glob("/home/user/comps/*")):
    print(" ", f)
