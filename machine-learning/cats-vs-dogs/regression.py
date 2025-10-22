import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


np.random.seed(0)
gpa = np.random.uniform(2.0, 4.0, 30)       
satisfaction = 2.5 * gpa + np.random.normal(0, 0.5, 30) + 2  


fig, ax = plt.subplots()
ax.scatter(gpa, satisfaction, color="blue", label="دانش‌آموزها")
ax.set_xlabel("معدل (GPA)")
ax.set_ylabel("رضایت از زندگی (0 تا 10)")
ax.set_title("یادگیری مدل برای پیدا کردن بهترین خط رگرسیون")


frames = 30
lines = []
for i in range(frames):
    slope = np.random.uniform(0, 4)
    intercept = np.random.uniform(0, 4)
    lines.append((slope, intercept))

best_slope = 2.5
best_intercept = 2.0
lines.append((best_slope, best_intercept))

line_plot, = ax.plot([], [], 'r-', linewidth=2, label="حدس مدل")

def update(frame):
    slope, intercept = lines[frame]
    y_pred = slope * gpa + intercept
    line_plot.set_data(gpa, y_pred)
    ax.legend([line_plot], [f"حدس مدل (خط {frame+1})"])
    return line_plot,

ani = FuncAnimation(fig, update, frames=len(lines), interval=400, repeat=False)
plt.show()
