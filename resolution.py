#!/usr/bin/env python3
"""Resolution theorem prover for propositional logic — zero deps."""
def parse_clause(s):return frozenset(s.strip().split())
def negate(lit):return lit[1:] if lit.startswith('~') else '~'+lit

def resolve(c1,c2):
    resolvents=set()
    for lit in c1:
        neg=negate(lit)
        if neg in c2:
            new=(c1-{lit})|(c2-{neg})
            resolvents.add(frozenset(new))
    return resolvents

def resolution_prove(clauses):
    clauses=set(clauses)
    while True:
        new=set()
        pairs=[(c1,c2) for c1 in clauses for c2 in clauses if c1!=c2]
        for c1,c2 in pairs:
            for r in resolve(c1,c2):
                if not r:return True  # empty clause = contradiction
                new.add(r)
        if new.issubset(clauses):return False
        clauses|=new

def test():
    # Prove: (p∨q) ∧ (~p∨q) ∧ (p∨~q) → q
    # Negate conclusion: add ~q
    clauses=[parse_clause("p q"),parse_clause("~p q"),parse_clause("p ~q"),parse_clause("~q")]
    assert resolution_prove(clauses)
    # Unsatisfiable: p ∧ ~p
    assert resolution_prove([parse_clause("p"),parse_clause("~p")])
    # Satisfiable (no proof)
    assert not resolution_prove([parse_clause("p q"),parse_clause("~p q")])
    print("Resolution prover tests passed!")
if __name__=="__main__":test()
