"""
Program Name: Frozen Planet Defense - Track 2
Author: Misker Negash
Purpose: Control spaceship movement, positioning, drawing, and firing.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 29, 2026
"""
import pygame
from typing import TYPE_CHECKING
from arsenal import Arsenal


if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Ship:
    """Manage the player's spaceship."""
    def __init__(self, game: 'AlienInvasion', arsenal) -> None:
        """Initialize the spaceship and set its starting position."""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = self.screen.get_rect()
         
        self.image = pygame.image.load(self.settings.ship_file)

        self.image = pygame.transform.scale(
            self.image,
            (self.settings.ship_w, self.settings.ship_h)
        )

        self.rect = self.image.get_rect()
        self._center_ship()
        self.moving_right = False
        self.moving_left = False
        self.arsenal = arsenal

    def _center_ship(self) -> None:
     """Position the spaceship slightly above the bottom of the screen."""
     self.rect.midbottom = (
        self.boundaries.centerx,
        self.boundaries.bottom - 30
    )
     self.x = float(self.rect.x)
    def update(self) -> None:
    # updating the position of the ship
     self._update_ship_movement()
     self.arsenal.update_arsenal()
    def _update_ship_movement(self):
        temp_speed =  self.settings.ship_speed

        if self.moving_right and self.rect.right < self.boundaries.right:
           self.x += temp_speed

        if self.moving_left and self.rect.left > self.boundaries.left:
           self.x -= temp_speed

        self.rect.x = self.x

    def draw(self) -> None:
     self.arsenal.draw()
     self.screen.blit(self.image, self.rect)

    def fire(self) -> bool:
     return self.arsenal.fire_bullet()
    def check_collisions(self, other_group) -> bool:
     if pygame.sprite.spritecollideany(self, other_group):
        self._center_ship()
        return True

     return False