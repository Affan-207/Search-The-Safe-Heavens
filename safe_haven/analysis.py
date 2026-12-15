"""
analysis.py
-----------
THE MAZE RUNNER - Mini Project 4: Reinforcement learning

Q3: choose the parameters of the 'ridge' grid so that the optimal policy makes
Thomas behave as described. Each function returns three numbers:

    (discount, noise, livingReward)

with 0 < discount <= 1 and 0 <= noise <= 1. 

    .    .    .    .    .    .    .
    .    #    .    +2   #    .    .       +2   the Berg (close)
    .    #    .    .    .    .    +10     +10  the Safe Haven (far)
    S    .    .    .    .    .    .       the bottom row of open cells is the
   -10  -10  -10  -10  -10  -10  -10      canyon EDGE; -10 is the canyon

A route is RISKY if it walks along the edge row (any edge cell after the
start), and SAFE if it never does.

Try your answers with:   python run.py -a value -g ridge --answer 3a
"""


def question3a():
    """Thomas jumps into the canyon (any -10) as fast as he can: life out here is so bad
    that ending it now is better than anything else."""
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    # A strongly negative step cost makes reaching the nearest canyon end early.
    discount = 1.0
    noise = 0.5
    livingReward = -2.0
    return discount, noise, livingReward


def question3b():
    """Thomas goes to the close Berg (+2) by the RISKY route along the edge."""
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    # A low discount prefers the close Berg and no noise keeps the edge route reliable.
    discount = 0.1
    noise = 0.0
    livingReward = 0.0
    return discount, noise, livingReward


def question3c():
    """Thomas goes to the far Safe Haven (+10) by the SAFE route."""
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    # A high discount values the far terminal, while the default noise permits a safe route.
    discount = 0.9
    noise = 0.2
    livingReward = 0.0
    return discount, noise, livingReward


def question3d():
    """Thomas goes to the far Safe Haven (+10) by the RISKY route along the edge."""
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    # A negative step cost discourages safe wandering and favors a shorter risky route.
    discount = 0.9
    noise = 0.2
    livingReward = -1.0
    return discount, noise, livingReward


def question3e():
    """Thomas never reaches any terminal cell: he stays out in the Scorch forever."""
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    # A positive step reward with no noise makes cycles more valuable than any terminal.
    discount = 1.0
    noise = 0.0
    livingReward = 0.1
    return discount, noise, livingReward
