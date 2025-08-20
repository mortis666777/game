import pygame, random, sys

pygame.init()
WIDTH, HEIGHT = 480, 480
CELL_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake with Shawarma")
clock = pygame.time.Clock()

snake_img   = pygame.image.load("snake_segment.png").convert_alpha()
shawarma_img = pygame.image.load("shawarma.png").convert_alpha()
snake_img    = pygame.transform.scale(snake_img,   (CELL_SIZE, CELL_SIZE))
shawarma_img = pygame.transform.scale(shawarma_img, (CELL_SIZE, CELL_SIZE))

snake = [(12, 15)]
direction = (1, 0)
apple = (random.randrange(WIDTH // CELL_SIZE),
         random.randrange(HEIGHT // CELL_SIZE))
score = 0
game_over = False

def draw():
    screen.fill((0,0,0))
    for seg in snake:
        screen.blit(snake_img, (seg[0]*CELL_SIZE, seg[1]*CELL_SIZE))
    screen.blit(shawarma_img, (apple[0]*CELL_SIZE, apple[1]*CELL_SIZE))
    font = pygame.font.SysFont("Arial", 24)
    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (10,10))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and not game_over:
            if event.key == pygame.K_UP and direction != (0,1):  direction = (0,-1)
            if event.key == pygame.K_DOWN and direction != (0,-1):direction = (0,1)
            if event.key == pygame.K_LEFT and direction != (1,0): direction = (-1,0)
            if event.key == pygame.K_RIGHT and direction != (-1,0):direction = (1,0)

    if not game_over:
        nx = snake[0][0] + direction[0]
        ny = snake[0][1] + direction[1]
        max_x = WIDTH // CELL_SIZE
        max_y = HEIGHT // CELL_SIZE
        if nx < 0 or ny < 0 or nx >= max_x or ny >= max_y or (nx, ny) in snake:
            game_over = True
        snake.insert(0, (nx, ny))
        if (nx, ny) == apple:
            score += 1
            apple = (random.randrange(max_x), random.randrange(max_y))
        else:
            snake.pop()
        speed = 6 + score * 0.4
        draw()
        pygame.display.flip()
        pygame.time.delay(10)
        clock.tick(speed)
    else:
        screen.fill((0,0,0))
        font = pygame.font.SysFont("Arial", 40)
        text1 = font.render("GAME OVER", True, (255,255,255))
        text2 = font.render(f"Score ×5 = {score*5}", True, (255,255,255))
        screen.blit(text1,(WIDTH//2-text1.get_width()//2, HEIGHT//2-40))
        screen.blit(text2,(WIDTH//2-text2.get_width()//2, HEIGHT//2+5))
        pygame.display.flip()
        pygame.time.delay(10)

pygame.quit()