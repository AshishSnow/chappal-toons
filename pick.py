# pick.py : python3 pick.py <story> h|v out.jpg shotname shotname ... = a sheet of only the shots you just fixed
import sys,importlib; sys.path[:0]=['/home/claude/ink',f'/home/claude/ink/{sys.argv[1]}']; sys.argv.pop(1)
import film; from show import sheet
md=sys.argv[1]; Q=[]
S=film.S
for n in sys.argv[3:]:
    i=[j for j,q in enumerate(S.S) if q[1].__name__==n][0]; a=S.S[i][0]; b=S.S[i+1][0] if i+1<len(S.S) else S.T[-1][2]; Q+=[a+(b-a)*.35,a+(b-a)*.88]
sheet(S,md,sys.argv[2],Q,4 if md=='h' else 8,460 if md=='h' else 236)
