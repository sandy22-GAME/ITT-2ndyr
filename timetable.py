
[24bcsl09@mepcolinux ITT]$cat timetable.py
import matplotlib.pyplot as plt

# Data for the table
columns = ["Days", "Existing Timings", "Revised Timings"]
data = [
    ["Monday, Wednesday,\nFriday",
     "07:00 AM to 08:00 AM\n06:15 PM to 07:45 PM\n10:30 PM to 11:15 PM",
     "06:30 AM to 08:00 AM\n06:15 PM to 07:45 PM\n10:30 PM to 11:45 PM"],

    ["Tuesday, Thursday",
     "06:00 AM to 07:00 AM\n04:45 PM to 06:15 PM\n11:15 PM to 11:59 PM",
     "05:00 AM to 06:30 AM\n04:45 PM to 06:15 PM\n11:45 PM to 12:59 AM"],

    ["Saturday",
     "06:00 AM to 07:00 AM\n04:30 PM to 07:30 PM\n11:15 PM to 11:59 PM",
     "05:00 AM to 06:30 AM\n07:30 PM to 09:00 PM\n10:30 PM to 11:45 PM"],

    ["Sunday",
     "06:00 AM to 08:00 AM\n10:00 AM to 11:30 AM\n02:00 PM to 03:15 PM\n07:30 PM to 10:00 PM\n11:00 PM to 11:59 PM",
     "05:00 AM to 07:30 AM\n10:00 AM to 11:30 AM\n02:00 PM to 03:15 PM\n07:30 PM to 10:00 PM\n11:30 PM to 12:59 AM"]
]

fig, ax = plt.subplots(figsize=(10, 8))
ax.axis('tight')
ax.axis('off')


table = ax.table(cellText=data, colLabels=columns, cellLoc='center', loc='center')
table.auto_set_font_size(False)
table.set_fontsize(11)
