class Settings:
    """Класс для хранения всех настроек игры "Инопланетное вторжение"."""
    def __init__(self):
        """Инициализирует статические настройки игры."""
        # Параметры экрана
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (170, 150, 190)
        
        # Настройки корабля
        self.ship_speed = 2
        self.ship_limit = 3
        
        # Параметры снаряда
        self.bullet_speed = 3
        self.bullet_width = 7
        self.bullet_height = 19
        self.bullet_color = (240, 150, 10) 
        self.bullets_allowed = 3       
        
        # Настройки пришельцев
        self.alien_speed = 40
        self.fleet_drop_speed = 50
        # fleet_direction = 1 обозначает движение вправо; а -1 — влево.
        self.fleet_direction = 1
        
        # Темп ускорения игры
        self.speedup_scale = 1.4
        self.initialize_dynamic_settings()
        
    def initialize_dynamic_settings(self):
        """Инициализирует настройки, изменяющиеся в ходе игры."""
        self.ship_speed = 2
        self.bullet_speed = 3
        self.alien_speed = 40.0
        # fleet_direction = 1 обозначает движение вправо; а -1 — влево.
        self.fleet_direction = 1
        
        # Подсчет очков
        self.alien_points = 1
        
    
    def increase_speed(self):
        """Увеличивает настройки скорости."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale    
        