#!/usr/bin/env python3
"""turing_machine2 - Turing machine simulator."""
import argparse, json

class TuringMachine:
    def __init__(self, rules, initial="q0", accept="qaccept", reject="qreject", blank="_"):
        self.rules = rules; self.state = initial
        self.accept = accept; self.reject = reject; self.blank = blank
        self.tape = {}; self.head = 0; self.steps = 0

    def load(self, input_str):
        for i, c in enumerate(input_str): self.tape[i] = c
        self.head = 0; self.state = "q0"; self.steps = 0

    def read(self): return self.tape.get(self.head, self.blank)

    def step(self):
        sym = self.read()
        key = (self.state, sym)
        if key not in self.rules: self.state = self.reject; return False
        new_state, write, move = self.rules[key]
        self.tape[self.head] = write
        self.state = new_state
        self.head += 1 if move == "R" else -1
        self.steps += 1
        return self.state not in (self.accept, self.reject)

    def run(self, max_steps=10000, verbose=False):
        while self.steps < max_steps:
            if verbose: self.show()
            if not self.step(): break
        return self.state == self.accept

    def show(self):
        lo = min(list(self.tape.keys()) + [self.head])
        hi = max(list(self.tape.keys()) + [self.head]) + 1
        tape_str = "".join(self.tape.get(i, self.blank) for i in range(lo, hi))
        pointer = " " * (self.head - lo) + "^"
        print(f"  [{self.state}] {tape_str}")
        print(f"         {pointer}")

    def get_tape(self):
        if not self.tape: return ""
        lo, hi = min(self.tape), max(self.tape) + 1
        return "".join(self.tape.get(i, self.blank) for i in range(lo, hi)).strip(self.blank)

def main():
    p = argparse.ArgumentParser(description="Turing machine simulator")
    p.add_argument("--demo", choices=["palindrome", "binary-inc", "busy-beaver"], default="palindrome")
    p.add_argument("-i", "--input", default="abcba")
    p.add_argument("-v", "--verbose", action="store_true")
    args = p.parse_args()
    if args.demo == "binary-inc":
        rules = {("q0","0"):("q0","0","R"),("q0","1"):("q0","1","R"),("q0","_"):("q1","_","L"),
                 ("q1","1"):("q1","0","L"),("q1","0"):("qaccept","1","R"),("q1","_"):("qaccept","1","R")}
        tm = TuringMachine(rules); tm.load(args.input or "1011")
    elif args.demo == "busy-beaver":
        rules = {("q0","0"):("q1","1","R"),("q0","1"):("q2","1","L"),
                 ("q1","0"):("q0","1","L"),("q1","1"):("q1","1","R"),
                 ("q2","0"):("q1","1","L"),("q2","1"):("qaccept","1","R")}
        tm = TuringMachine(rules); tm.load("")
    else:  # palindrome (simplified)
        rules = {("q0","a"):("q1","_","R"),("q0","b"):("q2","_","R"),("q0","_"):("qaccept","_","R"),
                 ("q1","a"):("q1","a","R"),("q1","b"):("q1","b","R"),("q1","_"):("q3","_","L"),
                 ("q3","a"):("q0a","_","L"),("q3","_"):("qaccept","_","R"),("q3","b"):("qreject","b","R"),
                 ("q0a","a"):("q0a","a","L"),("q0a","b"):("q0a","b","L"),("q0a","_"):("q0","_","R"),
                 ("q2","a"):("q2","a","R"),("q2","b"):("q2","b","R"),("q2","_"):("q4","_","L"),
                 ("q4","b"):("q0b","_","L"),("q4","_"):("qaccept","_","R"),("q4","a"):("qreject","a","R"),
                 ("q0b","a"):("q0b","a","L"),("q0b","b"):("q0b","b","L"),("q0b","_"):("q0","_","R")}
        tm = TuringMachine(rules); tm.load(args.input)
    result = tm.run(verbose=args.verbose)
    print(f"Result: {'ACCEPT' if result else 'REJECT'}")
    print(f"Steps: {tm.steps}, Tape: '{tm.get_tape()}'")

if __name__ == "__main__":
    main()
