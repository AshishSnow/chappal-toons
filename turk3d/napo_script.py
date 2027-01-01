"""Napoleon tries to cheat the chess machine, 1809. Played as a scene. n = narrator, b = Napoleon, a = the machine's owner (all spoken lines are ours; the three cheats, the wiped board, the second game and the nineteen moves are from the sources)."""
L=[
('a1','n',"Eighteen oh nine. Napoleon sits down to play chess, against a machine.",.25),
('a2','b',"I have beaten Austria. I have beaten Prussia. I think I can beat a table.",1.15),
('a3','b',"Why is it looking at me?",.30),
('a4','a',"He does that, sir.",.75),
('b1','b',"There. Your move, table.",.35),
('b2','a',"Sir. A bishop can't go there.",.30),
('b3','b',"I am the Emperor. It can.",2.10),
('b4','b',"Did that table just tell me no?",.35),
('b5','a',"It did, sir.",1.25),
('c1','b',"Oh, look. It moved all by itself.",2.0),
('c2','b',"Hey! That one was mine!",.30),
('c3','a',"It was, sir.",4.6),
('d1','b',"I like him.",.35),
('d2','b',"Again!",.45),
('e1','n',"So they play again. And this time, he doesn't cheat.",.55),
('e2','a',"Nineteen moves, sir.",.95),
('e3','b',"We tell no one.",1.9),
]
SAY=[]
VO=dict(n='usa_narr',b='napoleon',a='post')
TEMPO=dict(n=.97); PITCH=dict(b=1.05)
