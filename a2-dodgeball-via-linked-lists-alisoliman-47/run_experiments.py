# run_experiments.py
# Nov. 10, 2025
# Author: Ali Soliman
# MSE 240 Assignment 2 Step 3
# This program runs a time analysis on the class DodgeballManager utilizing Linked/Array Lists (empirical analysis)
# Takes in input for each method and outputs the ime analysis
# Student ID: 20951172
# Email: aasolima@uwaterloo.ca
#
# Use this program to run experiments and time methods that you implement
# Commenting can be light in this file
# Based on code by Oliver Schneider


import time
import random
from dodgeball_manager import DodgeballManager
from list.array_list import ArrayList
from list.linked_list import LinkedList
import contextlib
import io
import random
from dodgeball_player import DodgeballPlayer

import matplotlib.pyplot as plt

# helpers

def make_names(prefix: str, n: int) -> list[str]:
    return [f"{prefix}{i}" for i in range(n)]

def build_dm_basic(n_throwers: int, n_dodgers: int) -> DodgeballManager:
    return DodgeballManager(make_names("T", n_throwers), make_names("D", n_dodgers))

def build_dm_with_bench(n_bench: int) -> DodgeballManager:
    """1 thrower, n_bench dodgers; move all to bench."""
    dm = DodgeballManager(["T0"], make_names("B", n_bench))
    for i in range(n_bench):
        dm.hit("T0", f"B{i}")
    return dm

def build_dm_dodgers_and_bench(n_dodgers: int, n_bench: int) -> DodgeballManager:
    """Create n_dodgers + n_bench dodgers; bench the first n_bench."""
    total = n_dodgers + n_bench
    dm = DodgeballManager(["T0"], make_names("D", total))
    for i in range(n_bench):
        dm.hit("T0", f"D{i}")
    return dm

@contextlib.contextmanager
def silence_prints():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        yield

def time_call(setup_fn, call_fn, trials: int = 3) -> float:
    """
    Time ONLY the method invocation. setup_fn() must return
    a fresh object each trial; call_fn(obj) performs exactly one call.
    Returns ms.
    """
    # warmup
    obj = setup_fn()
    call_fn(obj)

    acc_ms = 0.0
    for _ in range(trials):
        obj = setup_fn()
        t0 = time.perf_counter()
        call_fn(obj)
        t1 = time.perf_counter()
        acc_ms += (t1 - t0) * 1000.0
    return acc_ms / trials

def sizes(N: int = 1000, samples: int = 100) -> list[int]:
    step = max(1, N // samples)
    return list(range(step, N + 1, step))

def plot_group(xs, series, title, ylabel, out_png):
    plt.figure()
    for label, ys in series:
        plt.plot(xs, ys, marker="o", label=label)
    plt.xlabel("n")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_png)
    plt.close()


# tiny wrappers to call_fn(obj) and make sure the parameters are all there
def print_throwers_silenced(dm: DodgeballManager):
    with silence_prints():
        dm.printThrowers()

def print_dodgers_silenced(dm: DodgeballManager):
    with silence_prints():
        dm.printDodgers()

def print_bench_silenced(dm: DodgeballManager):
    with silence_prints():
        dm.printBench()

def print_mvp_silenced(dm: DodgeballManager):
    with silence_prints():
        dm.printMVP()

def print_sorted_silenced(dm: DodgeballManager):
    with silence_prints():
        dm.printSortedScores()


# experiments (arraylist empirical)

# Empirical arraylist
def exp_boolean_accessors_array():
    print("Boolean Accessors (ArrayList)")
    xs = sizes()
    t_isThrower, t_isActiveDodger, t_isBenchedPlayer = [], [], []

    print("Index|isThrower(ms)|isActiveDodger(ms)|isBenchedPlayer(ms)")
    for n in xs:
        t1 = time_call(lambda: build_dm_basic(n, 1),
                       lambda dm: dm.isThrower(f"T{n-1}"))
        t2 = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: dm.isActiveDodger(f"D{n-1}"))
        t3 = time_call(lambda: build_dm_with_bench(n),
                       lambda dm: dm.isBenchedPlayer(f"B{n-1}"))
        t_isThrower.append(t1); t_isActiveDodger.append(t2); t_isBenchedPlayer.append(t3)
        print(f"{n}|{t1:.6f}|{t2:.6f}|{t3:.6f}")

    plot_group(xs,
               [("isThrower", t_isThrower),
                ("isActiveDodger", t_isActiveDodger),
                ("isBenchedPlayer", t_isBenchedPlayer)],
               "Boolean Accessors (ArrayList)", "time (ms)", "boolean_accessors.png")

# Empirical arraylist
def exp_count_accessors_array():
    print("Count Accessors (ArrayList)")
    xs = sizes()
    t_nBench, t_nActive = [], []

    print("Index|nBenchedPlayers(ms)|nActiveDodgers(ms)")
    for n in xs:
        t1 = time_call(lambda: build_dm_with_bench(n),
                       lambda dm: dm.nBenchedPlayers())
        t2 = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: dm.nActiveDodgers())
        t_nBench.append(t1); t_nActive.append(t2)
        print(f"{n}|{t1:.6f}|{t2:.6f}")

    plot_group(xs,
               [("nBenchedPlayers", t_nBench),
                ("nActiveDodgers", t_nActive)],
               "Count Accessors (ArrayList)", "time (ms)", "count_accessors.png")

# Empirical arraylist
def exp_main_logic_array():
    print("Main Logic (ArrayList)")
    xs = sizes()
    t_dodge, t_hit, t_catch = [], [], []

    print("Index|dodge(ms)|hit(ms)|catchBall(ms)")
    for n in xs:
        td = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: dm.dodge("T0", f"D{n-1}"))
        th = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: dm.hit("T0", f"D{n-1}"))
        tc = time_call(lambda: build_dm_dodgers_and_bench(n_dodgers=n, n_bench=n),
                       lambda dm: dm.catchBall("T0", f"D{2*n-1}", f"D{n-1}"))
        t_dodge.append(td); t_hit.append(th); t_catch.append(tc)
        print(f"{n}|{td:.6f}|{th:.6f}|{tc:.6f}")

    plot_group(xs,
               [("dodge", t_dodge),
                ("hit", t_hit),
                ("catchBall", t_catch)],
               "Main Logic (ArrayList)", "time (ms)", "main_logic.png")

# Empirical arraylist
def exp_main_printing_array():
    print("Main Printing (ArrayList)")
    xs = sizes()
    t_pThrow, t_pDodge, t_pBench = [], [], []

    print("Index|printThrowers(ms)|printDodgers(ms)|printBench(ms)")
    for n in xs:
        t1 = time_call(lambda: build_dm_basic(n, 1),
                       lambda dm: print_throwers_silenced(dm))
        t2 = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: print_dodgers_silenced(dm))
        t3 = time_call(lambda: build_dm_with_bench(n),
                       lambda dm: print_bench_silenced(dm))
        t_pThrow.append(t1); t_pDodge.append(t2); t_pBench.append(t3)
        print(f"{n}|{t1:.6f}|{t2:.6f}|{t3:.6f}")

    plot_group(xs,
               [("printThrowers", t_pThrow),
                ("printDodgers", t_pDodge),
                ("printBench", t_pBench)],
               "Main Printing (ArrayList)", "time (ms)", "main_printing.png")

# Empirical arraylist
def exp_complex_printing_array():
    print("Complex Printing (ArrayList)")
    xs = sizes()
    t_mvp, t_sorted = [], []

    print("Index|printMVP(ms)|printSortedScores(ms)")

    def build_all(n: int) -> DodgeballManager:
        dm = build_dm_dodgers_and_bench(n_dodgers=n, n_bench=n)
        # add T1..T{n-1} so throwers ~= n
        for i in range(1, n):
            dm.throwers.append(DodgeballPlayer(f"T{i}"))
        # seed deterministic scores
        for i in range(dm.throwers.length()):
            dm.throwers.get(i).score = i % 5
        for i in range(dm.dodgers.length()):
            dm.dodgers.get(i).score = (i * 2) % 7
        for i in range(dm.bench.length()):
            dm.bench.get(i).score = (i * 3) % 9
        return dm

    for n in xs:
        t1 = time_call(lambda n=n: build_all(n),
                       lambda dm: print_mvp_silenced(dm))
        t2 = time_call(lambda n=n: build_all(n),
                       lambda dm: print_sorted_silenced(dm))
        t_mvp.append(t1); t_sorted.append(t2)
        print(f"{n}|{t1:.6f}|{t2:.6f}")

    plot_group(xs,
               [("printMVP", t_mvp),
                ("printSortedScores", t_sorted)],
               "Complex Printing (ArrayList)", "time (ms)", "complex_printing.png")

# Class to implement linkedlist to be able to compare to array list in report
class DM(DodgeballManager):
    def __init__(self, throwers: list[str], dodgers: list[str]):
        if throwers is None or dodgers is None or len(throwers) == 0 or len(dodgers) == 0:
            raise ValueError("throwers and dodgers must be non-empty lists")

        self.throwers = LinkedList()
        self.dodgers  = LinkedList()
        self.bench    = LinkedList()

        for nm in throwers:
            self.throwers.append(DodgeballPlayer(nm))
        for nm in dodgers:
            self.dodgers.append(DodgeballPlayer(nm))
            
# configuration (Optimized for speed as this was incredibly slow)
N = 1000        
SAMPLES = 100   
TRIALS = 3     

# helpers

@contextlib.contextmanager
def silence_prints():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        yield

def time_call(setup_fn, call_fn, trials: int = TRIALS) -> float:
    """Time ONLY the target method, rebuild fresh objects each trial. Returns ms."""
    obj = setup_fn()  # warmup (not recorded)
    call_fn(obj)
    acc_ms = 0.0
    for _ in range(trials):
        obj = setup_fn()
        t0 = time.perf_counter()
        call_fn(obj)
        t1 = time.perf_counter()
        acc_ms += (t1 - t0) * 1000.0
    return acc_ms / trials

def sizes(N_: int = N, samples: int = SAMPLES):
    step = max(1, N_ // samples)
    return list(range(step, N_ + 1, step))

def plot_group(xs, series, title, ylabel, out_png):
    plt.figure()
    for label, ys in series:
        plt.plot(xs, ys, marker="o", label=label)
    plt.xlabel("n")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_png)
    plt.close()

def make_names(prefix: str, n: int):
    return [f"{prefix}{i}" for i in range(n)]

# Builders utilizing the DM class to build off it
def build_dm_basic(n_throwers: int, n_dodgers: int):
    return DM(make_names("T", n_throwers), make_names("D", n_dodgers))

def build_dm_with_bench(n_bench: int):
    """1 thrower, n_bench dodgers; move all to bench (via hit)."""
    dm = DM(["T0"], make_names("B", n_bench))
    for i in range(n_bench):
        dm.hit("T0", f"B{i}")
    return dm

def build_dm_dodgers_and_bench(n_dodgers: int, n_bench: int):
    """Create n_dodgers + n_bench dodgers; bench the first n_bench."""
    total = n_dodgers + n_bench
    dm = DM(["T0"], make_names("D", total))
    for i in range(n_bench):
        dm.hit("T0", f"D{i}")
    return dm

# Print wrappers (silence I/O so we measure algorithmic work)
def print_throwers_silenced(dm):
    with silence_prints():
        dm.printThrowers()

def print_dodgers_silenced(dm):
    with silence_prints():
        dm.printDodgers()

def print_bench_silenced(dm):
    with silence_prints():
        dm.printBench()

def print_mvp_silenced(dm):
    with silence_prints():
        dm.printMVP()

def print_sorted_silenced(dm):
    with silence_prints():
        dm.printSortedScores()

# experiments ( empirical method LinkedList)

def exp_boolean_accessors_linked():
    print("Boolean Accessors (LinkedList)")
    xs = sizes()
    t_isThrower, t_isActiveDodger, t_isBenchedPlayer = [], [], []

    print("Index|isThrower(ms)|isActiveDodger(ms)|isBenchedPlayer(ms)")
    for n in xs:
        t1 = time_call(lambda: build_dm_basic(n, 1),
                       lambda dm: dm.isThrower(f"T{n-1}"))
        t2 = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: dm.isActiveDodger(f"D{n-1}"))
        t3 = time_call(lambda: build_dm_with_bench(n),
                       lambda dm: dm.isBenchedPlayer(f"B{n-1}"))
        t_isThrower.append(t1); t_isActiveDodger.append(t2); t_isBenchedPlayer.append(t3)
        print(f"{n}|{t1:.6f}|{t2:.6f}|{t3:.6f}")

    plot_group(xs,
               [("isThrower", t_isThrower),
                ("isActiveDodger", t_isActiveDodger),
                ("isBenchedPlayer", t_isBenchedPlayer)],
               "Boolean Accessors (LinkedList)", "time (ms)", "boolean_accessors_linked.png")

def exp_count_accessors_linked():
    print("Count Accessors (LinkedList)")
    xs = sizes()
    t_nBench, t_nActive = [], []

    print("Index|nBenchedPlayers(ms)|nActiveDodgers(ms)")
    for n in xs:
        t1 = time_call(lambda: build_dm_with_bench(n),
                       lambda dm: dm.nBenchedPlayers())
        t2 = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: dm.nActiveDodgers())
        t_nBench.append(t1); t_nActive.append(t2)
        print(f"{n}|{t1:.6f}|{t2:.6f}")

    plot_group(xs,
               [("nBenchedPlayers", t_nBench),
                ("nActiveDodgers", t_nActive)],
               "Count Accessors (LinkedList)", "time (ms)", "count_accessors_linked.png")

def exp_main_logic_linked():
    print("Main Logic (LinkedList)")
    xs = sizes()
    t_dodge, t_hit, t_catch = [], [], []

    print("Index|dodge(ms)|hit(ms)|catchBall(ms)")
    for n in xs:
        td = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: dm.dodge("T0", f"D{n-1}"))
        th = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: dm.hit("T0", f"D{n-1}"))
        tc = time_call(lambda: build_dm_dodgers_and_bench(n_dodgers=n, n_bench=n),
                       lambda dm: dm.catchBall("T0", f"D{2*n-1}", f"D{n-1}"))
        t_dodge.append(td); t_hit.append(th); t_catch.append(tc)
        print(f"{n}|{td:.6f}|{th:.6f}|{tc:.6f}")

    plot_group(xs,
               [("dodge", t_dodge),
                ("hit", t_hit),
                ("catchBall", t_catch)],
               "Main Logic (LinkedList)", "time (ms)", "main_logic_linked.png")

def exp_main_printing_linked():
    print("Main Printing (LinkedList)")
    xs = sizes()
    t_pThrow, t_pDodge, t_pBench = [], [], []

    print("Index|printThrowers(ms)|printDodgers(ms)|printBench(ms)")
    for n in xs:
        t1 = time_call(lambda: build_dm_basic(n, 1),
                       lambda dm: print_throwers_silenced(dm))
        t2 = time_call(lambda: build_dm_basic(1, n),
                       lambda dm: print_dodgers_silenced(dm))
        t3 = time_call(lambda: build_dm_with_bench(n),
                       lambda dm: print_bench_silenced(dm))
        t_pThrow.append(t1); t_pDodge.append(t2); t_pBench.append(t3)
        print(f"{n}|{t1:.6f}|{t2:.6f}|{t3:.6f}")

    plot_group(xs,
               [("printThrowers", t_pThrow),
                ("printDodgers", t_pDodge),
                ("printBench", t_pBench)],
               "Main Printing (LinkedList)", "time (ms)", "main_printing_linked.png")

def exp_complex_printing_linked():
    print("Complex Printing (LinkedList)")
    xs = sizes()
    t_mvp, t_sorted = [], []

    print("Index|printMVP(ms)|printSortedScores(ms)")

    def build_all(n: int):
        dm = build_dm_dodgers_and_bench(n_dodgers=n, n_bench=n)
        # add T1..T{n-1} so throwers ~= n
        for i in range(1, n):
            dm.throwers.append(DodgeballPlayer(f"T{i}"))
        # deterministic scores so the work is meaningful and comparable
        for i in range(dm.throwers.length()):
            p = dm.throwers.get(i); p.score = i % 5
        for i in range(dm.dodgers.length()):
            p = dm.dodgers.get(i); p.score = (i * 2) % 7
        for i in range(dm.bench.length()):
            p = dm.bench.get(i); p.score = (i * 3) % 9
        return dm

    for n in xs:
        t1 = time_call(lambda n=n: build_all(n),
                       lambda dm: print_mvp_silenced(dm))
        t2 = time_call(lambda n=n: build_all(n),
                       lambda dm: print_sorted_silenced(dm))
        t_mvp.append(t1); t_sorted.append(t2)
        print(f"{n}|{t1:.6f}|{t2:.6f}")

    plot_group(xs,
               [("printMVP", t_mvp),
                ("printSortedScores", t_sorted)],
               "Complex Printing (LinkedList)", "time (ms)", "complex_printing_linked.png")

#  entry point (main)
if __name__ == "__main__":
    exp_boolean_accessors_linked()
    exp_count_accessors_linked()
    exp_main_logic_linked()
    exp_main_printing_linked()
    exp_complex_printing_linked()
    print("\nSaved: *_linked.png graphs")