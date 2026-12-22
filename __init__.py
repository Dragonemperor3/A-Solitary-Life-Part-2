from modloader import modast, modinfo
from modloader.modclass import Mod, loadable_mod
import jz_magmalink as ml

@loadable_mod
class AWSWMod(Mod):
    name = "A Solitary Life Part II"
    version = "0.0.0"
    author = "DragonEmperor"
    dependencies = ["MagmaLink", "A Solitary Mind", "A Solitary Life Part I"]

    def mod_load(self):
        ml.find_label("choice2") \
            .search_say("Good night, [player_name].").hook_to("start_of_part_2") 

    def mod_complete(self):
        pass