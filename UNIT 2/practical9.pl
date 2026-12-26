% Practical 9: Hill climbing on f(x)=-(x-3)^2+9
value(X,Y) :- Y is -((X-3)*(X-3))+9.
hill_climb(X,BestX,BestY) :-
    value(X,Y), X1 is X-1, X2 is X+1,
    value(X1,Y1), value(X2,Y2),
    (Y1 > Y -> hill_climb(X1,BestX,BestY)
    ; Y2 > Y -> hill_climb(X2,BestX,BestY)
    ; BestX=X, BestY=Y).
% Example: ?- hill_climb(0,X,Y).
