import arcade

WINDOW_SIZE = (1280, 720)
WINDOW_TITLE = "Platformer"
TILE_SCALING = 0.5
PLAYER_MOVEMENT_SPEED = 5
GRAVITY = 1
PLAYER_JUMP_SPEED = 20


class GameView(arcade.Window):
    def __init__(self) -> None:
        super().__init__(*WINDOW_SIZE, WINDOW_TITLE)

        self.player_texture = arcade.load_texture(
            ":resources:images/animated_characters/female_adventurer/femaleAdventurer_idle.png",
        )
        self.player_sprite = arcade.Sprite(self.player_texture)
        self.player_sprite.center_x = 64
        self.player_sprite.center_y = 128
        self.player_sprite.change_angle = 1

        self.player_list = arcade.SpriteList()
        self.player_list.append(self.player_sprite)

        self.wall_list = arcade.SpriteList(use_spatial_hash=True)

        for x in range(0, WINDOW_SIZE[0] - 30, 64):
            wall = arcade.Sprite(":resources:images/tiles/grassMid.png", scale=TILE_SCALING)
            wall.center_x = x
            wall.center_y = 32
            self.wall_list.append(wall)

        # Put some crates on the ground
        # This shows using a coordinate list to place sprites
        coordinate_list = [(512, 96), (256, 96), (768, 96)]

        for coordinate in coordinate_list:
            # Add a crate on the ground
            wall = arcade.Sprite(":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING)
            wall.position = coordinate
            self.wall_list.append(wall)
        self.physics_engine = arcade.PhysicsEnginePlatformer(
            self.player_sprite, self.wall_list, gravity_constant=GRAVITY
        )

    def setup(self) -> None:
        pass

    def on_draw(self) -> None:
        self.clear(color=arcade.color.BLUE_BELL)
        # Draw our sprites
        self.player_list.draw()
        self.wall_list.draw()

    def on_key_press(self, symbol: int, modifiers: int) -> None:
        """Call whenever a key is pressed."""
        if symbol in (arcade.key.UP, arcade.key.W) and self.physics_engine.can_jump():
            self.player_sprite.change_y = PLAYER_JUMP_SPEED

        if symbol in (arcade.key.LEFT, arcade.key.A):
            self.player_sprite.change_x = -PLAYER_MOVEMENT_SPEED
        elif symbol in (arcade.key.RIGHT, arcade.key.D):
            self.player_sprite.change_x = PLAYER_MOVEMENT_SPEED

    def on_key_release(self, symbol: int, modifiers: int) -> None:
        """Call whenever a key is released."""
        if symbol in (arcade.key.LEFT, arcade.key.A, arcade.key.RIGHT, arcade.key.D):
            self.player_sprite.change_x = 0

    def on_update(self, delta_time: float) -> None:
        self.physics_engine.update()


def main() -> None:
    window = GameView()
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
