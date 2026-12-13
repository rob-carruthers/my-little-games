import random

import arcade

WINDOW_SIZE = (1280, 720)
WINDOW_TITLE = "Platformer"
TILE_SCALING = 0.5


def add_animal(x: int) -> arcade.Sprite:
    texture = arcade.load_texture(
        ":resources:images/animated_characters/female_adventurer/femaleAdventurer_idle.png",
    )
    sprite = arcade.Sprite(texture)
    sprite.center_x = x
    sprite.center_y = 600

    return sprite


class GameView(arcade.Window):
    def __init__(self) -> None:
        super().__init__(*WINDOW_SIZE, WINDOW_TITLE)

        self.animal_list = arcade.SpriteList()
        self.velocity: dict[arcade.Sprite, float] = {}

        self.platform_list = arcade.SpriteList(use_spatial_hash=True)
        self.trampoline_list = arcade.SpriteList(use_spatial_hash=False)

        self.gravity = 0.5
        self.bounce_speed = 15

        for x in range(0, WINDOW_SIZE[0] - 30, 64):
            wall = arcade.Sprite(":resources:images/tiles/grassMid.png", scale=TILE_SCALING)
            wall.center_x = x
            wall.center_y = 32
            self.platform_list.append(wall)

        for x in range(256, 768, 64):
            wall = arcade.Sprite(":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING)
            wall.position = (x, 96)
            self.trampoline_list.append(wall)

    def setup(self) -> None:
        pass

    def on_draw(self) -> None:
        self.clear(color=arcade.color.BLUE_BELL)
        # Draw our sprites
        self.animal_list.draw()
        self.platform_list.draw()
        self.trampoline_list.draw()

    def on_key_press(self, symbol: int, modifiers: int) -> None:
        """Call whenever a key is pressed."""
        if symbol == arcade.key.SPACE:
            animal = add_animal(random.randint(205, 600))
            self.animal_list.append(animal)
            self.velocity[animal] = 0.0

    def bounce_check(self, animal: arcade.Sprite, previous_bottom: int):
        if self.velocity[animal] <= 0:
            for platform in self.platform_list:
                if (
                    previous_bottom >= platform.top
                    and animal.bottom <= platform.top
                    and arcade.check_for_collision(animal, platform)
                ):
                    animal.bottom = platform.top
                    self.velocity[animal] = 0
                    break

            for trampoline in self.trampoline_list:
                if (
                    previous_bottom >= trampoline.top
                    and animal.bottom <= trampoline.top
                    and arcade.check_for_collision(animal, trampoline)
                ):
                    animal.bottom = trampoline.top
                    self.velocity[animal] = self.bounce_speed
                    break

    def on_update(self, delta_time: float) -> None:
        for animal in self.animal_list:
            previous_bottom = animal.bottom
            self.velocity[animal] -= self.gravity
            animal.center_y += self.velocity[animal]

            self.bounce_check(animal, previous_bottom)


def main() -> None:
    window = GameView()
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
