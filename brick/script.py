"""The bank that came by mail, Vernal, Utah, 1916. n narrator, p the Vernal postmaster, w William Coltharp, f a freight man, d truck driver, b Washington boss, a his aide, c mail carrier today.
Facts: USPS Historian "Bank of Vernal" (15,000 bricks, 10 to a crate, 1,500 crates, pressed brick for the FRONT only, 125 miles direct and nearly 400 by land, truck accident with an uninjured driver, Nov 1916 notice: more than 200 pounds a day = ask first, brickwork done by Nov 1916); KSL 2014 (four times the price, the telegram about "a whole building"); Deseret News 1989 (pickup only, then the postmaster begs to unload at the bank); Old Farmer's Almanac 2026 (still standing, still a bank).
Spoken lines are ours. The telegram is reported, wording shortened."""
L=[
('a1','n',"This man is mailing a bank.",.05),
('a2','p',"Package for the bank?",.06),
('a3','w',"No. This is the bank.",.14),
('a4','p',"How many boxes?",.06),
('a5','w',"Fifteen hundred.",.14),
('b1','n',"Vernal, Utah, nineteen sixteen. William wants a bank with a fancy brick front.",.05),
('b2','n',"But the fancy bricks are in Salt Lake City. Behind the mountains.",.06),
('b3','f',"I can haul those. For four times the price.",.06),
('b4','w',"For bricks?",.05),
('b5','f',"For mountains.",.14),
('c1','n',"So William checks the mail. Fifty pounds a box.",.05),
('c2','w',"How many boxes?",.05),
('c3','n',"Nobody ever wrote that down.",.10),
('d1','n',"Ten bricks a box. Every brick wrapped in paper.",.04),
('d2','n',"Two trains. Then trucks. Almost four hundred miles.",.04),
('d3','n',"One truck loses its brakes, rolls backward, flips over, and catches fire.",.17),
('d4','d',"Sign here.",.20),
('e1','n',"But the postmaster in Vernal has a rule.",.03),
('e2','p',"Pick up your mail here. No exceptions!",.08),
('e3','w',"Okay.",.10),
('e4','n',"Then the mail comes.",.42),
('e5','p',"Is that all of it?",.08),
('e6','w',"That's Monday.",.36),
('f1','p',"Please! I'll bring it to the bank!",.10),
('f2','w',"No exceptions.",.16),
('g1','n',"So a telegram goes to Washington.",.04),
('g2','p',"Somebody is mailing a whole building!",1.0),
('g3','b',"Can he do that?",.10),
('g4','a',"It's under fifty pounds.",.16),
('h1','n',"So they make a new rule. Over two hundred pounds a day, ask first.",.12),
('h3','n',"Too late. The bricks are already up.",.20),
('i1','n',"It's still a bank today. And it still gets mail.",.08),
('i2','c',"Package for the bank!",.08),
('i3','p',"How many?",.30),
('i4','c',"Just one.",1.0),
]
SAY=[]
VO=dict(n='narrator_brisk',p='mayor',w='usa_young',f='trapper',d='farmer',b='usa_boss',a='reg',c='usa_nellie')
TEMPO=dict(n=1.25,p=1.14,w=1.12,f=1.14,d=1.05,b=1.12,a=1.12,c=1.14); PITCH=dict(w=.95,a=1.05)
