import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """Класс, представляющий одного пришельца."""
    
    def __init__(self, ai_game):
        """Инициализирует пришельца, режет спрайт-лист и задает его начальную позицию."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        
        # Загрузка изображения пришельца и назначение атрибута rect.
        sheet = pygame.image.load('images/alien.bmp').convert_alpha()
        sheet_width, sheet_height = sheet.get_size()
        frame_width = sheet_width // 3

        scale_factor = 0.8
        scaled_w = int(frame_width * scale_factor)
        scaled_h = int(sheet_height * scale_factor)

        self.frames = []
        for i in range(3):
            rect = pygame.Rect(i * frame_width, 0, frame_width, sheet_height)
            frame = sheet.subsurface(rect).copy()
            scaled_frame = pygame.transform.scale(frame, (scaled_w, scaled_h))
            self.frames.append(scaled_frame)

        self.frame_index = 0
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect()
        
        # Каждый новый пришелец появляется в левом верхнем углу экрана.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        # Сохранение точной горизонтальной позиции пришельца.
        self.x = float(self.rect.x)
        
        # Таймер анимации (в секундах)
        self.animation_delay = 0.30
        self.anim_timer = 0.0
        
    def check_edges(self):
        """Возвращает True, если пришелец находится у края экрана."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)
            
    def update(self, dt=1 / 60):
        """Перемещает пришельца вправо и обновляет кадр анимации."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction * dt
        self.rect.x = self.x
        
        self.anim_timer += dt
        if self.anim_timer >= self.animation_delay:
            self.anim_timer -= self.animation_delay
            self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.image = self.frames[self.frame_index]