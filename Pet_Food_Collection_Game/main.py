import pygame
import random
import sys

pygame.init()

# Screen settings
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 400
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pet Food Collection Game")

CLOCK = pygame.time.Clock()
FPS = 60
MOVEMENT_SPEED = 4

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (110, 180, 105)
BROWN = (145, 85, 45)
DARK_BROWN = (75, 42, 25)
CREAM = (255, 224, 175)
ORANGE = (245, 145, 35)

# Font
FONT_SIZE = 32
font = pygame.font.SysFont("Arial", FONT_SIZE)
small_font = pygame.font.SysFont("Arial", 18)

# Background image
try:
    background_image = pygame.image.load("pet_bg.jpg").convert()
    background_image = pygame.transform.scale(
        background_image, (SCREEN_WIDTH, SCREEN_HEIGHT)
    )
except pygame.error:
    background_image = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background_image.fill((174, 218, 235))
    pygame.draw.rect(
        background_image, GREEN,
        (0, SCREEN_HEIGHT // 2, SCREEN_WIDTH, SCREEN_HEIGHT // 2)
    )
    pygame.draw.circle(background_image, (255, 226, 120), (430, 65), 30)


# Create pet image
def make_pet_image():
    surface = pygame.Surface((58, 58), pygame.SRCALPHA)

    # Ears
    pygame.draw.ellipse(surface, DARK_BROWN, (5, 5, 17, 27))
    pygame.draw.ellipse(surface, DARK_BROWN, (37, 5, 17, 27))

    # Body and head
    pygame.draw.ellipse(surface, BROWN, (5, 20, 48, 35))
    pygame.draw.circle(surface, BROWN, (29, 23), 21)

    # Face
    pygame.draw.ellipse(surface, CREAM, (18, 27, 23, 16))
    pygame.draw.circle(surface, BLACK, (21, 20), 3)
    pygame.draw.circle(surface, BLACK, (37, 20), 3)
    pygame.draw.circle(surface, DARK_BROWN, (29, 32), 3)

    # Paws
    pygame.draw.ellipse(surface, CREAM, (8, 46, 17, 9))
    pygame.draw.ellipse(surface, CREAM, (33, 46, 17, 9))

    return surface


# Create food image
def make_food_image():
    surface = pygame.Surface((34, 30), pygame.SRCALPHA)

    pygame.draw.circle(surface, ORANGE, (8, 8), 7)
    pygame.draw.circle(surface, ORANGE, (8, 22), 7)
    pygame.draw.circle(surface, ORANGE, (26, 8), 7)
    pygame.draw.circle(surface, ORANGE, (26, 22), 7)
    pygame.draw.rect(surface, ORANGE, (8, 8, 18, 14))

    return surface


# Pet class
class Pet(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()

        self.image = make_pet_image()
        self.rect = self.image.get_rect()

        self.rect.x = 35
        self.rect.y = 165

    def move(self, x_change, y_change):

        self.rect.x = max(
            0,
            min(
                SCREEN_WIDTH - self.rect.width,
                self.rect.x + x_change
            )
        )

        self.rect.y = max(
            0,
            min(
                SCREEN_HEIGHT - self.rect.height,
                self.rect.y + y_change
            )
        )


# Food class
class Food(pygame.sprite.Sprite):

    def __init__(self, avoid_rect=None):
        super().__init__()

        self.image = make_food_image()
        self.rect = self.image.get_rect()

        self.place(avoid_rect)

    def place(self, avoid_rect=None):

        for _ in range(100):

            self.rect.x = random.randint(
                10, SCREEN_WIDTH - self.rect.width - 10
            )

            self.rect.y = random.randint(
                45, SCREEN_HEIGHT - self.rect.height - 10
            )

            if avoid_rect is None or not self.rect.colliderect(
                avoid_rect.inflate(35, 35)
            ):
                return


# Create sprite groups
all_sprites = pygame.sprite.Group()
food_group = pygame.sprite.Group()

# Create pet and food
pet = Pet()
food = Food(pet.rect)

all_sprites.add(pet, food)
food_group.add(food)

food_collected = False
running = True


# Main game loop
while running:

    CLOCK.tick(FPS)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    # Draw background
    SCREEN.blit(background_image, (0, 0))

    if not food_collected:

        # Get keyboard input
        keys = pygame.key.get_pressed()

        x_change = (
            int(keys[pygame.K_RIGHT]) -
            int(keys[pygame.K_LEFT])
        ) * MOVEMENT_SPEED

        y_change = (
            int(keys[pygame.K_DOWN]) -
            int(keys[pygame.K_UP])
        ) * MOVEMENT_SPEED

        # Move pet
        pet.move(x_change, y_change)

        # Draw sprites
        all_sprites.draw(SCREEN)

        # Check collision
        if pygame.sprite.spritecollide(pet, food_group, True):

            food_collected = True

    else:

        # Display completion message
        message = font.render(
            "Food Collected!", True, BLACK
        )

        text_x = (
            SCREEN_WIDTH - message.get_width()
        ) // 2

        text_y = (
            SCREEN_HEIGHT - message.get_height()
        ) // 2

        SCREEN.blit(message, (text_x, text_y))

        # Keep pet visible
        SCREEN.blit(pet.image, pet.rect)

    # Display instructions
    label = small_font.render(
        "PET FOOD COLLECTION", True, DARK_BROWN
    )

    SCREEN.blit(label, (12, 12))

    help_text = small_font.render(
        "Arrow keys: Move | ESC: Quit", True, DARK_BROWN
    )

    SCREEN.blit(
        help_text,
        (12, SCREEN_HEIGHT - 25)
    )

    pygame.display.flip()


pygame.quit()
sys.exit()