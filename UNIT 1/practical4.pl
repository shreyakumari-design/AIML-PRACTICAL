% Practical 4: College timetable database
faculty(mr_sharma).
faculty(ms_gupta).
subject(ai).
subject(java).
classroom(room101).
classroom(room202).
teaches(mr_sharma, ai).
teaches(ms_gupta, java).
scheduled(ai, monday, 10, room101).
scheduled(java, tuesday, 11, room202).

faculty_subject(F,S) :- teaches(F,S).
subject_room(S,R) :- scheduled(S,_,_,R).
faculty_timetable(F,Day,Time,Room) :-
    teaches(F,S), scheduled(S,Day,Time,Room).

% Example: ?- faculty_timetable(mr_sharma,D,T,R).
