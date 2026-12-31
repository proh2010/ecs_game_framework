import pygame as pg
import importlib
import py_ECS_framework
import sys

class gameManager:
    def __init__(self, manager, settings, mode = "FULLSCREEN"):
        pg.init()
        self.mode = mode
        manager_spec = importlib.util.spec_from_file_location("manager.py", manager)
        settings_spec = importlib.util.spec_from_file_location("settings.py", settings)

        self.manager = importlib.util.module_from_spec(manager_spec)
        self.settings = importlib.util.module_from_spec(settings_spec)

        sys.modules["manager"] = self.manager
        sys.modules["settings"] = self.settings

        manager_spec.loader.exec_module(manager)
        settings_spec.loader.exec_module(settings)

        if(self.mode == "FULLSCREEN"):
            self.w = pg.display.set_mode((0, 0), pg.FULLSCREEN)

    def show_scene(scene):
        pass