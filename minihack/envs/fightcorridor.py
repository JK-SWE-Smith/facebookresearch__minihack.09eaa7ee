# Copyright (c) Facebook, Inc. and its affiliates.
from minihack import MiniHackNavigation, LevelGenerator
from minihack.envs import register


class MiniHackFightCorridor(MiniHackNavigation):

    def __init__(self, *args, lit=True, **kwargs):
        """TODO: Implement this function"""
        # Set default parameters
        kwargs.setdefault('max_episode_steps', 500)
        
        # Call parent constructor, passing the lit parameter
        super().__init__(*args, lit=lit, **kwargs)


class MiniHackFightCorridorDark(MiniHackFightCorridor):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, lit=False, **kwargs)


register(
    id="MiniHack-CorridorBattle-v0",
    entry_point="minihack.envs.fightcorridor:MiniHackFightCorridor",
)

register(
    id="MiniHack-CorridorBattle-Dark-v0",
    entry_point="minihack.envs.fightcorridor:MiniHackFightCorridorDark",
)
