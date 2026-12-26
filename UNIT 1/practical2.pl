% Practical 2: Arithmetic, factorial and Fibonacci
add(A,B,R) :- R is A+B.
subtract(A,B,R) :- R is A-B.
multiply(A,B,R) :- R is A*B.
divide(A,B,R) :- B =\= 0, R is A/B.

factorial(0,1).
factorial(N,F) :- N > 0, N1 is N-1, factorial(N1,F1), F is N*F1.

fib(0,0).
fib(1,1).
fib(N,F) :- N > 1, N1 is N-1, N2 is N-2, fib(N1,F1), fib(N2,F2), F is F1+F2.

% Example goals: ?- factorial(5,F). ?- fib(7,F). ?- add(4,5,R).
