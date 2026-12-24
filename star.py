import pygame
from pygame.sprite import Sprite


class Star(Sprite):
    """Класс, представляющий одну анимированную звезду."""

    _cached_frames = None
    _cached_scale = None

    FRAME_FILES = [
        "images/frame_00_delay-0.25s.bmp",
        "images/frame_01_delay-0.25s.bmp",
        "images/frame_02_delay-0.25s.bmp",
    ]

    def __init__(self, ai_game, x, y, scale=1.0, animation_delay=0.25):
        """Инициализирует звезду и задаёт её позицию на экране."""
        super().__init__()
        self.screen = ai_game.screen
        self.animation_delay = animation_delay
        self.anim_timer = 0.0

        self.frames = self._load_frames(scale)
        self.frame_index = 0
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    @classmethod
    def _load_frames(cls, scale):
        """Загружает 4 кадра BMP, убирает белый фон и масштабирует."""
        if cls._cached_frames is not None and cls._cached_scale == scale:
            return cls._cached_frames

        loaded_frames = []
        for path in cls.FRAME_FILES:
            raw_frame = pygame.image.load(path)
            raw_frame.set_colorkey((255, 255, 255))
            frame = raw_frame.convert_alpha()

            if scale != 1.0:
                new_w = max(1, int(frame.get_width() * scale))
                new_h = max(1, int(frame.get_height() * scale))
                frame = pygame.transform.scale(frame, (new_w, new_h))

            loaded_frames.append(frame)

        cls._cached_frames = loaded_frames
        cls._cached_scale = scale
        return cls._cached_frames

    def update(self, dt=1 / 60):
        """Обновляет кадр анимации звезды."""
        self.anim_timer += dt
        if self.anim_timer >= self.animation_delay:
            self.anim_timer -= self.animation_delay
            self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.image = self.frames[self.frame_index]