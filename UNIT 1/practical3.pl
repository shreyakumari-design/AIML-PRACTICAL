% Practical 3: List operations
append_lists(A,B,R) :- append(A,B,R).
reverse_list(L,R) :- reverse(L,R).
member_search(X,L) :- member(X,L).
list_length(L,N) :- length(L,N).

% Example goals:
% ?- append_lists([1,2],[3,4],R).
% ?- reverse_list([a,b,c],R).
% ?- member_search(b,[a,b,c]).
% ?- list_length([a,b,c],N).
