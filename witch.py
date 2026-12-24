import pygame
class Witch:
    """Класс для управления ведьмой."""
    def __init__(self, ai_game):
        """Инициализирует ведьму и задает её начальную позицию."""
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        
        # Загружает изображение корабля и получает прямоугольник.
        raw_image = pygame.image.load('images/edwina.bmp')
        # Уменьшаем размер пропорционально (например, в 1.5 раза меньше).
        scale_factor = 1 / 1.5
        new_width = int(raw_image.get_width() * scale_factor)
        new_height = int(raw_image.get_height() * scale_factor)

        # pygame.transform.smoothscale даёт более аккуратное сглаживание при масштабировании.
        self.image = pygame.transform.smoothscale(raw_image, (new_width, new_height))
        self.rect = self.image.get_rect()
        
        # Каждый новый корабль появляется у нижнего края экрана.
        self.rect.center = self.screen_rect.center
    
    def blitme(self):
        """Рисует корабль в текущей позиции."""
        self.screen.blit(self.image, self.rect)