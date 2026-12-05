import random

import arcade

WINDOW_SIZE = (1280, 720)
WINDOW_TITLE = "Platformer"


class GameView(arcade.Window):
    def __init__(self) -> None:
        super().__init__(*WINDOW_SIZE, WINDOW_TITLE)

        self.player_texture = arcade.load_texture(
            ":resources:images/animated_characters/female_adventurer/femaleAdventurer_idle.png",
        )
        self.player_sprites = []
        for _ in range(500):
            player_sprite = arcade.Sprite(self.player_texture)
            player_sprite.center_x = 400 * random.random()
            player_sprite.center_y = 500 * random.random()
            self.player_sprites.append(player_sprite)

    def setup(self) -> None:
        pass

    def on_draw(self) -> None:
        self.clear(color=arcade.color.BLUE_BELL)
        for player_sprite in self.player_sprites:
            arcade.draw_sprite(player_sprite)


def main() -> None:
    window = GameView()
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
