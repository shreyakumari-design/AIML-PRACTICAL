% Practical 10: Simulated annealing demonstration
:- use_module(library(random)).
value(X,Y) :- Y is -((X-3)*(X-3))+9.
anneal(X,0,X,Y) :- value(X,Y), !.
anneal(X,T,BestX,BestY) :-
    value(X,Y), Step is random(3)-1, Candidate is X+Step,
    value(Candidate,CY),
    (CY >= Y -> Next=Candidate
    ; random(R), P is exp((CY-Y)/T),
      (R < P -> Next=Candidate ; Next=X)),
    T1 is T*0.9, anneal(Next,T1,BestX,BestY).
% Example: ?- anneal(0,10,X,Y).