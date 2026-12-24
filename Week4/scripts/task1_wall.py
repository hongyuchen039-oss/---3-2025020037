import matplotlib.pyplot as plt
import numpy as np

a = 2.0
b = 2.0

fig, ax = plt.subplots(figsize=(8, 8))

# Front wall and left wall
ax.plot([a, a], [-0.3, b],
        color='royalblue', linewidth=4,
        label='Front wall: x = 2.00 m')

ax.plot([-0.3, a], [b, b],
        color='seagreen', linewidth=4,
        label='Left wall: y = 2.00 m')

# LiDAR origin
ax.scatter(0, 0, color='red', s=100,
           zorder=5, label='LiDAR origin')

ax.text(0.05, -0.16, 'O (0, 0)', fontsize=12)

# Coordinate axes
ax.annotate('', xy=(2.55, 0), xytext=(0, 0),
            arrowprops=dict(arrowstyle='->',
                            color='black', lw=1.5))

ax.annotate('', xy=(0, 2.55), xytext=(0, 0),
            arrowprops=dict(arrowstyle='->',
                            color='black', lw=1.5))

ax.text(2.1, -0.15, '+X Forward', fontsize=11)
ax.text(0.08, 2.45, '+Y Left', fontsize=11)

# Dimension lines
ax.annotate('', xy=(2, -0.35), xytext=(0, -0.35),
            arrowprops=dict(arrowstyle='<->',
                            color='darkred', lw=1.5))

ax.text(0.70, -0.49, 'a = 2.00 m',
        color='darkred', fontsize=12)

ax.annotate('', xy=(-0.35, 2), xytext=(-0.35, 0),
            arrowprops=dict(arrowstyle='<->',
                            color='darkred', lw=1.5))

ax.text(-0.50, 0.65, 'b = 2.00 m',
        rotation=90, color='darkred', fontsize=12)

# Wall intersection
ax.scatter(a, b, color='black', s=40, zorder=5)
ax.text(2.05, 2.05, '(2, 2)', fontsize=11)

ax.set_xlim(-0.7, 2.8)
ax.set_ylim(-0.7, 2.8)
ax.set_aspect('equal', adjustable='box')

ax.set_xlabel('X (m)')
ax.set_ylabel('Y (m)')
ax.set_title('Week 4 - LiDAR Wall Geometry',
             fontsize=16)

ax.grid(True, linestyle='--', alpha=0.35)
ax.legend(loc='upper right', fontsize=9)

plt.tight_layout()

plt.savefig('images/01_wall_geometry.png',
            dpi=300, bbox_inches='tight')

print('Wall geometry generated successfully.')
print('Front wall: x = 2.00 m')
print('Left wall: y = 2.00 m')
print('LiDAR origin: (0, 0)')
print('Saved: images/01_wall_geometry.png')

plt.show()
