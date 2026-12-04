% the input parsing is for SWI-Prolog
% for gprolog I think you don't need the input string -> codelist conversion

% idk how long these URLs live, but still
% https://swish.swi-prolog.org/p/aoc2026day4_native.pl
% to try online

/* USAGE:
 * 
 * input_to_var_list("?b", Barcode), find_smallest_match(Barcode, MinPat), length(MinPat, MinPatLen).
 */

cycle_match(Pattern, Barcode) :- cycle_match(Pattern, Pattern, Barcode).
cycle_match(_, _, []) :- !.

% reload if pattern is exhausted
cycle_match([], FullPattern, Barcode) :-
    !,
    cycle_match(FullPattern, FullPattern, Barcode).

cycle_match([X | PT], FullPattern, [X | BT]) :-
    cycle_match(PT, FullPattern, BT).

% second-arg starts with first-arg?
startswith([], []) :- !.
startswith([], _).
startswith([H|T1], [H|T2]) :- startswith(T1, T2).

find_smallest_match(Barcode, Pattern) :-
    startswith(Pattern, Barcode),
    Pattern \= [],
    cycle_match(Pattern, Barcode),
    !.


% input parsing convenience nonsense:

input_to_var_list(Input, VarList) :-
    string_codes(Input, InputCodeList),
    input_code_list_to_var_list(InputCodeList, VarList).

input_code_list_to_var_list([], []).

input_code_list_to_var_list([X | IRest], [_ | VLRest]) :-
    string_codes("?", [X]),
    !,
    input_code_list_to_var_list(IRest, VLRest).

input_code_list_to_var_list([X | IRest], [Y | VLRest]) :-
    atom_codes(Y, [X]),
    input_code_list_to_var_list(IRest, VLRest).
