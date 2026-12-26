% Practical 7: Greedy Best-First Search
edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,g). edge(e,g).
h(a,6). h(b,4). h(c,2). h(d,3). h(e,1). h(g,0).

greedy(Start,Goal,Path) :- greedy_loop([[Start]],Goal,Rev), reverse(Rev,Path).
greedy_loop([[Goal|R]|_],Goal,[Goal|R]).
greedy_loop([ [N|R] | Q],Goal,Path) :-
    findall(H-[X,N|R],(edge(N,X),\+member(X,[N|R]),h(X,H)),Pairs),
    keysort(Pairs,Sorted), pairs_values(Sorted,New),
    append(Q,New,Q1), greedy_loop(Q1,Goal,Path).