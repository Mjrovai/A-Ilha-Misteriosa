"""Notas da edição em inglês: onde a versão de Kingston (Projeto Gutenberg, nº 1268) se afasta do francês de Verne.
Cada nota: capítulo, trecho exato do texto inglês, tipo, explicação. montar.py para se o trecho não existir uma única vez no capítulo."""
TIPOS = {'n': 'Wrong number or date', 'c': 'Something left out', 's': 'Changed meaning'}
NOTAS = [
('1-01', 'in the middle of the equinox of that year', 'c', 'Verne adds that the barometer fell to 710 millimeters, a sign of how violent the storm was.'),
('1-02', 'Five days afterwards', 'n', 'Verne gives the date: March 24, four days after March 20. Earlier in this chapter, he also counts the flight as five days.'),
('1-05', 'with which a donkey would scarcely have been contented', 's', 'In Verne, it is a wild beast (“un fauve”) that would hardly have been content with these dens, not a donkey.'),
('1-05', 'fifty ways', 'n', 'Verne says fifty-two ways.'),
('1-07', 'They once more set out.', 'c', 'Verne gives the time here: about half past two in the morning.'),
('1-08', 'Not a shell was broken.', 'c', 'Verne adds that over two or three hundred yards there was no trace of a landing, old or recent.'),
('1-10', 'Here and there were traces of lava.', 'c', 'The geology of the climb is cut short here. Verne also describes the streaked lava, the solfataras, and the pozzolana.'),
('1-12', 'he put his watch at that hour', 'c', 'In Verne, this is where Spilett is about to set his own watch too, and the engineer stops him with a gesture.'),
('1-13', 'the heights of the left bank', 's', 'Verne says the right bank, about fifty feet lower. That fits the map: the settlers are on the left bank, looking across the river toward Claw Cape.'),
('1-14', 'nearly five miles from the Chimneys', 'n', 'Verne says about four miles.'),
('1-14', 'two or three thousand miles from New Zealand or Chile', 'n', 'Verne says two or three hundred miles. The question only makes sense that way: if land were that close, they could try to reach it by boat.'),
('1-17', 'seven quarts of nitro-glycerine', 'n', 'Verne says ten liters, which is about ten and a half quarts.'),
('1-17', 'he knew it must exist somewhere', 'c', 'Verne gives the reasoning: the lake never shows signs of overflowing, so there has to be an outlet.'),
('1-18', 'sixteen feet lower', 'n', 'Verne says sixty feet. This looks like a simple slip between “sixty” and “sixteen.”'),
('2-03', 'half a dozen lories', 'n', 'Verne says a dozen.'),
('2-04', 'their number prevented their growth', 'c', 'Verne adds that the settlers advanced slowly, opening a path that the engineer meant to connect later to the Red Creek road.'),
('2-06', 'he was provoked at himself for allowing a feeling to which he could not give a name, to gain an influence over him', 's', 'The meaning is reversed. In Verne, the engineer is indignant because an influence he cannot name is at work around him, perhaps above him. It is a hint about the secret of the island.'),
('2-06', 'which baffled even their intelligence and experience', 'c', 'A passage is missing here. Verne states plainly that there is a mystery on the island, and he tells how Herbert, Neb, and Pencroft each react to it.'),
('2-06', 'is there no way of getting at them', 'c', 'In Verne, the engineer answers that there is one way, and Pencroft replies that it must be the right one, since there are no others.'),
('2-06', 'they heard the dog barking furiously', 'c', 'Verne adds: “It was like a desperate call.” They stop, and Pencroft shouts, “Let’s run!”'),
('2-06', 'not a living quadrumana in Granite House', 'c', 'A short dialogue is missing. Pencroft cheers, and Spilett points out that killing the apes does not give them a way back into the house.'),
('2-07', 'guarded from any surprise', 'c', 'In Verne, the engineer draws a map of the plan, everyone approves it, and Pencroft waves his axe and cries, “The bridge first!”'),
('2-07', 'extracted from the bed of Creek Glycerine', 'c', 'A joke is missing. French masons call their apprentices “monkeys,” so Herbert says that Jup is not yet a mason but is already a monkey.'),
('2-07', 'One day, the 23rd of December', 'c', 'Verne first smiles at Pencroft’s dreams, and says that Providence, which had a weakness for the sailor, did not keep him waiting.'),
('2-09', 'profited by the bad weather', 'c', 'Part of the storm is missing. Verne tells how lightning struck the beach and turned the sand into glass. That gave the engineer the idea of making window panes.'),
('2-09', 'except for three or four fine days', 'c', 'Just before this, Verne describes how the engineer teaches Herbert everything he knows, and thinks, “If I die, he is the one who will replace me!”'),
('2-09', 'not quite real wheaten bread', 'c', 'A dialogue is missing. Pencroft says there must be islands made specially for shipwrecks, and that Lincoln Island is certainly one of them.'),
('2-09', 'an island exists in this part of the Pacific already', 'c', 'The key lines are missing. The engineer explains that this island is not theirs: it lies at 153° west and 37° 11′ south, two and a half degrees farther west and two degrees farther south.'),
('2-10', 'These details settled', 'c', 'The details themselves are missing. Verne describes the boat: a keel of thirty-five feet, a beam of nine, a draft of no more than six, a sloop rig, and a hull of fir.'),
('2-10', 'observed Harding', 's', 'In Verne, it is Spilett who says this, and the engineer answers that harpooning is curious but not without danger.'),
('2-10', 'it would be nothing astonishing', 'c', 'Verne goes on: the engineer agrees, and suggests looking for the name of a ship engraved on the harpoon. That explains what comes next.'),
('2-10', 'This machine is not my own invention', 'c', 'Before this, Herbert asks what the device is for, and the engineer answers that it will kill wolves, foxes, and even jaguars, but only in winter.'),
('2-13', 'the 10th of October', 'n', 'Verne says October 11.'),
('2-17', 'after two or three years of solitude', 'n', 'Verne says two or four years.'),
('2-18', 'twenty thousand miles a second', 'n', 'Verne says one hundred thousand kilometers per second, which is about sixty-two thousand miles.'),
('3-01', 'and seventy in latitude', 'n', 'Verne says seventy-five miles.'),
('3-01', 'she was a brig, and not one of those Malay proas', 's', 'Verne says only that she is an oceangoing ship. That she is a brig comes in the next lines, when Pencroft studies her rigging. Verne also says that Ayrton confirms it, which is left out.'),
('3-01', 'only five miles', 'n', 'Verne says ten miles.'),
('3-02', 'six miles in circumference', 'n', 'Verne says six leagues, which is several times more.'),
('3-07', 'as if it was on the point of stopping', 'c', 'Verne adds that the boy had almost completely lost sensation and consciousness.'),
('3-15', 'At ten o’clock a vivid flash', 'n', 'Verne says a quarter past nine.'),
('3-15', 'At a few minutes to eleven', 'n', 'Verne says a few minutes to ten.'),
('3-15', 'There was now eight feet of the opening above the water', 'c', 'Verne adds the measurement behind this: in three hours, the tide had gone down fifteen feet.'),
('3-15', 'flooded the walls with light', 'c', 'Verne’s description is longer. The light seems to pass through the walls and turns every projection of the rock into a sparkling gem.'),
('3-17', 'He has lived for a dozen years on board', 'n', 'Verne says thirty years. The previous chapter of this 1875 version says three.'),
('3-17', 'I have esteemed you—I esteem you still', 's', 'Verne’s Nemo is warmer: “I have loved you, I love you!”'),
('3-17', 'It is here only that we can make our home', 's', 'In Verne, Herbert is speaking of Nemo: only on the island will they find his memory whole.'),
('3-17', 'he was no longer sustained by his moral energy', 's', 'The meaning is reversed. In Verne, moral energy is the only thing that still sustains him.'),
('3-17', 'it seems to you a paradise', 's', 'In Verne, the captain says that their care has changed the island, and that “it is truly yours!”'),
('3-20', 'twenty in breadth', 'n', 'Verne says fifteen feet.'),
]
NOMES = [('Cyrus Smith', 'Cyrus Harding'), ('Pencroff', 'Pencroft'), ('Harbert', 'Herbert'), ('Nab (short for Nabuchodonosor)', 'Neb'), ('Gédéon Spilett', 'Gideon Spilett'), ('plateau de Grande-Vue (Grand View Plateau)', 'Prospect Heights'), ('crypte Dakkar (Dakkar Crypt)', 'Dakkar Grotto')]
# Verne, em tradução nova × versão de 1875, no capítulo de Nemo
NEMO = [
('“…thirty years that I have lived in the depths of the sea…”', '“…three long years have I passed in the depth of the sea…”', 'Thirty years became three.'),
('“…with the secret intention that he might one day fight, on equal terms, those whom he regarded as the oppressors of his country.”', '“…he might one day take a leading part in raising his long degraded and heathen country to a level with the nations of Europe.”', 'The reason for his education was replaced, and an insult to India was added.'),
('“Prince Dakkar hated. … he hated England, and all the more because on more than one point he admired her.”', '“…cherishing in the recesses of his heart the hope that he might become a great and powerful ruler of a free and enlightened people.”', 'The hatred of England was removed. Personal ambition took its place.'),
('“The English yoke had perhaps weighed too heavily on the Hindu populations.”', '“…their English rulers, who had brought them out of a state of anarchy and constant warfare and misery, and had established peace and prosperity in their country.”', 'Verne’s criticism of colonial rule was turned into praise for it.'),
('“He risked his life like the humblest of those heroes who had risen to free their country.”', '“…he risked his life equally with the humblest of the wretched and misguided fanatics…”', 'Verne’s heroes became fanatics.'),
('“…his father, his mother, his wife, and his children paid for him…”', '“…but he managed to escape from his pursuers.”', 'The death of his family, the source of his grief, disappeared.'),
('“It was an English frigate, sir!”', '“It was an enemy’s frigate…”', 'The nationality of the ship was hidden.'),
('“Everywhere I have done the good I could, and also the evil I had to. Not all justice lies in forgiveness!”', '(nothing)', 'His defense was cut.'),
]
CAPS = '''1-01|A balloon falls out of the hurricane of 1865.
1-02|Five prisoners plan an escape from besieged Richmond.
1-03|One of them is missing.
1-04|The Chimneys, a river, and a raft of firewood.
1-05|One match.
1-06|An inventory of nothing, and a first hunt.
1-07|Into the storm at night.
1-08|Alive, but how?
1-09|Fire without matches. Island or continent?
1-10|The engineer makes fire, and the climb begins.
1-11|The view from the summit. The island gets its names.
1-12|Setting the watches. Red Creek and Lake Grant.
1-13|Bows, bricks, and pottery.
1-14|Measuring a wall with a pole, and a longitude with a watch.
1-15|Seals, iron, and steel.
1-16|Looking for a home. A fight under the lake.
1-17|How to make nitroglycerine.
1-18|Down through the granite.
1-19|A house with windows on the sea.
1-20|Winter, candles, and one grain of wheat.
1-21|Frost, marshland, and the future of the Pacific.
1-22|Snow, maple sugar, and a small lead shot.
2-01|A canoe, and a turtle that vanishes.
2-02|A chest on the beach.
2-03|Up the Mercy.
2-04|Through the forest to the west coast.
2-05|The southern shore, and something in a tree.
2-06|Someone is in the house.
2-07|A bridge, a farm, and two onagers.
2-08|Shirts, shoes, and a corral.
2-09|A lift, glass, and an exact position.
2-10|A boat on the stocks, and a whale.
2-11|The fuel of the future.
2-12|A bottle in the sea.
2-13|The voyage to Tabor Island.
2-14|A wild man, and a light in the night.
2-15|The stranger.
2-16|First words.
2-17|The stranger tells his story.
2-18|The telegraph, and a photograph.
2-19|Around the island by sea.
2-20|A dot on the horizon.
3-01|Is the ship a friend?
3-02|A swimmer in the dark.
3-03|Six against fifty.
3-04|What the wreck contains.
3-05|Four cannons.
3-06|The telegraph is silent.
3-07|Between life and death.
3-08|Besieged at the corral.
3-09|A message, and a hurried return.
3-10|The fever.
3-11|Into the forest again.
3-12|A lighted window.
3-13|What happened at the corral.
3-14|A new ship.
3-15|A message in the night.
3-16|A new translation from the French.
3-17|Last wishes.
3-18|The volcano wakes.
3-19|Fire and water.
3-20|A rock in the ocean.'''
LEGENDAS = '''004 The balloon falls for the last time on the sand
005 Gideon Spilett
006 “Would you like to escape?”
007 They meet beside the car
008 And all of them, joining their voices…
009 “And can it be eaten?”
010 The Chimneys, a heap of fallen rocks
011 “What birds are these, then?”
012 The reporter sits on a rock without a word
013 “I was never so nervous before in all my life!”
014 Fresh animal tracks
015 “Hurrah!”
016 Pencroft crawls to the opening
017 At this signal, which he seemed to be expecting…
018 The engineer’s body
020 Asleep on the litter
019 He has to lean on the sailor
021 Pencroft tries to rub two pieces of wood together
022 Top fights in the water
023 “Herbert! Neb! Look!”
024 Helping one another up the slope
025 The crater widens
026 “I see a little river”
027 Spilett writes down the names one by one
028 Pencroft walks ahead, with Top before him
029 From there, they see smoke
030 Neb and Pencroft at the grill
031 Three thousand bricks in rows
032 The settlers make pottery
033 Washing day
034 Lying on the sand
035 The sun moves slowly on
036 The settlers advance with care
037 Struck hard, the seals fall
038 Difficult work
039 Top stops before a snake
040 Top is thrown into the air
041 “Here is nitro-glycerine!”
042 Pencroft, armed with a pickaxe
043 Leaving the place, the engineer…
044 A slow descent
045 A vault like the nave of a cathedral
046 The ladder is in place
047 Hundreds of small animals
048 A small channel for the water
049 How many ears can one grain of wheat bear?
050 The shortest way is across the Mercy
051 “Let me believe it”
052 From the top of Granite House
mapa Map of Lincoln Island, from the original edition
055 “Look well, Neb”
056 “This will please friend Pencroft!”
057 “But what is in this chest?”
058 The settlers are pleased with their find
059 “I am superstitious”
060 “Do you know this plant?”
061 They stop here
062 Monkeys watch the settlers
063 A high bank
064 A bullet strikes between the eyes
065 A piece of strong canvas
066 The work takes almost two hours
067 Top is told to stay under the windows
068 The ape, mortally wounded
069 The ape is thrown down and tied
070 Pencroft has freed his arms
071 A great deal of work
072 Frightful scarecrows
073 White shirts at last
074 Jup spends part of his time in the kitchen
075 Pencroft runs to his wheat field
076 The most amusing shapes
077 Talking about the island and its isolation
078 A keel of thirty-five feet
079 “What a monster!”
080 “Tobacco! Real tobacco!”
081 A small bag is tied to the neck of the albatross
082 Time passes without boredom
083 He sees nothing suspicious
084 Top visits his friend
085 On October 10, the boat is launched
086 “Luff, Pencroft, luff!”
087 The engineer and Neb wave goodbye
088 “Land!”
089 Herbert points to a dwelling among the trees
090 Herbert is thrown down by a savage being
091 “A fire! A fire!”
092 The engineer puts a hand on his shoulder
093 A long sigh
094 “Who are you?”
095 Pencroft is delighted with his work
096 He has seized the jaguar by the throat
097 Ayrton
098 Bareheaded, arms crossed
099 “Here is my hand!”
100 The engineer seals the jars
101 Master Jup posed with great seriousness
102 They have been brought down by the hundreds of thousands
103 Back with strings of ducks
104 The engineer leans over and speaks in his ear
105 The engineer studies the dot
106 “It is a ship”
107 “The black flag!”
108 He pulls himself up by the chains
109 Holding fast, Ayrton listens
110 “What are you doing here?”
111 Over the rail and into the sea
112 A more violent explosion
113 Cannonballs against the rocks
114 The brig, lifted on a kind of waterspout
115 Ayrton and Pencroft at the wreck
116 They find about twenty barrels
117 “That?”
118 How many hours of polishing!
119 The settlers are called to this work
120 “It was not the wind that threw down this post”
121 A shot rings out, and a cry of pain answers
122 Herbert opens his eyes
123 “Neb! Top, Neb!”
124 “I am still very weak”
125 Spilett is ready for anything
126 Pencroft harnesses the onager to the cart
127 The lift is set in motion
128 Pencroft points to an object on the table
129 The young patient begins to get up
130 Pencroft goes down by a rope
131 The night passes without incident
132 “In a few moments”
133 “But they are coming!”
134 Five bodies on the bank
135 The settlers explore even the dark tunnels
136 “Then the volcano is not quite extinct?”
137 They explore the abyss
138 Neb and Spilett talk by the shipyard
139 Watching the summit of Mount Franklin
140 The echoes repeat the crash of the thunder
141 The settlers in the boat
142 A long spindle-shaped object floats on the water
143 “Captain Nemo, you asked for us!”
144 “Was I wrong? Was I right?…”
145 “That coffer yonder contains diamonds”
146 The engineer raises his hand
147 The _Nautilus_ sinks little by little
148 “It seems to me that I hear…”
149 Things have changed greatly
150 There, through scarcely visible clefts
151 The position can no longer be held
152 The struggle between fire and water
153 An explosion shakes the air
154 Ayrton stretches out his arms'''
CAPS = dict(l.split('|') for l in CAPS.split('\n')); LEGENDAS = {('mapa' if k == 'mapa' else 'ferat' + k): v for k, v in (l.split(' ', 1) for l in LEGENDAS.split('\n'))}
