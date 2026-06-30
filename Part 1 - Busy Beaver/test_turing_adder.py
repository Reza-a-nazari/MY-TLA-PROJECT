# -*- coding: utf-8 -*-
from turing_machine import TuringMachine
from test_turing_machine_example1 import print_states

#create the Turing machine
transitions = {
    ('q0', '1'): ('q0', '1', 'R'),
    ('q0', '0'): ('q1', '0', 'R'),
    ('q1', ''): ('q2', '', 'L'),
    ('q2', '0'): ('q3', '', 'L'),
    ('q1', '1'): ('q4', '1', 'L'),
    ('q4', '0'): ('q5', '1', 'R'),
    ('q5', '1'): ('q5', '1', 'R'),
    ('q5', ''): ('q6', '', 'L'),
    ('q6', '1'): ('q7', '', 'L'),
    ('q7', '1'): ('q7', '1', 'L'),
    ('q7', ''): ('q3', '', 'R'),
}

if __name__ == "__main__":
    print_states(transitions)
    machine = TuringMachine(transitions, start_state='q0', accept_state='q3', blank_symbol='')

    def run(input_):
        w = input_
        print("Input:",w)
        print("Accepted" if machine.accepts(w) else "Rejected")
        machine.debug(w)
        print()

    # SHOULD ACCEPT
    run("110111")
    # outputs 11111

    # SHOULD ACCEPT
    run("11101111")
    #     # outputs 1111111
    run("0111")
    # outputs 111