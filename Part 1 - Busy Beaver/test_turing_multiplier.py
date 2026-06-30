# -*- coding: utf-8 -*-
from turing_machine import TuringMachine
from test_turing_machine_example1 import print_states

#create the Turing machine
transitions = {
    ('q0', '1'): ('q0', 'x', 'R'),
    ('q0', '0'): ('q1', '0', 'R'),
    ('q1', '1'): ('q1', 'y', 'R'),
    ('q1', '_'): ('q2', '_', 'L'),
    ('q2', 'y'): ('q2', 'y', 'L'),
    ('q2', '0'): ('q3', '0', 'L'),
    ('q3', 'x'): ('q3', 'x', 'L'),
    ('q3', '_'): ('q4', '_', 'R'),
    ('q4', 'x'): ('q5', '1', 'R'),
    ('q5', 'x'): ('q5', 'x', 'R'),
    ('q5', '0'): ('q6', '0', 'R'),
    ('q6', 'y'): ('q7', 'T', 'R'),
    ('q6', 'Z'): ('q9', 'Z', 'L'),
    ('q7', 'y'): ('q7', 'y', 'R'),
    ('q7', 'Z'): ('q7', 'Z', 'R'),
    ('q7', '_'): ('q8', 'Z', 'L'),
    ('q8', 'y'): ('q8', 'y', 'L'),
    ('q8', 'Z'): ('q8', 'Z', 'L'),
    ('q8', 'T'): ('q6', 'T', 'R'),
    ('q9', 'T'): ('q9', 'y', 'L'),
    ('q9', '0'): ('q10', '0', 'L'),
    ('q10', 'x'): ('q10', 'x', 'L'),
    ('q10', '1'): ('q4', '1', 'R'),
    ('q4', '0'): ('q11', '0', 'L'),
    ('q11', '1'): ('q11', '1', 'L'),
    ('q11', '_'): ('q12', '_', 'R'),
    ('q12', '1'): ('q12', '_', 'R'),
    ('q12', '0'): ('q13', '_', 'R'),
    ('q13', 'y'): ('q13', '_', 'R'),
    ('q13', 'Z'): ('q14', '1', 'R'),
    ('q13', '_'): ('q16', '_', 'R'),
    ('q14', 'Z'): ('q14', '1', 'R'),
    ('q14', '_'): ('q15', '_', 'L'),
    ('q15', '1'): ('q15', '1', 'L'),
    ('q15', '_'): ('q16', '_', 'R'),
}
if __name__ == "__main__":
    print_states(transitions)
    machine = TuringMachine(
        transitions,
        start_state='q0',
        accept_state='q16',
        blank_symbol='_'
    )
    def run(input_):
        w = input_
        print("Input:",w)
        print("Accepted" if machine.accepts(w) else "Rejected")
        machine.debug(w, step_limit=10000)

        print()

    # SHOULD ACCEPT
    run("110111")
    # outputs 111111

    # SHOULD ACCEPT
    run("11101111")
    # outputs 111111111111

    run("01111")
