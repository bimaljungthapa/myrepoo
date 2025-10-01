import pygame, math, sys

pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Car Racing Game (Accurate Collision)")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# ---------------- CAR PARAMETERS ----------------
wheelbase = 70
car_length, car_width = 80, 38
max_speed, max_reverse = 300, -150
accel, brake_accel = 200, 500
rolling_drag, static_drag = 1.0, 40.0
max_steer_deg, steer_rate_deg, steer_return_deg = 40, 120, 180
screen_based_steer = True

# Slightly shrink collision polygon to feel fair
COLLISION_SHRINK_L = 0.90
COLLISION_SHRINK_W = 0.90

# Car visual
car_surface = pygame.Surface((car_length, car_width), pygame.SRCALPHA)
car_surface.fill((200, 0, 0))
pygame.draw.rect(car_surface, (255, 255, 255), (car_length-12, 3, 9, car_width-6), border_radius=3)

# ---------------- TRACK ELEMENTS ----------------
start_pos = (120, HEIGHT//2)
finish_rect = pygame.Rect(WIDTH-150, HEIGHT//2-100, 40, 200)   # finish line zone
obstacles = [
    pygame.Rect(300, 150, 100, 300),
    pygame.Rect(550, 100, 80, 150),
    pygame.Rect(500, 400, 250, 100),
]

# ---------------- GAME STATES ----------------
MENU, PLAYING, WIN, CRASH = 0, 1, 2, 3

def reset_car():
    # x, y, theta (rad), v, delta (steering rad)
    return [float(start_pos[0]), float(start_pos[1]), -math.pi/2, 0.0, 0.0]

def draw_track():
    screen.fill((50, 150, 50))  # grass
    pygame.draw.rect(screen, (80, 80, 80), (50, 50, WIDTH-100, HEIGHT-100))  # road
    for obs in obstacles:
        pygame.draw.rect(screen, (100, 20, 20), obs)  # obstacles
    pygame.draw.rect(screen, (250, 250, 0), finish_rect)  # finish line
    pygame.draw.circle(screen, (0, 200, 0), start_pos, 30)  # start point

def draw_car(x,y,theta):
    rotated = pygame.transform.rotate(car_surface, -math.degrees(theta))
    rect = rotated.get_rect(center=(x,y))
    screen.blit(rotated, rect.topleft)

def handle_car(keys, dt, x,y,theta,v,delta):
    # Throttle / brake
    if keys[pygame.K_w]: v += accel*dt
    if keys[pygame.K_s]: v -= accel*dt
    if keys[pygame.K_SPACE]:
        if v>0: v -= brake_accel*dt
        elif v<0: v += brake_accel*dt

    # Drags
    if abs(v)>1e-3:
        v -= math.copysign(rolling_drag*abs(v)*dt, v)
    if abs(v) < 2: v = 0
    v = max(max_reverse, min(v, max_speed))

    # Steering
    steer_rate = math.radians(steer_rate_deg)
    steer_return = math.radians(steer_return_deg)
    max_steer = math.radians(max_steer_deg)

    if keys[pygame.K_a]: delta -= steer_rate*dt
    if keys[pygame.K_d]: delta += steer_rate*dt
    if not(keys[pygame.K_a] or keys[pygame.K_d]):
        if delta>0: delta = max(0, delta - steer_return*dt)
        if delta<0: delta = min(0, delta + steer_return*dt)
    delta = max(-max_steer, min(delta, max_steer))

    steer_sign = -1 if (screen_based_steer and v<0) else 1
    theta += (v / wheelbase) * math.tan(delta * steer_sign) * dt
    x += v * math.cos(theta) * dt
    y += v * math.sin(theta) * dt
    return x,y,theta,v,delta

# -------- Collision helpers (SAT: polygon vs polygon/rect) --------
def car_polygon(x, y, theta):
    """Return 4 car corners (clockwise) as a rotated polygon (with slight shrink)."""
    a = 0.5 * car_length * COLLISION_SHRINK_L
    b = 0.5 * car_width  * COLLISION_SHRINK_W
    ux, uy = math.cos(theta), math.sin(theta)          # forward
    nx, ny = -math.sin(theta), math.cos(theta)         # right
    # corners: front-right, front-left, rear-left, rear-right (clockwise)
    return [
        (x + ux*a + nx*b, y + uy*a + ny*b),
        (x + ux*a - nx*b, y + uy*a - ny*b),
        (x - ux*a - nx*b, y - uy*a - ny*b),
        (x - ux*a + nx*b, y - uy*a + ny*b),
    ]

def rect_polygon(r: pygame.Rect):
    return [(r.left, r.top), (r.right, r.top), (r.right, r.bottom), (r.left, r.bottom)]

def _axis_normals(poly):
    # Normals to edges of polygon
    normals = []
    for i in range(len(poly)):
        x1,y1 = poly[i]
        x2,y2 = poly[(i+1)%len(poly)]
        ex, ey = x2-x1, y2-y1
        # outward normal (perp)
        nx, ny = -ey, ex
        # normalize
        length = math.hypot(nx, ny)
        if length > 0:
            nx /= length; ny /= length
            normals.append((nx, ny))
    return normals

def _project(poly, axis):
    ax, ay = axis
    dots = [p[0]*ax + p[1]*ay for p in poly]
    return min(dots), max(dots)

def polys_intersect(polyA, polyB):
    # SAT on edges of both polygons
    for poly in (polyA, polyB):
        for axis in _axis_normals(poly):
            minA, maxA = _project(polyA, axis)
            minB, maxB = _project(polyB, axis)
            if maxA < minB or maxB < minA:   # gap -> no intersection
                return False
    return True

def car_hits_any(x, y, theta, rects):
    car_poly = car_polygon(x, y, theta)
    for r in rects:
        if polys_intersect(car_poly, rect_polygon(r)):
            return True
    return False

def car_hits_rect(x, y, theta, r):
    return polys_intersect(car_polygon(x,y,theta), rect_polygon(r))

# ---------------- Menus ----------------
def menu_screen(text, options):
    selecting=True
    choice=0
    while selecting:
        screen.fill((30,30,30))
        title=font.render(text,True,(255,255,0))
        screen.blit(title,(WIDTH//2-title.get_width()//2,100))
        for i,opt in enumerate(options):
            col=(0,255,0) if i==choice else (200,200,200)
            msg=font.render(opt,True,col)
            screen.blit(msg,(WIDTH//2-msg.get_width()//2,250+i*60))
        pygame.display.flip()
        for e in pygame.event.get():
            if e.type==pygame.QUIT: pygame.quit();sys.exit()
            if e.type==pygame.KEYDOWN:
                if e.key in (pygame.K_UP, pygame.K_w): choice=(choice-1)%len(options)
                if e.key in (pygame.K_DOWN, pygame.K_s): choice=(choice+1)%len(options)
                if e.key==pygame.K_RETURN: return choice

# ---------------- MAIN ----------------
state = MENU
car = reset_car()

while True:
    dt = clock.tick(60)/1000
    if state == MENU:
        ch = menu_screen("Mini Racing Game", ["Play", "Exit"])
        if ch == 0: car = reset_car(); state = PLAYING
        else: pygame.quit(); sys.exit()

    elif state == PLAYING:
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
        keys = pygame.key.get_pressed()

        # Update car physics
        x,y,theta,v,delta = car
        x,y,theta,v,delta = handle_car(keys, dt, x,y,theta,v,delta)

        # Keep car on the road rectangle (optional soft clamp)
        road_rect = pygame.Rect(50, 50, WIDTH-100, HEIGHT-100)
        # If completely outside road, treat as crash
        if not road_rect.collidepoint(x, y):
            state = CRASH
        else:
            # Draw scene
            draw_track()
            draw_car(x,y,theta)

            # Accurate collision checks
            # Prioritize FINISH over crash if both happen same frame
            if car_hits_rect(x,y,theta, finish_rect):
                state = WIN
            elif car_hits_any(x,y,theta, obstacles):
                state = CRASH

            pygame.display.flip()

        car = [x,y,theta,v,delta]

    elif state in (WIN, CRASH):
        ch = menu_screen("You WON!" if state==WIN else "You CRASHED!", ["Retry", "Exit"])
        if ch == 0:
            car = reset_car(); state = PLAYING
        else:
            pygame.quit(); sys.exit()
