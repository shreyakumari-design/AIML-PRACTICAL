% Practical 12: N-Queens (4 queens)
safe(_, []).
safe(Q, [Q2|Rest]) :-
    Q =\= Q2, abs(Q-Q2) =\= 1,
    safe(Q, Rest).
queens(0, []).
queens(N, [Q|Rest]) :-
    N > 0, N1 is N-1, queens(N1,Rest),
    between(1,4,Q), safe(Q,Rest).
% Example: ?- queens(4, Solution).