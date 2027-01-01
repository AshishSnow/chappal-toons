"""The chess machine with a man inside (the Turk), 1770-1854. n = narrator, o = the man in the box (his lines are ours), t = the machine's voice box."""
L=[
('k1','n',"This machine beats Napoleon at chess.",.22),
('k2','n',"It's eighteen oh nine. There are no computers. There aren't even telephones. So how does it win?",.30),
('k3','n',"It starts with a promise. An inventor tells the Empress of Austria he can beat any magic trick. And in seventeen seventy, he rolls this in.",.25),
('k4','n',"It's a wooden man, sitting behind a wooden box.",.25),
('k5','n',"He opens the doors. He holds up a candle. You see gears, and nothing else.",.30),
('k6','n',"Then the wooden man picks up a piece. And he wins.",.30),
('k7','n',"So they take him to Paris, and he beats Benjamin Franklin.",.25),
('k8','n',"Then Napoleon sits down. And Napoleon cheats.",.25),
('k9','n',"He makes an illegal move, and the machine puts the piece back. So he cheats again. And again.",.20),
('k10','n',"And the machine wipes the whole board.",.45),
('k11','n',"Now everybody has a theory. It's magnets. It's a child. It's an evil spirit.",.35),
('k12','n',"It's just a guy.",.60),
('k13','n',"There's a chess master in the box. When a door opens, he slides out of sight on a little seat. Then he lights a candle, and watches the magnets move over his head.",.30),
('k14','o',"It is very hot in here.",.45),
('k15','n',"They show that box for more than eighty years. Thousands of people look right at it.",.15),
('k15b','n',"And he's right there.",.40),
('k16','n',"Then in eighteen fifty-four, there's a fire. And a man who was there swears he heard it speak, one last time.",.55),
('k17','t',"Check.",1.6),
]
SAY=[]
VO=dict(n='usa_narr',o='mayor',t='chief')
TEMPO=dict(n=.96,t=.86); PITCH=dict(t=.84)
