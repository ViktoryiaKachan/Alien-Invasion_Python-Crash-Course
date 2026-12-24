import pygame.font
from pygame.sprite import Group

from ship import Ship

class Scoreboard:
    """Класс для вывода игровой информации."""
    
    def __init__(self, ai_game):
        """Инициализирует атрибуты подсчета очков."""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats
        # Настройки шрифта для вывода счета.
        self.text_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)
        # Подготовка изображений счетов.
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()
        
    def prep_score(self):
        """Преобразует текущий счет в графическое изображение."""
        score_str = str(self.stats.score)
        self.score_image = self.font.render(score_str, True,
                self.text_color, self.settings.bg_color)
        # Вывод счета в правой верхней части экрана.
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20
        
    def show_score(self):
        """Выводит счета, уровень и количество кораблей на экран."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.ships.draw(self.screen)
        
    def prep_high_score(self):
        """Преобразует рекордный счет в графическое изображение."""
        high_score = self.stats.high_score
        high_score_str = f"{high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True,
                                        self.text_color, self.settings.bg_color)
        
        # Рекорд выравнивается по центру верхней стороны экрана.
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top
        
        
    def check_high_score(self):
        """Проверяет, появился ли новый рекорд."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()
            
    def prep_level(self):
        """Преобразует уровень в графическое изображение."""
        level_str = str(self.stats.level)
        self.level_image = self.font.render(level_str, True,
                        self.text_color, self.settings.bg_color)
        
        # Уровень выводится под текущим счетом.
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10
        
    @staticmethod
    def _to_grayscale(surface):
        """Возвращает копию поверхности в оттенках серого с сохранением прозрачности."""
        size = surface.get_size()
        gray_surface = pygame.Surface(size, pygame.SRCALPHA)

        # Переводим RGB-каналы в градации серого через стандартные веса яркости.
        rgb = pygame.surfarray.array3d(surface).astype("float32")
        luminance = (
            0.299 * rgb[:, :, 0]
            + 0.587 * rgb[:, :, 1]
            + 0.114 * rgb[:, :, 2]
        ).clip(0, 255).astype("uint8")

        # Проще и надёжнее записать каналы напрямую в буфер gray_surface:
        pixels = pygame.surfarray.pixels3d(gray_surface)
        pixels[:, :, 0] = luminance
        pixels[:, :, 1] = luminance
        pixels[:, :, 2] = luminance
        del pixels

        if surface.get_masks()[3] or surface.get_flags() & pygame.SRCALPHA:
            alpha = pygame.surfarray.array_alpha(surface)
            pygame.surfarray.pixels_alpha(gray_surface)[:] = alpha
        elif surface.get_colorkey() is not None:
            gray_surface.set_colorkey(surface.get_colorkey())

        return gray_surface
    
    def prep_ships(self):
        """Сообщает количество оставшихся кораблей."""
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_game)
            
            new_width = max(1, ship.rect.width // 2)
            new_height = max(1, ship.rect.height // 2)
            scaled_image = pygame.transform.smoothscale(
                ship.image, (new_width, new_height)
            )
            ship.image = self._to_grayscale(scaled_image)

            ship.rect = ship.image.get_rect()
            ship.rect.x = 10 + ship_number * (ship.rect.width + 6)
            ship.rect.y = 10
            self.ships.add(ship)
