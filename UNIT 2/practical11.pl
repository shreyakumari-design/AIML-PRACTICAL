% Practical 11: Map coloring CSP
color(red). color(green). color(blue).
different(A,B) :- A \= B.
map_color(A,B,C,D) :-
    color(A), color(B), color(C), color(D),
    different(A,B), different(A,C),
    different(B,C), different(B,D),
    different(C,D).
% Example: ?- map_color(A,B,C,D).