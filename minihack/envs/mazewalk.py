# Copyright (c) Facebook, Inc. and its affiliates.
from minihack import MiniHackNavigation
from minihack.level_generator import LevelGenerator
from minihack.envs import register

DUNGEON_SHAPE = (76, 21)


class MiniHackMazeWalk(MiniHackNavigation):
    """Environment for "mazewalk" task."""

    def __init__(self, *args, w, h, premapped, **kwargs):
        """TODO: Implement this function"""
        super().__init__(*args, w=w, h=h, premapped=premapped, **kwargs)


class MiniHackMazeWalk9x9(MiniHackMazeWalk):
    def __init__(self, *args, **kwargs):
        kwargs["max_episode_steps"] = kwargs.pop("max_episode_steps", 200)
        super().__init__(*args, w=9, h=9, premapped=False, **kwargs)


class MiniHackMazeWalk9x9Premapped(MiniHackMazeWalk):
    def __init__(self, *args, **kwargs):
        kwargs["max_episode_steps"] = kwargs.pop("max_episode_steps", 200)
        super().__init__(*args, w=9, h=9, premapped=True, **kwargs)


class MiniHackMazeWalk15x15(MiniHackMazeWalk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, w=15, h=15, premapped=False, **kwargs)


class MiniHackMazeWalk15x15Premapped(MiniHackMazeWalk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, w=15, h=15, premapped=True, **kwargs)


class MiniHackMazeWalk45x19(MiniHackMazeWalk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, w=45, h=19, premapped=False, **kwargs)


class MiniHackMazeWalk45x19Premapped(MiniHackMazeWalk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, w=45, h=19, premapped=True, **kwargs)


register(
    id="MiniHack-MazeWalk-9x9-v0",
    entry_point="minihack.envs.mazewalk:MiniHackMazeWalk9x9",
)
register(
    id="MiniHack-MazeWalk-Mapped-9x9-v0",
    entry_point="minihack.envs.mazewalk:MiniHackMazeWalk9x9Premapped",
)
register(
    id="MiniHack-MazeWalk-15x15-v0",
    entry_point="minihack.envs.mazewalk:MiniHackMazeWalk15x15",
)
register(
    id="MiniHack-MazeWalk-Mapped-15x15-v0",
    entry_point="minihack.envs.mazewalk:MiniHackMazeWalk15x15Premapped",
)
register(
    id="MiniHack-MazeWalk-45x19-v0",
    entry_point="minihack.envs.mazewalk:MiniHackMazeWalk45x19",
)
register(
    id="MiniHack-MazeWalk-Mapped-45x19-v0",
    entry_point="minihack.envs.mazewalk:MiniHackMazeWalk45x19Premapped",
)
