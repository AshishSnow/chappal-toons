"""President Grant and the speeding ticket, 1866 and 1872. n narrator, g Ulysses Grant, w Officer William West, c the 1866 policeman, j the court clerk, f a historian today.
Facts: National Park Service "Was General Grant Arrested for Speeding in Washington, D.C.?" (two 1866 stops were in the newspapers: in April he doubted their authority and drove off, later paid; in the summer he took it with good humor. The 1872 story rests only on West's interview in the Sunday Star, 1908; no 1872 document is known); Ghosts of DC (full text of the 1908 interview); Smithsonian; Wikipedia.
From West's interview: "Did I?", "no holding them", "duty is duty, sir", the warning the day before, a block to stop, West riding along at Grant's invitation, $20, no show in court. The other spoken lines are ours."""
L=[
('a1','n',"This policeman is about to arrest the President.",.03),
('a2','n',"For speeding.",.08),
('a3','w',"Sir. Pull over.",.08),
('a4','g',"Who, me?",.16),
('b1','n',"Ulysses Grant helped win the Civil War. But he has one weakness.",.04),
('b2','g',"Let's go faster!",.10),
('b3','n',"Eighteen sixty-six. A cop stops him in the middle of Washington.",.04),
('b4','c',"General, you broke the law.",.10),
('b5','g',"Did I?",.10),
('b6','n',"And he drives off.",.10),
('b7','n',"That summer, he does it again.",.04),
('b8','c',"General!",.06),
('b9','g',"Did I?",.12),
('c1','n',"Then they make him President.",.05),
('c2','g',"Let's go faster!",.10),
('d1','n',"Eighteen seventy-two. Officer William West gives him a warning.",.04),
('d2','g',"Sorry, officer. Never again.",.10),
('d3','n',"Never again lasts one day.",.05),
('d4','g',"Let's go faster!",.06),
('d5','n',"West puts up his hand. It takes the horses a whole block to stop.",.08),
('d6','w',"You promised to slow down.",.12),
('d7','g',"Did I?",.48),
('d8','g',"These are thoroughbreds. There is no holding them.",.10),
('d9','w',"Duty is duty, sir. You are under arrest.",.16),
('e1','g',"Well. Need a ride?",.10),
('e2','n',"So the President drives himself to the police station.",.05),
('e3','w',"Slower.",.18),
('f1','n',"It costs him twenty dollars. The next day, the court calls his name.",.05),
('f2','j',"Ulysses Grant?",.95),
('f3','j',"Anybody?",.22),
('g1','n',"That's how West told it, thirty-six years later. But there is one problem.",.05),
('g2','n',"Nobody has ever found the arrest report.",.10),
('h1','n',"Today, Grant is on the fifty-dollar bill.",.05),
('h2','f',"Mr. President, did you hide the report?",.22),
('h3','g',"Did I?",1.0),
]
SAY=[]
VO=dict(n='narrator_brisk',g='sailor',w='usa_boss',c='reg',j='mayor',f='usa_liz')
TEMPO=dict(n=1.32,g=1.14,w=1.12,c=1.2,j=1.12,f=1.18); PITCH=dict(w=.95)
