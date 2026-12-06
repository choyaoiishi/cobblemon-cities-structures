# run tp if saved data already exists
$execute if data storage ccs:data $(target) run return run function ccs:tp_exec with storage ccs:data $(target)

# summon display entity
summon minecraft:item_display ~ ~ ~ { Tags: [ "structure_stand" ], Invulnerable : 1b, Marker : 1b }

# put map using target name
$loot replace entity @e[ type = minecraft:item_display, tag = structure_stand ] contents loot ccs:maps/$(target)

# save coord and show actionbar
$data modify storage ccs:data $(target) set from entity @e[type=minecraft:item_display,tag=structure_stand,limit=1] item.components."minecraft:map_decorations".+
$title @s actionbar {"translate":"$(target): x=%s z=%s","with":[{"storage":"ccs:data","nbt":"$(target).x"},{"storage":"ccs:data","nbt":"$(target).z"}]}

# remove display entity
kill @e[ type = minecraft:item_display, tag = structure_stand ]

# run tp with saved coord
$function ccs:tp_exec with storage ccs:data $(target)