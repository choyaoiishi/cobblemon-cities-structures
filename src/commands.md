### loot table
/data get block <x> <y> <z>
/data merge block <x> <y> <z> {LootTable:"ccs:towns/foods"}

### cobbledollars
/summon cobbledollars:cobble_merchant ~ ~ ~ {attributes:[{id:"minecraft:generic.movement_speed",base:0.0d}]}

### rctmod
/rctmod trainer summon_persistent team_rocket_grunt ~ ~ ~ {attributes:[{id:"minecraft:generic.movement_speed",base:0.0d}]}

/summon minecraft:marker ~ ~ ~ {Tags:["boss_giovanni_1_pos"]}

/kill @e[type=cobblemon:npc, sort=nearest, limit=1]

https://github.com/TempusMMORPG/TempusScripts/blob/main---1.7.x/TempusNpcs/data/cobblemon/molang/kill_pokemon_entity.molang

https://www.psypokes.com/dp/battletower_trainers.php
https://bulbapedia.bulbagarden.net/wiki/User:TehPerson/List_of_Battle_Maison_Trainers%27_quotes

give @p item_frame[entity_data={id:"minecraft:item_frame",Invisible:true}] 1

data modify entity @e[type=cobblemon:pokemon,limit=1,sort=nearest] PersistenceRequired set value 1b