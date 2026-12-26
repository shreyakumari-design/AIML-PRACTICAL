% Practical 6: BFS shortest path in an unweighted graph
edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,f). edge(e,f).

bfs(Start,Goal,Path) :- bfs_queue([[Start]],Goal,Rev), reverse(Rev,Path).
bfs_queue([[Goal|Rest]|_],Goal,[Goal|Rest]).
bfs_queue([[Node|Rest]|Queue],Goal,Path) :-
    findall([Next,Node|Rest],
      (edge(Node,Next), \+ member(Next,[Node|Rest])),
      NewPaths),
    append(Queue,NewPaths,Updated),
    bfs_queue(Updated,Goal,Path).

% Example: ?- bfs(a,f,Path).
