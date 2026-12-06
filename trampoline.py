import arcade

WINDOW_SIZE = (1280, 720)
WINDOW_TITLE = "Platformer"
TILE_SCALING = 0.5
PLAYER_MOVEMENT_SPEED = 5
ROTATION_SPEED = 3


class GameView(arcade.Window):
    def __init__(self) -> None:
        super().__init__(*WINDOW_SIZE, WINDOW_TITLE)

        self.player_texture = arcade.load_texture(
            ":resources:images/animated_characters/female_adventurer/femaleAdventurer_idle.png",
        )
        self.player_sprite = arcade.Sprite(self.player_texture)
        self.player_sprite.center_x = 64
        self.player_sprite.center_y = 600
        self.player_sprite.change_angle = ROTATION_SPEED

        self.animal_list = arcade.SpriteList()
        self.animal_list.append(self.player_sprite)

        self.platform_list = arcade.SpriteList(use_spatial_hash=True)
        self.trampoline_list = arcade.SpriteList(use_spatial_hash=False)

        self.player_velocity_y = 0
        self.gravity = 1
        self.jump_speed = 20
        self.bounce_speed = 25

        for x in range(0, WINDOW_SIZE[0] - 30, 64):
            wall = arcade.Sprite(":resources:images/tiles/grassMid.png", scale=TILE_SCALING)
            wall.center_x = x
            wall.center_y = 32
            self.platform_list.append(wall)

        for x in range(256, 768, 64):
            # Add a crate on the ground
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
        if symbol in (arcade.key.UP, arcade.key.W) and self.player_velocity_y == 0:
            self.player_velocity_y = self.jump_speed
        if symbol in (arcade.key.LEFT, arcade.key.A):
            self.player_sprite.change_x = -PLAYER_MOVEMENT_SPEED
        elif symbol in (arcade.key.RIGHT, arcade.key.D):
            self.player_sprite.change_x = PLAYER_MOVEMENT_SPEED

    def on_key_release(self, symbol: int, modifiers: int) -> None:
        """Call whenever a key is released."""
        if symbol in (arcade.key.LEFT, arcade.key.A, arcade.key.RIGHT, arcade.key.D):
            self.player_sprite.change_x = 0

    def on_update(self, delta_time: float) -> None:
        player = self.player_sprite

        # Horizontal movement
        player.center_x += player.change_x

        # Vertical movement
        previous_bottom = player.bottom
        self.player_velocity_y -= self.gravity
        player.center_y += self.player_velocity_y

        # Check for landing
        if self.player_velocity_y <= 0:
            for platform in self.platform_list:
                if (
                    previous_bottom >= platform.top
                    and player.bottom <= platform.top
                    and arcade.check_for_collision(player, platform)
                ):
                    player.bottom = platform.top
                    self.player_velocity_y = 0
                    break

            for trampoline in self.trampoline_list:
                if (
                    previous_bottom >= trampoline.top
                    and player.bottom <= trampoline.top
                    and arcade.check_for_collision(player, trampoline)
                ):
                    player.bottom = trampoline.top
                    self.player_velocity_y = self.bounce_speed
                    break


def main() -> None:
    window = GameView()
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
