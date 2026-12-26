% Practical 5: Student performance classification
marks(amit, 92).
marks(neha, 68).
marks(rahul, 32).
topper(S) :- marks(S,M), M >= 85.
average(S) :- marks(S,M), M >= 40, M < 85.
fail(S) :- marks(S,M), M < 40.

% Example goals: ?- topper(X). ?- average(X). ?- fail(X).
