import pygame
import math
import sys

# Initialize pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dr. Driving - Simplified 2D Driving Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20)

# Colors
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

# Car class
class Car:
    def __init__(self, x, y):
        self.original_image = pygame.image.load("123.png").convert_alpha()
        # If you want a local image, replace above with local path or draw a rect instead
        self.image = pygame.transform.scale(self.original_image, (60, 30))
        self.rect = self.image.get_rect(center=(x, y))

        # Physics variables
        self.x = x
        self.y = y
        self.angle = 0  # degrees
        self.speed = 0
        self.max_speed = 8
        self.min_speed = -4  # reverse speed max
        self.acceleration = 0.8
        self.friction = 0.05
        self.steering_angle = 0
        self.max_steering = 20 # degrees
        self.steering_speed = 3  # how fast steering angle changes
        self.gear = 1  # 1 for forward, -1 for reverse

    def update(self, dt, keys):
        # Handle acceleration/braking
        if keys[pygame.K_UP]:
            if self.speed < self.max_speed:
                self.speed += self.acceleration
            self.gear = 1
        elif keys[pygame.K_DOWN]:
            if self.speed > self.min_speed:
                self.speed -= self.acceleration
            self.gear = -1
        else:
            # Apply friction to slow down gradually
            if self.speed > 0:
                self.speed -= self.friction
                if self.speed < 0:
                    self.speed = 0
            elif self.speed < 0:
                self.speed += self.friction
                if self.speed > 0:
                    self.speed = 0

        # Handle steering only if moving
        if abs(self.speed) > 0.1:
            if keys[pygame.K_LEFT]:
                self.steering_angle += self.steering_speed
                if self.steering_angle > self.max_steering:
                    self.steering_angle = self.max_steering
            elif keys[pygame.K_RIGHT]:
                self.steering_angle -= self.steering_speed
                if self.steering_angle < -self.max_steering:
                    self.steering_angle = -self.max_steering
            else:
                # Return steering to 0 gradually
                if self.steering_angle > 0:
                    self.steering_angle -= self.steering_speed
                    if self.steering_angle < 0:
                        self.steering_angle = 0
                elif self.steering_angle < 0:
                    self.steering_angle += self.steering_speed
                    if self.steering_angle > 0:
                        self.steering_angle = 0

            # Update angle based on steering and speed
            # Turning radius inversely proportional to steering angle and speed
            turn = self.steering_angle * (self.speed / self.max_speed)
            self.angle += turn * dt * 60  # scale by dt and FPS

        # Update position
        rad = math.radians(self.angle)
        self.x += math.cos(rad) * self.speed * dt * 60
        self.y -= math.sin(rad) * self.speed * dt * 60

        # Update rectangle for rendering
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def draw(self, surface):
        rotated = pygame.transform.rotate(self.image, self.angle)
        rect = rotated.get_rect(center=(self.x, self.y))
        surface.blit(rotated, rect.topleft)

# Simple rectangular track boundaries
TRACK_MARGIN = 50
TRACK_RECT = pygame.Rect(TRACK_MARGIN, TRACK_MARGIN, WIDTH - 2*TRACK_MARGIN, HEIGHT - 2*TRACK_MARGIN)

def draw_track(surface):
    surface.fill(GRAY)
    # Draw outer track border
    pygame.draw.rect(surface, BLACK, TRACK_RECT, 5)
    # Draw inner grass or offroad
    inner_rect = TRACK_RECT.inflate(-100, -100)
    pygame.draw.rect(surface, GREEN, inner_rect)

def check_collision(car):
    # Check if car is inside the track rect and outside inner grass rect
    inner_rect = TRACK_RECT.inflate(-100, -100)
    car_point = pygame.math.Vector2(car.x, car.y)
    if not TRACK_RECT.collidepoint(car_point):
        return True
    if inner_rect.collidepoint(car_point):
        return True
    return False

def draw_hud(surface, car):
    # Speed
    speed_text = font.render(f"Speed: {car.speed:.2f}", True, WHITE)
    surface.blit(speed_text, (10, 10))
    # Gear
    gear_str = "R" if car.gear == -1 else "D"
    gear_text = font.render(f"Gear: {gear_str}", True, WHITE)
    surface.blit(gear_text, (10, 35))
    # Instructions
    instructions = [
        "Controls:",
        "Arrow Up: Accelerate",
        "Arrow Down: Brake/Reverse",
        "Arrow Left/Right: Steer",
        "R: Reset Position",
        "ESC: Quit"
    ]
    for i, line in enumerate(instructions):
        text = font.render(line, True, WHITE)
        surface.blit(text, (10, HEIGHT - 20*(len(instructions)-i)))

def main():
    car = Car(WIDTH//2, HEIGHT//2)
    dt = 0
    running = True

    while running:
        dt = clock.tick(60) / 1000  # delta time in seconds

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    # Reset car position
                    car.x, car.y = WIDTH//2, HEIGHT//2
                    car.angle = 0
                    car.speed = 0
                    car.steering_angle = 0

                if event.key == pygame.K_ESCAPE:
                    running = False

        keys = pygame.key.get_pressed()
        car.update(dt, keys)

        # Collision detection
        if check_collision(car):
            car.speed = 0  # Stop car on collision

        draw_track(screen)
        car.draw(screen)
        draw_hud(screen, car)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
