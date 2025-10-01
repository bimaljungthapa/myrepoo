import pygame
import math
import sys

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("WASD Car — Realistic Turning + Boundaries")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 22)

# ---------- Car parameters ----------
# Bicycle-model kinematics
wheelbase = 70.0       # pixels (distance between axles)
car_length = 80        # visual body length (pixels)
car_width  = 38        # visual body width (pixels)

max_speed = 420.0      # px/s forward
max_reverse = -180.0   # px/s reverse
accel = 520.0          # px/s^2 (throttle)
brake_accel = 900.0    # px/s^2 (space)
rolling_drag = 1.0     # ~proportional speed decay (s^-1)
static_drag = 40.0     # baseline drag (px/s^2)

max_steer_deg = 40.0   # max steering angle (deg)
steer_rate_deg = 120.0 # how fast steering changes (deg/s)
steer_return_deg = 180.0  # return-to-center (deg/s) when no input

# If True, keep "A=left / D=right" visually consistent even in reverse
screen_based_steer = True

# ---------- Initial state ----------
x, y = WIDTH * 0.5, HEIGHT * 0.6   # center-ish
theta = -math.pi/2                  # heading (rad). -pi/2 points "up" on screen
v = 0.0                             # speed (px/s)
delta = 0.0                         # steering angle (rad)

# Pre-create car surface (base points toward +x; we rotate when drawing)
car_surface = pygame.Surface((car_length, car_width), pygame.SRCALPHA)
car_surface.fill((0, 0, 0, 0))
# body
pygame.draw.rect(car_surface, (200, 0, 0), (0, 0, car_length, car_width), border_radius=6)
# front marker (so you see direction)
pygame.draw.rect(car_surface, (255, 255, 255), (car_length-12, 3, 9, car_width-6), border_radius=3)

# Bounding circle radius to keep entire rotated car inside screen
bounding_r = 0.5 * math.hypot(car_length, car_width)

def clamp(val, lo, hi):
    return lo if val < lo else hi if val > hi else val

running = True
while running:
    dt = clock.tick(60) / 1000.0  # seconds since last frame
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # -------- Controls --------
    # Throttle / reverse (W/S)
    if keys[pygame.K_w]:
        v += accel * dt
    if keys[pygame.K_s]:
        v -= accel * dt

    # Brake (space)
    if keys[pygame.K_SPACE]:
        if v > 0:
            v -= brake_accel * dt
        elif v < 0:
            v += brake_accel * dt

    # Rolling & static drag (natural slow-down)
    if abs(v) > 1e-3:
        v -= math.copysign(rolling_drag * abs(v) * dt, v)   # proportional to speed
    # small static drag to bring to rest
    if abs(v) < 2.0:
        v = 0.0

    # Clamp speeds
    v = clamp(v, max_reverse, max_speed)

    # Steering input (A/D) with rate limit and return to center
    steer_rate = math.radians(steer_rate_deg)
    steer_return = math.radians(steer_return_deg)
    max_steer = math.radians(max_steer_deg)

    if keys[pygame.K_a]:
        delta -= steer_rate * dt
    if keys[pygame.K_d]:
        delta += steer_rate * dt

    # Return steering to center if no steer keys
    if not (keys[pygame.K_a] or keys[pygame.K_d]):
        if delta > 0:
            delta = max(0.0, delta - steer_return * dt)
        elif delta < 0:
            delta = min(0.0, delta + steer_return * dt)

    # Clamp steering angle
    delta = clamp(delta, -max_steer, max_steer)

    # -------- Bicycle model kinematics --------
    # Optional correction so A=left / D=right feels consistent even in reverse
    steer_sign = 1.0
    if screen_based_steer and v < 0:
        steer_sign = -1.0

    # Heading rate
    theta += (v / wheelbase) * math.tan(delta * steer_sign) * dt

    # Position update (Pygame y grows downward)
    x += v * math.cos(theta) * dt
    y += v * math.sin(theta) * dt

    # -------- Boundaries (keep entire car on screen) --------
    hit_boundary = False
    if x < bounding_r:
        x = bounding_r; hit_boundary = True
    if x > WIDTH - bounding_r:
        x = WIDTH - bounding_r; hit_boundary = True
    if y < bounding_r:
        y = bounding_r; hit_boundary = True
    if y > HEIGHT - bounding_r:
        y = HEIGHT - bounding_r; hit_boundary = True

    # If we hit boundary, stop the car to avoid jitter
    if hit_boundary:
        v = 0.0

    # -------- Draw --------
    # Stationary background (road + edges)
    screen.fill((60, 120, 60))
    pygame.draw.rect(screen, (80, 80, 80), (50, 50, WIDTH-100, HEIGHT-100))
    # lane stripes
    for i in range(60, WIDTH-60, 40):
        pygame.draw.rect(screen, (230, 230, 230), (i, HEIGHT//2 - 2, 20, 4))

    # Draw car (rotate sprite by -theta in degrees)
    render_angle = -math.degrees(theta)
    rotated = pygame.transform.rotate(car_surface, render_angle)
    rect = rotated.get_rect(center=(x, y))
    screen.blit(rotated, rect.topleft)

    # HUD
    hud = [
        f"Speed: {v:6.1f} px/s",
        f"Steer: {math.degrees(delta):5.1f} deg",
        "W/S = throttle/reverse, A/D = steer, SPACE = brake",
        "A/D stays LEFT/RIGHT even in reverse (toggle in code with screen_based_steer)"
    ]
    for i, line in enumerate(hud):
        txt = font.render(line, True, (255, 255, 255))
        screen.blit(txt, (12, 12 + i*18))

    pygame.display.flip()

pygame.quit()
sys.exit()
