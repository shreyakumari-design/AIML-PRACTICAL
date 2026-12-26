% Practical 8: A* search
edge(a,b,1). edge(a,c,4). edge(b,d,2). edge(c,d,1). edge(d,g,3).
h(a,5). h(b,4). h(c,3). h(d,2). h(g,0).

astar(Start,Goal,Path,Cost) :-
    astar_open([0-[0,Start,[Start]]],Goal,Path,Cost).
astar_open([_- [G,Goal,RevPath] | _],Goal,Path,G) :- reverse(RevPath,Path).
astar_open([_- [G,N,RevPath] | Open],Goal,Path,Cost) :-
    findall(F-[G2,X,[X|RevPath]],
      (edge(N,X,C),\+member(X,RevPath),G2 is G+C,h(X,H),F is G2+H),
      Children),
    append(Open,Children,All), keysort(All,Sorted),
    astar_open(Sorted,Goal,Path,Cost).
% Example: ?- astar(a,g,P,C).
