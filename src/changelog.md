### 30-12-2026 - 1.1.02
#### added
- added send out, win, and lose animations to give npcs more personality and make them feel livelier
- kurt now crafts poke balls if you give him apricorns
- kurt now has special dialogue if you craft all 7 apricorn balls
- add advancements for defeating npc trainers

#### changed
- poke rods given by npcs now use different bobbers
- added billboard and bus stop street decorations to big cities
- updated the design of the bench street decoration
- oak's pokedex rating now uses percentages, tracks only the kanto pokedex, and includes more milestone rewards
- elm now rates your johto pokedex and gives johto-related rewards at milestones
- switched npc scaling from render scale to hitbox scale, as render scaling caused the poke ball to disappear during the send out animation
- set the minimum number of pokemon for trainers to 2 so players can switch all battles to double battles if prefer
- reworked advancements to be more general instead of having one per gym/ trainer
- reworked getting and setting npc variables to save them in an object instead of using long variable names
- trainer with no fixed moves now use moveset builders to build their moves, they will use matching (atk or sp.atk) offensive moves, tm, and status

#### fixed
- fixed johto exploration maps not working

### 26-12-2026 - 1.1.01
#### added
- add skin variations for youngsters and lass
- add timburr and machop spawns in vermilion city, as they match the industrial theme
- small house foundation now can have different color
- add more street decorations to fit each town's look, eg:
	- vermilion: block piles
	- viridian: hay bales and pumpkin piles
	- cianwood: fishing nets and barrels
- add johto towns
	- ecruteak
	- olivine
	- cianwood

#### fix
- fix street decorations spawning in front of doors
- fix some gyms has random stray blocks

#### changed
- moved ss anne to its own structure set with wider spacing so it spawns less often
- shifted the apartment left so its door sits closer to the middle
- viridian now has its own street lamp design
- changed asphalt roads from gray wool to cyan terracotta
- temporarily removed the celadon flower shop (will return with goldenrod)

### 17-12-2026 - 1.1.00
#### add
add johto towns
	- new bark town
	- violet town
	- azalea town
- add city sign to all city
- add more variation for street lights
- add pokemon display in fuchsia
- add recycle bins deco

#### change
- change fuchsia houses to more traditional japanese look and interior
- saffron and celadon
	- made house taller, and redesign the interior
	- updated ground and house colors to better match the game
- change pallet player and gary house to 2 storey house
- change prof oak texture to match other npcs

#### fix
- fixed city roads ending too early and making cities too small
- fixed road entrances not lining up right on some buildings


### 05-12-2026 - 1.0.24
#### add
- add more dialogue lines for random trainers
- welcome dialogue: if player choose not to teleport, now will ask if they wants a starter kit
- in welcome, add starter kit prompt if user choose to not teleport
- add a `welcome__end` hook at the end of the welcome dialogue for the rctmod compatibility datapack

#### change
- move the starter kit and Daisy starter kit to function tags so the rctmod compatibility datapack can add to them
- speed up city teleporting so repeat teleports skip searching for the structure again

### 04-12-2026 - 1.0.23
#### add
- add #cities_with_water tag so water trainers can spawn there

#### fix
- add back the missing scientist in pewter museum
- fix random trainers not spawning by default

#### change
- random trainers now use cobblemon:spawns/is_civilization for better mod support and to let city pokemon spawn
- add cities to cobblemon's is_civilization tag
- add #bca:villages to cobblemon's is_civilization tag so random trainers can spawn there too
- add battle flow hooks so the rctmod datapack can change things

### 02-12-2026 - 1.0.22
#### add
- new server config for leaders team: 
	- classic: teams from main game
	- custom: teams from modded roms
- new classic teams for leaders, elites, rivals and rockets.

#### change
- aggresive pokemon wont attack players anymore after being caught
- remove mega aspect from koga's toxtricity 
- remove surge's pawmot
- trainer below level 50 now get random ivs and evs. higher level trainers get minimum ivs and evs.
- add has usable pokemon check before starting trainer chat
- change server config menu so current value shows directly

#### fix
- trainer level cap now is 100
- limited each battle to 1 mega pokemon
- fixed wrong pokemon counts on some unique trainers

### 30-11-2026 - 1.0.21
#### fix
- fix defeating brock not granting advancement and badge

### 29-11-2026 - 1.0.20
#### change
- move misty's archaludon to her final team

#### fix
- fix leaders having wrong pokemon count at higher level
- stop skitty from despawning in the ss anne

### 24-11-2026 - 1.0.19
#### add
- random trainers can now be defeated physically, and they will fight back
- pokemon tower coffin pokemon will now physically attack player
- cerulean cave pokemon will now attack player
- added many more sellable items in the pokemart
- added support for cobblemon badgebox and cobblemon pokemon badges
- added ss anne
- added sailor to random trainers

#### change
- npcs now have different sizes: kids are smaller
- pokemart sales now use item format instead of tags because tags sometimes fail
- all prices are lowered by one zero to match the original game and cobbledollars economy
- lowered the drop chance for higher-tier candies

#### fix
- escaping a win dialogue no longer carries the win status to another trainer
- random trainers now stop spawning when npc spawning is set to disable all or essential only
- fixed the give badge function showing an error in the console

### 20-11-2026 - 1.0.18
- save npc data on the npc instead of player so player data does not get bloated
- oak will now rate your pokedex and gives rewards
- mom will now heal you and your pokemon, and give foods if you are hungry
- add random trainers that spawn in cities
	- defeated trainers can drop items
	- trainers have different lines and pokemon based on their class
	- some cities have higher chance for certain trainers
	- some cities have trainers only found there
- add cooldown remaining time
- add function to spawn wild pokemon
- opening the coffin in lavender pokemon tower will now spawns marowak
- player now need to defeat the current room boss before the door can teleport you in indigo plateau
- cerulean city now spawn in coast and river, instead of sea
- renamed terry into gary
- fix saffron sabrina battle didn't teleport before battle

### 15-11-2026 - 1.0.17
- add indigo plateau
- add cinnabar lab
- add random chest with rare items
- updated loot tables to use item groups for easier management
- changed trees to fixed structures to stop empty plots
- add lake to pallet and viridian
- add lavender pokemon volunteer house
- add cerulean day care
- add different pokeball for trainers

### 06-11-2026 - 1.0.16
- add lavender town
	- add pokemon tower
	- add graveyard
- add pallet town
	- add oak lab
	- add daisy house
	- add mom house
- add vermilion pokemon fanclub
- add celadon flower shop
- add saffron fighting dojo
- add remote pokecenter
- changed town center to 1x1 to reduce the awkward roads spawn chance
- add min depth to some buildings so they don't spawn too close to the center
- add fallback to cobblemon trees to reduce the empty plot chance

#### oak welcome
- add option to teleport to pallet town
- move starter kit to after player teleported to pewter city

#### server config
- add option to disable oak welcome player

### 30-10-2026 - 1.0.15
- fix scientist dont have pokemon
- fix teams only have 1 and level 1 pokemon

### 29-10-2026 - 1.0.14
#### structures
- added celadon department store
- added farmers market in viridian

#### config
- added option to disable npcs in server config

#### mechanics
- removed rctmod dependency. battles now use native cobblemon system
	- trainers use random pokemon from preset teams without repeats
	- trainers have multiple teams that scale with player level
	- trainer pokemon level scales with the player's highest-level pokemon (with slight variation)
	- trainer party size varies based on trainer type and player level
	- set minimum levels for key trainers to prevent early end-game boss fights
- added advancements
- added optional cobbleverse badge mod support:
	- starter kit includes a kanto badge box (if installed)
	- defeating gym leaders awards their respective badge (if installed)

#### bug fixes
- fixed misty's winning dialogue not triggering

### 24-10-2026 - 1.0.13
#### structures:
- changed grid from 9x9 to 11x11 to make cities more compact
- rebuilt saffron houses, celadon houses, and silph co to match the game design
	- silph co now uses teleporter tiles instead of abra
- updated rocket game center hidden stairs
- added cerulean cave
- added road entrances so roads connect directly to buildings
- added street decorations as streets are wider now
- changed biome tags to cobblemon tags to support modded biomes

#### config:
- changed the silph reward command to: /opendialogue ccs:server_config @s

#### npc:
- npcs can now start dialogue when they see you
- added minimap icons
- moved npc text to dialogue files for easier updates
- moved npc functions like rewards and trades into molang for easier maintenance

### 14-10-2026 - 1.0.12
- add optional starter kit and start radical red series in the welcome dialogue
- change pewter search radius to 100
- add names for npc
- add new items that can be sold to pokemart
- make all exploration map skip_existing_chunks to false
- disable vanilla mobs spawn in the cities 
- change cities biome to cobblemon tags
- fix celadon not showing 3x2 buildings

### 13-10-2026 - 1.0.11
battle:
- add pre-battle dialogue and win dialogue
- add give item, tm, pokemon on win

saffron:
- add silph co building
- add option to toggle the silph co reward:
	- /function ccs:silph/set_fixed_reward
	- /function ccs:silph/set_random_reward

textures:
- change textures to 2 pixel height eye
- add new textures for npc, rockets, rivals and leaders

gameplay:
- add welcome diagloue and teleport to pewter option after choosen the starter
- add key trainers to the cities. radical red can now progress up to cinnabar gym

### 09-10-2026 - 1.0.10
- fix waystone processor list error

### 08-10-2026 - 1.0.09
- packaged into a single mod

#### assets
add
- placeholder
- fisher
- psychic
- camper
- richboy
- bugcatcher
- youngster
- pokeball

change texture
- gentleman
- hiker
- shopkeeper
- rocket grunt

### 08-10-2026 - 1.0.08
- added city npcs
- added npc trading, tms, and item rewards
- added slot machines function and game corner prize exchange
- added skyscraper buildings
- added pokemart clerk selling special poke balls in each cities
- fixed the viridian gym leader spawning the wrong trainer
- moved the town guide to the pokemon center
- added town guide map giveaways

### 30-09-2026 - 1.0.07
- Add foundation for more modern looks
- Add town center and guide
- Add cobblemon berries
- Add decos to make cities unique
- Add animation to npc
- new houses design

### 23-09-2026 - 1.0.06
- Add town center and town guide for pewter and cerulean
- Move all dialogues and npcs into custom namespace

### 22-09-2026 - 1.0.05
- Add loot_table
- Change pokemart npc to cobbledollar's
- Add rocket grunt trainer to game center
- Rearrange houses interior

### 21-09-2026 - 1.0.04
- Fix museum lamp position
- Fix pokemart floor light blue get replaced
- Fix vermilion gym chisel copper oxidized
- Fix cerulean fence not connecting properly
- New pack icon

### 21-09-2026 - 1.0.03
- Hide rocket hideout entrance

### 21-09-2026 - 1.0.02
- Adjust houses spawning rate
- Add limit to berry, flower garden and patches spawn

### 21-09-2026 - 1.0.01
- Overhaul all houses
- Add gradient to the roofs
- Add celadon game center
- Add team rocket grunt and nerd npcs

### 18-09-2026 - 1.0.0
- Add all 8 Kanto gyms with towns, houses, decorations, pokmarts, and pokecenters
- Add pewter museum
- Add pokemon fan club
- Add nurse, shopkeeper, gentleman, scientist, and lass npcs