"""
Program Name: Frozen Planet Defense - Track 2
Author: Misker Negash
Purpose: Manage the main game loop, spaceship movement, and custom assets.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 22, 2026
"""

import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship 
from arsenal import Arsenal
from alien_fleet import AlienFleet
from time import sleep
from button import Button
from hud import HUD

class AlienInvasion:
    """Manage the Frozen Planet Defense game."""
    def __init__(self) -> None:
        """Initialize the game settings, assets, sounds, and sprites."""
        pygame.init()
        # Milestone 2: Create the V-shaped alien fleet.
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()
       # self .game_stats = GameStats(self)
       # self.hud = HUD(self)    
        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h)
            )
        pygame.display.set_caption(self.settings.name)
        
        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(self.bg,
            (self.settings.screen_w, self.settings.screen_h)
            )
        # Final Submission - Disabled for Milestone 1
        #self .game_stats = GameStats(self)
       # self.hud = HUD(self) 
        self.running = True
        self.clock = pygame.time.Clock()
        
        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.7)
                # Load the frozen-themed background music.
        pygame.mixer.music.load(
            str(self.settings.background_music)
        )
        pygame.mixer.music.set_volume(0.3)

        self.impact_sound = pygame.mixer.Sound(str(self.settings.impact_sound))
        self.impact_sound.set_volume(0.7)
                # Final Submission: Load the Play button click sound.
        self.button_click_sound = pygame.mixer.Sound(
            str(self.settings.button_click_sound)
        )
        self.button_click_sound.set_volume(0.7)
        
        self.ship = Ship(self, Arsenal(self))
        # Milestone 2: Create the V-shaped alien fleet.
        self.alien_fleet = AlienFleet(self)
        # Milestone 2: Track spaceship lives.
        self.game_stats = GameStats(self)
        self.hud = HUD(self)
        # Milestone 2 - Alien fleet disabled
        #self.alien_fleet = AlienFleet(self)
        #self.alien_fleet.create_fleet()
        
        # Final Submission - Play button disabled
        self.play_button = Button(self, 'Play')

        # Wait for the player to click Play.
        self.game_active =False
        
    
    def run_game(self) -> None:
        """Run the main game loop."""
        while self.running:
            self._check_events()

            if not self.running:
                break

            if self.game_active:
                self.ship.update()
                self.alien_fleet.update_fleet()
                self._check_laser_hits()
                self._check_ship_hits()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

        pygame.quit()


    def _check_laser_hits(self) -> None:
        """Remove aliens and lasers when they collide."""

        collisions = self.alien_fleet.check_collisions(
            self.ship.arsenal.arsenal
        )

        if collisions:
            self.impact_sound.play()
            print(f"Aliens destroyed: {len(collisions)}")
                # Add 50 points for each destroyed alien.
                        # Award points for destroyed aliens.
            points = len(collisions) * self.settings.alien_points
            self.game_stats.score += points

            # Update the high score if the player beats it.
            if self.game_stats.score > self.game_stats.hi_score:
                self.game_stats.hi_score = self.game_stats.score
            
            self.hud.game_stats = self.game_stats
            # Refresh the HUD.
            self.hud.update_scores()

     
                # Increase the level after destroying all aliens.
        if self.alien_fleet.check_destroyed_status():
            self.game_stats.level += 1
            self.hud.game_stats = self.game_stats
            self.hud.update_level()
            self.alien_fleet.create_fleet()
    
    

    
    def _check_ship_hits(self) -> None:
        """Lose a life when an alien hits the ship or screen bottom."""

        ship_hit = pygame.sprite.spritecollideany(
            self.ship, self.alien_fleet.fleet
        )

        bottom_hit = self.alien_fleet.check_fleet_bottom()

        if ship_hit or bottom_hit:
            self.game_stats.ships_left -= 1

            #print(f"Lives remaining: {self.game_stats.ships_left}")
            print("HUD lives:", self.hud.game_stats.ships_left)

            if self.game_stats.ships_left <= 0:
                self.game_active = False

                # Stop background music and load GAME OVER music.
                pygame.mixer.music.stop()
                pygame.mixer.music.load(
                    str(self.settings.game_over_music)
                )
                pygame.mixer.music.set_volume(0.4)

                # Repeat GAME OVER music until PLAY is clicked.
                pygame.mixer.music.play(-1)

                print("GAME OVER!")
            else:
                self.ship.arsenal.arsenal.empty()
                self.alien_fleet.create_fleet()
                self.ship._center_ship()

    def _check_game_status(self) -> None:
    
     if self.game_stats.ships_left > 0:
        self.game_stats.ships_left -= 1
        self._reset_level()
        sleep(0.5)
     else: 
      self.game_active = False


    def _reset_level(self) -> None:
        self.ship.arsenal.arsenal.empty()
        self.alien_fleet.fleet.empty()
        self.alien_fleet.create_fleet()

    
     
    def restart_game(self):
        """Reset the game and start again with three lives."""
        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()
        # update HUD scores
        # reset level
        self._reset_level()
        self.ship._center_ship()

         # Stop any previous spaceship movement.
        self.ship.moving_left = False
        self.ship.moving_right = False

        self.game_active = True
        pygame.mouse.set_visible(False)
                # Play background music continuously.
                # Stop GAME OVER music and restart background music.
        pygame.mixer.music.stop()
        pygame.mixer.music.load(
            str(self.settings.background_music)
        )
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)
     
    def _update_screen(self):
        """Draw only the custom background, ship, and lasers."""
        self.screen.blit(self.bg, (0, 0))
        self.ship.draw()
        # Milestone 2: Display the V-shaped aliens.
        self.alien_fleet.draw()
        self.hud.draw()
          # Display Play when the game is inactive.
        if not self.game_active:
            self.play_button.draw()
            pygame.mouse.set_visible(True)

         # Show GAME OVER after losing all three lives.
            if self.game_stats.ships_left <= 0:
                game_over_image = self.play_button.font.render(
                    "GAME OVER", True, (255, 255, 255)
                )

                game_over_rect = game_over_image.get_rect(
                    center=(
                        self.settings.screen_w // 2,
                        self.settings.screen_h // 2 - 110
                    )
                )

                self.screen.blit(game_over_image, game_over_rect)


        pygame.display.flip()

    
    
    def _check_events(self) -> None:
        """Handle keyboard, mouse, and window events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if self.game_active or event.key == pygame.K_q:
                    self._check_keydown_events(event)

            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

            # Final Submission: Activate the Play button.
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if not self.game_active:
                    if self.play_button.check_clicked(event.pos):
                        self.button_click_sound.play()
                        self.restart_game()


    #def check_button_clicked(self):
        #mouse_pos = pygame.mouse.get_pos()
        #if self.play_button.check_clicked(mouse_pos):
            #self.restart_game()

    def _check_keyup_events(self, event) -> None:
            if event.key == pygame.K_RIGHT:
             self.ship.moving_right = False
            elif event.key == pygame.K_LEFT:
             self.ship.moving_left = False


    def _check_keydown_events(self, event) -> None:
           if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
           elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
           elif event.key == pygame.K_SPACE:
            if self.ship.fire():
                self.laser_sound.play()
                self.laser_sound.fadeout(250)
           elif event.key == pygame.K_q:
            self.running = False

if __name__ == '__main__':
     ai = AlienInvasion()
     ai.run_game()
    
