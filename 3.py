import pygame
import random

# Initialize Pygame
pygame.init()

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tank Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Load tank images
TANK_IMAGES = {
    'U': pygame.image.load('tankforward.png'),
    'D': pygame.image.load('tankback.png'),
    'L': pygame.image.load('tankleft.png'),
    'R': pygame.image.load('tankright.png')
}


# Tank class
class Tank(pygame.sprite.Sprite):
    def __init__(self, x, y, speed=3):
        super().__init__()
        self.rect = pygame.Rect(x, y, 50, 50)
        self.speed = speed
        self.direction = 'D'
        self.max_bullets = 3
        self.bullets_count = 0
        self.update_image()

    def update_image(self):
        self.image = TANK_IMAGES.get(self.direction)
        if self.image:
            self.rect = self.image.get_rect(center=self.rect.center)

    def move(self, walls):
        if self.direction == 'U':
            next_pos = self.rect.move(0, -self.speed)
        elif self.direction == 'D':
            next_pos = self.rect.move(0, self.speed)
        elif self.direction == 'L':
            next_pos = self.rect.move(-self.speed, 0)
        elif self.direction == 'R':
            next_pos = self.rect.move(self.speed, 0)

        if any(wall.collide_with_position(next_pos) for wall in walls):
            return
        self.rect = next_pos

    def change_direction(self, direction):
        if direction in TANK_IMAGES:
            self.direction = direction
            self.update_image()

    def fire(self, bullets_group):
        if self.bullets_count < self.max_bullets:
            bullet = Bullet(self.rect.centerx, self.rect.centery, self.direction, self)
            bullets_group.add(bullet)
            self.bullets_count += 1


# Player Tank
class PlayerTank(Tank):
    def update(self, walls, bullets_group):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.change_direction('U')
        elif keys[pygame.K_DOWN]:
            self.change_direction('D')
        elif keys[pygame.K_LEFT]:
            self.change_direction('L')
        elif keys[pygame.K_RIGHT]:
            self.change_direction('R')
        if keys[pygame.K_SPACE]:
            self.fire(bullets_group)
        self.move(walls)


# Enemy Tank
class EnemyTank(Tank):
    def __init__(self, x, y, speed=3, player=None):
        super().__init__(x, y, speed)
        self.player = player
        self.direction = random.choice(['U', 'D', 'L', 'R'])

    def move(self, walls):
        dx = self.player.rect.centerx - self.rect.centerx
        dy = self.player.rect.centery - self.rect.centery
        if abs(dx) > abs(dy):
            self.change_direction('R' if dx > 0 else 'L')
        else:
            self.change_direction('D' if dy > 0 else 'U')
        if not self.check_for_collision(walls):
            super().move(walls)
        else:
            self.change_direction(random.choice(['U', 'D', 'L', 'R']))

    def check_for_collision(self, walls):
        next_pos = self.rect.move(0, -self.speed) if self.direction == 'U' else \
            self.rect.move(0, self.speed) if self.direction == 'D' else \
                self.rect.move(-self.speed, 0) if self.direction == 'L' else \
                    self.rect.move(self.speed, 0)
        return any(wall.collide_with_position(next_pos) for wall in walls)


# Bullet class
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, owner):
        super().__init__()
        self.image = pygame.Surface((5, 10))
        self.image.fill(RED)
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.speed = 5
        self.owner = owner

    def update(self, walls, all_sprites):
        if self.direction == 'U':
            self.rect.y -= self.speed
        elif self.direction == 'D':
            self.rect.y += self.speed
        elif self.direction == 'L':
            self.rect.x -= self.speed
        elif self.direction == 'R':
            self.rect.x += self.speed

        # Check for collisions
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                self.kill()
        for sprite in all_sprites:
            if isinstance(sprite, Tank) and sprite != self.owner and pygame.sprite.collide_rect(self, sprite):
                self.kill()
                sprite.kill()
                return sprite  # Return the tank hit
        return None


# Wall class
class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft=(x, y))

    def collide_with_position(self, position):
        return self.rect.colliderect(position)


# Main game loop
def game_loop():
    running = True
    all_sprites = pygame.sprite.Group()
    bullets_group = pygame.sprite.Group()
    walls = [Wall(300, 300, 100, 20), Wall(400, 300, 100, 20)]

    player_tank = PlayerTank(100, 100)
    enemy_tank = EnemyTank(600, 100, player=player_tank)

    all_sprites.add(player_tank, enemy_tank, *walls)

    game_status = None  # None: running, 'success': success, 'fail': failure

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Update logic
        player_tank.update(walls, bullets_group)
        enemy_tank.move(walls)
        enemy_tank.fire(bullets_group)

        for bullet in bullets_group.sprites():
            result = bullet.update(walls, all_sprites)
            if result == enemy_tank:
                game_status = 'success'
                running = False
            elif result == player_tank:
                game_status = 'fail'
                running = False

        # Check tank collision
        if pygame.sprite.collide_rect(player_tank, enemy_tank):
            game_status = 'fail'
            running = False

        # Draw everything
        screen.fill(WHITE)
        all_sprites.draw(screen)
        bullets_group.draw(screen)
        pygame.display.flip()
        pygame.time.Clock().tick(30)

    print("Game Success!" if game_status == 'success' else "Game Over!")
    pygame.quit()


if __name__ == "__main__":
    game_loop()

