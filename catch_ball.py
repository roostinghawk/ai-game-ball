import pygame
import random
import sys

# === 初始化 ===
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("接球小游戏 — Catch the Ball")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 36, bold=True)
small_font = pygame.font.SysFont("Arial", 22)

# === 配色 ===
BG_COLOR = (18, 18, 32)
PADDLE_COLOR = (100, 200, 255)
BALL_COLOR = (255, 120, 100)
TEXT_COLOR = (240, 240, 250)
GRAY = (100, 100, 120)

# === 游戏对象 ===
PADDLE_WIDTH, PADDLE_HEIGHT = 120, 18
BALL_RADIUS = 14
PADDLE_SPEED = 8
BASE_BALL_SPEED = 5

def reset_ball():
    return {
        "x": random.randint(BALL_RADIUS, WIDTH - BALL_RADIUS),
        "y": BALL_RADIUS,
        "speed": BASE_BALL_SPEED,
        "dx": random.choice([-2, -1, 0, 1, 2]),
    }

# === 主循环 ===
def main():
    paddle_x = (WIDTH - PADDLE_WIDTH) // 2
    paddle_y = HEIGHT - 40
    ball = reset_ball()
    score = 0
    running = True
    game_over = False

    while running:
        screen.fill(BG_COLOR)

        # ---- 事件处理 ----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game_over:
                    paddle_x = (WIDTH - PADDLE_WIDTH) // 2
                    ball = reset_ball()
                    score = 0
                    game_over = False

        # ---- 挡板移动 ----
        keys = pygame.key.get_pressed()
        if not game_over:
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                paddle_x -= PADDLE_SPEED
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                paddle_x += PADDLE_SPEED
            paddle_x = max(0, min(WIDTH - PADDLE_WIDTH, paddle_x))

            # ---- 鼠标控制 ----
            mouse_x, _ = pygame.mouse.get_pos()
            paddle_x = max(0, min(WIDTH - PADDLE_WIDTH, mouse_x - PADDLE_WIDTH // 2))

        # ---- 物理更新 ----
        if not game_over:
            ball["y"] += ball["speed"]
            ball["x"] += ball["dx"]
            # 左右反弹
            if ball["x"] - BALL_RADIUS <= 0 or ball["x"] + BALL_RADIUS >= WIDTH:
                ball["dx"] = -ball["dx"]
            ball["x"] = max(BALL_RADIUS, min(WIDTH - BALL_RADIUS, ball["x"]))

            # 碰撞检测：球与挡板
            paddle_rect = pygame.Rect(paddle_x, paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT)
            ball_rect = pygame.Rect(
                ball["x"] - BALL_RADIUS,
                ball["y"] - BALL_RADIUS,
                BALL_RADIUS * 2,
                BALL_RADIUS * 2,
            )
            if ball_rect.colliderect(paddle_rect) and ball["y"] + BALL_RADIUS >= paddle_y:
                score += 1
                ball = reset_ball()
                ball["speed"] = min(BASE_BALL_SPEED + score // 5, 14)

            # 掉到底部 → 游戏结束
            if ball["y"] + BALL_RADIUS >= HEIGHT:
                game_over = True

        # ---- 绘制 ----
        # 挡板（圆角矩形模拟）
        pygame.draw.rect(screen, PADDLE_COLOR, (paddle_x, paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT), border_radius=9)
        # 球
        pygame.draw.circle(screen, BALL_COLOR, (int(ball["x"]), int(ball["y"])), BALL_RADIUS)
        # 高光
        pygame.draw.circle(screen, (255, 200, 180), (int(ball["x"]) - 4, int(ball["y"]) - 4), 5)

        # 计分
        score_text = font.render(f"{score}", True, TEXT_COLOR)
        screen.blit(score_text, (20, 15))

        # 游戏结束
        if game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            screen.blit(overlay, (0, 0))
            go_text = font.render("游戏结束", True, (255, 100, 100))
            go_rect = go_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
            screen.blit(go_text, go_rect)
            restart_text = small_font.render("按 R 重新开始", True, GRAY)
            restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))
            screen.blit(restart_text, restart_rect)

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
