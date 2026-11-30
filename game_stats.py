"""
Program Name: Frozen Planet Defense - Track 2
Author: Misker Negash
Purpose: Track player lives, game levels, and saved scores.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 29, 2026
"""
from pathlib import Path
import json


from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class GameStats():
    """Track player lives, game levels, and saved scores."""
    def __init__(self, game: 'AlienInvasion') -> None:
        """Initialize game statistics and load saved scores."""
        self.game = game
        self.settings = game.settings
        self.max_score = 0
        self.init_saved_scores()
        self.reset_stats()

    def init_saved_scores(self):
     
        """Load the saved high score or initialize the scores file."""
        self.path = self.settings.scores_file
        self.hi_score = 0

        if self.path.exists():
            try:
                contents = self.path.read_text().strip()

                if contents:
                    scores = json.loads(contents)
                    self.hi_score = scores.get('hi_score', 0)
                    return

            except (json.JSONDecodeError, OSError, AttributeError):
                print("Saved scores are empty or invalid.")

        self.save_scores()

    
    def save_scores(self) -> None:
        scores = {
            'hi_score': self.hi_score
        }
        contents = json.dumps(scores, indent=4)
        try:
            self.path.write_text(contents)
        except FileNotFoundError as e:
            print(f'File Not Found: {e}')


    def reset_stats(self) -> None:
        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1
    
    def update(self, collisions) -> None:
        # update score
        self._update_score(collisions)
        #update max_score
        self._update_max_score(collisions)
        #update hi_score
        self._update_hi_score(collisions)

    def _update_max_score(self, collisions):
            if self.score > self.max_score:
              self.max_score = self.score
            #print(f'Max: {self.max_score}')
        # update max_score
    def _update_hi_score(self, collisions):
                if self.score > self.hi_score:
                  self.hi_score = self.score
                #print(f'Max: {self.max_score}')
            # update max_score
        

    def _update_score(self, collisions):
        for alien in collisions.values():
            self.score += self.settings.alien_points
            #print(f'Basic: {self.score}')
        
    def update_level(self):
        self.level += 1
        print(self.level)
