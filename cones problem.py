import numpy
import pandas
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

file = pandas.read_csv("cones.csv")
blue = file[file["color"]== "blue"][["x","y"]].to_numpy()
yellow = file[file["color"]== "yellow"][["x","y"]].to_numpy()

all_points = numpy.vstack((blue, yellow))
center_x = numpy.mean(all_points[:, 0])
center_y = numpy.mean(all_points[:, 1])
def sort_points(points, center_x, center_y):
    angles = numpy.arctan2(points[:,1] - center_y,
                        points[:,0] - center_x)
    return points[numpy.argsort(angles)]
blue_sorted = sort_points(blue, center_x, center_y)
yellow_sorted = sort_points(yellow, center_x, center_y)
center_track = (blue_sorted + yellow_sorted) / 2
center_track = numpy.vstack([center_track, center_track[0]])

plt.figure(figsize=(8, 8))
plt.scatter(blue[:,0], blue[:,1], c='blue', label='Blue Cones')
plt.scatter(yellow[:,0], yellow[:,1], c='yellow', label='Yellow Cones')
plt.plot(center_track[:,0], center_track[:,1], label='Center_track')
plt.axis('equal')
plt.legend()
plt.title("Track Reconstruction")
plt.show()

fig, ax = plt.subplots(figsize=(8, 8))
ax.scatter(blue[:,0], blue[:,1], c='blue')
ax.scatter(yellow[:,0], yellow[:,1], c='gold')
ax.plot(center_track[:,0], center_track[:,1])
point, = ax.plot([], [], 'ro', markersize=8)
def update(frame):
    point.set_data(center_track[frame, 0], center_track[frame, 1])
    return point,
ani = FuncAnimation(
    fig,
    update,
    frames=len(center_track),
    interval=90
)
ani.save("track_animation.mp4", fps=25)

plt.show()
