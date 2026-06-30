# -*- coding: utf-8 -*-


import logging
from itertools import islice


class TuringMachine:


    def __init__(self, transitions, start_state='q0', accept_state='qa', reject_state='qr', blank_symbol=''):
        self.transitions = transitions
        self.start_state = start_state
        self.accept_state = accept_state
        self.reject_state = reject_state
        self.blank_symbol = blank_symbol

        self.logger = logging.getLogger(__name__)

    def run(self, input_):

        if isinstance(input_, str):
            tape = list(input_)
        else:
            if input_ is not None:
                tape = list(input_)
            else:
                tape = []

        if not tape:
            tape = [self.blank_symbol]

        current_state = self.start_state
        head_pos = 0

        while True:
            if head_pos >= len(tape):
                tape.append(self.blank_symbol)
            elif head_pos < 0:
                tape.insert(0, self.blank_symbol)
                head_pos = 0

            current_symbol = tape[head_pos]

            left_side = list(tape[:head_pos])
            right_side = list(tape[head_pos + 1:])

            config = {
                'state': current_state,
                'symbol': current_symbol,
                'left_hand_side': left_side,
                'right_hand_side': right_side
            }

            if current_state == self.accept_state:
                yield ('accept', config)
                break

            elif current_state == self.reject_state:
                yield ('reject', config)
                break

            transition_key = (current_state, current_symbol)
            if transition_key not in self.transitions:
                yield ('halt', config)
                break

            next_state, write_symbol, direction = self.transitions[transition_key]

            tape[head_pos] = write_symbol

            if direction == 'R':
                head_pos += 1
            elif direction == 'L':
                head_pos -= 1

            current_state = next_state
            yield (None, config)

    def accepts(self, input_, step_limit=10000):

        steps = self.run(input_)

        for _ in range(step_limit):
            try:
                action, config = next(steps)
                if action == 'accept':
                    return True
                elif action in ('reject', 'halt'):
                    return False
            except StopIteration:
                break
        else:
            self.logger.warning("Step limit of %d reached without halting.", step_limit)
            return None

    def rejects(self, input_, **kwargs):

        return self.accepts(input_, **kwargs) is False

    def debug(self, input_, step_limit=10000, colored=False):

        steps = self.run(input_)
        step_count = 0
        last_config = None
        final_action = None

        for action, config in islice(steps, step_limit):
            state = config['state']
            current = config['symbol']
            left = ''.join(config['left_hand_side'])
            right = ''.join(config['right_hand_side'])

            label = action if action is not None else '->'
            head_str = f"[{current}]"

            if colored:
                head_str = f"\033[92m[{current}]\033[0m"

            print(f"Step {step_count:3d} ({str(label):6s}) | State: {state:10s} | Tape: {left}{head_str}{right}")
            step_count += 1
            last_config = config
            final_action = action

        if final_action is None:
            print(f"  [Step limit of {step_limit} reached — machine may run forever]")

        if last_config is not None:
            full_tape = (
                last_config['left_hand_side']
                + [last_config['symbol']]
                + last_config['right_hand_side']
            )
            ones = sum(1 for s in full_tape if s == '1')
            tape_str = ''.join(full_tape).strip(self.blank_symbol) or self.blank_symbol
            print(f"  => Finished after {step_count} step(s) | Tape: {tape_str} | 1s written: {ones}")