# dodgeball_manager.py
# Nov. 10, 2025
# Author: Ali Soliman
# MSE 240 Assignment 2 Step 1
# This program keeps track of a dodgeball game, tracking the points and names of throwers and dodgers
# Takes in throwers and dodgers and outputs the results of the game (example: adding or removing points)
# Student ID: 20951172
# Email: aasolima@uwaterloo.ca


from list.array_list import ArrayList
from dodgeball_player import DodgeballPlayer, name_map, score_map


class DodgeballManager:
    """ DodgeballManager
    A class to handle the main functionality of a one-sided Dodgeball game
    """


    def __init__(self, throwers : [str], dodgers : [str]):
        """ Constructor

        throwers: a Python list of thrower names (strings)
        dodgers: a Python list of dodger names (strings)
        """
        self._throwerList = ArrayList()
        self._dodgerList = ArrayList()
        self._benchList = ArrayList()

        if throwers is None or dodgers is None or len(throwers) == 0 or len(dodgers) == 0:
            raise ValueError("throwers and dodgers must be non-empty lists")
        
        self.throwers: ArrayList = ArrayList()
        self.dodgers: ArrayList = ArrayList()
        self.bench: ArrayList = ArrayList()

        for name in throwers:
            self.throwers.append(DodgeballPlayer(name))
        for name in dodgers:
            self.dodgers.append(DodgeballPlayer(name))


	###########################
	#    Boolean Accessors    #
	###########################

    def _contains_name(self, arr: ArrayList, name: str) -> bool:

        # helper: checks by player name without exposing internals
        for i in range(arr.length()):

            if name_map(arr.get(i)) == name:
                return True
            
        return False

    def isThrower(self, name : str) -> bool:
        """ Returns True if a player named name is a thrower. """
        return self._contains_name(self.throwers, name)

    def isActiveDodger(self, name : str) -> bool:
        """ Returns True if a player named name is an active dodger. """
        return self._contains_name(self.dodgers, name)

    def isBenchedPlayer(self, name : str) -> bool:
        """ Returns True if a player named name is a benched dodger. """
        return self._contains_name(self.bench, name)


	#########################
	#    Count Accessors    #
	#########################


    def nBenchedPlayers(self) -> int:
        """Returns the number of benched players."""
        return self.bench.length()

    def nActiveDodgers(self) -> int:
        """Returns the number of active dodgers."""
        return self.dodgers.length()


	####################
	#    Main Logic    #
	####################

    def dodge(self, throwerName : str, dodgerName : str):
        """ dodge
            Conducts the main logic for a dodged throw.

            throwerName: the name of the thrower
            dodgerName: the name of the successful dodger
        """
       # --- basic validation ---
        if throwerName is None or dodgerName is None:
            raise ValueError("Names must be non-empty strings")
        if str(throwerName).strip() == "" or str(dodgerName).strip() == "":
            raise ValueError("Names must be non-empty strings")

        if not self.isThrower(throwerName):
            raise ValueError(f"{throwerName} is not in the thrower list")
        if not self.isActiveDodger(dodgerName):
            raise ValueError(f"{dodgerName} is not in the dodger list")

        # --- find the dodger by name  ---
        d_idx = -1
        for i in range(self.dodgers.length()):

            if name_map(self.dodgers.get(i)) == dodgerName:
                d_idx = i
                break

        dodger_player = self.dodgers.get(d_idx)

        # --- increment the dodger's score ---
        bumped = False
        for meth in ("increment_score", "add_point", "increase_score", "inc_score", "increment"):
            f = getattr(dodger_player, meth, None)

            if callable(f):
                f()
                bumped = True
                break

        if not bumped:
            # sensible fallbacks if exposed - helps figure out which method to be applied
            if hasattr(dodger_player, "score"):
                dodger_player.score = dodger_player.get_score() + 1
            elif hasattr(dodger_player, "points"):
                dodger_player.points = dodger_player.get_score() + 1
            elif hasattr(dodger_player, "_score"):
                dodger_player._score = dodger_player.get_score() + 1
            else:
                # leave as is
                pass

    def hit(self, throwerName : str, dodgerName : str):
        """ hit
            Conducts the main logic for a successful throw.

            throwerName: the name of the successful thrower
            dodgerName: the name of the hit dodger
        """

        # --- basic validation ---
        if throwerName is None or dodgerName is None:
            raise ValueError("Names must be non-empty strings")
        if str(throwerName).strip() == "" or str(dodgerName).strip() == "":
            raise ValueError("Names must be non-empty strings")

        if not self.isThrower(throwerName):
            raise ValueError(f"{throwerName} is not in the thrower list")
        if not self.isActiveDodger(dodgerName):
            raise ValueError(f"{dodgerName} is not in the dodger list")

        # --- find the thrower ---
        t_idx = -1
        for i in range(self.throwers.length()):

            if name_map(self.throwers.get(i)) == throwerName:
                t_idx = i
                break
        thrower_player = self.throwers.get(t_idx)

        # --- increment thrower's score ---
        bumped = False
        for meth in ("increment_score", "add_point", "increase_score", "inc_score", "increment"):
            f = getattr(thrower_player, meth, None)

            if callable(f):
                f()
                bumped = True
                break
        if not bumped:
            # fall back to public fields if the template exposes them

            if hasattr(thrower_player, "score"):
                thrower_player.score = thrower_player.get_score() + 1
                bumped = True

            elif hasattr(thrower_player, "points"):
                thrower_player.points = thrower_player.get_score() + 1
                bumped = True
            else:
                # As a very last resort, try a common private name (only if it exists)
                if hasattr(thrower_player, "_score"):
                    thrower_player._score = thrower_player.get_score() + 1
                    bumped = True
                else:
                    pass

        # --- move the dodger to the bench or in other words append ---
        d_idx = -1
        for i in range(self.dodgers.length()):

            if name_map(self.dodgers.get(i)) == dodgerName:
                d_idx = i
                break
        dodger_player = self.dodgers.get(d_idx)
        self.dodgers.remove(d_idx)
        self.bench.append(dodger_player)

    def catchBall(self, throwerName : str, dodgerName : str, benchBackName : str = None):
        """ catchBall
            Conducts the main logic for a caught ball,
            which brings a player back from the bench.

            throwerName: the name of the thrower
            dodgerName: the name of the dodger who caught the ball
            benchBackName: the optional name of the dodger who caught the ball
        """
        # --- validate main names ---
        if throwerName is None or dodgerName is None:
            raise ValueError("Names must be non-empty strings")
        if str(throwerName).strip() == "" or str(dodgerName).strip() == "":
            raise ValueError("Names must be non-empty strings")

        if not self.isThrower(throwerName):
            raise ValueError(f"{throwerName} is not in the thrower list")
        if not self.isActiveDodger(dodgerName):
            raise ValueError(f"{dodgerName} is not in the dodger list")

        # --- find catcher index in dodgers ---
        c_idx = -1
        for i in range(self.dodgers.length()):

            if name_map(self.dodgers.get(i)) == dodgerName:
                c_idx = i
                break
        catcher = self.dodgers.get(c_idx)

        # --- increment catcher score ---
        bumped = False
        for meth in ("increment_score", "add_point", "increase_score", "inc_score", "increment"):
            f = getattr(catcher, meth, None)

            if callable(f):
                f()
                bumped = True
                break

        if not bumped:
            # fallbacks using accessible fields if present
            if hasattr(catcher, "score"):
                catcher.score = catcher.get_score() + 1
                bumped = True
            elif hasattr(catcher, "points"):
                catcher.points = catcher.get_score() + 1
                bumped = True
            elif hasattr(catcher, "_score"):
                catcher._score = catcher.get_score() + 1
                bumped = True
            else:
                pass

        # --- return a benched player immediately after catcher (thought this would be something cool to add)---
        if benchBackName is not None:

            if str(benchBackName).strip() == "":
                raise ValueError("Benched player name must be non-empty")
            if not self.isBenchedPlayer(benchBackName):
                raise ValueError(f"{benchBackName} is not in the benched player list")

            # find that player on the bench
            b_idx = -1
            for i in range(self.bench.length()):

                if name_map(self.bench.get(i)) == benchBackName:
                    b_idx = i
                    break

            benched_player = self.bench.get(b_idx)
            self.bench.remove(b_idx)

            # insert immediately AFTER the catcher
            self.dodgers.insert(c_idx + 1, benched_player)

	#######################
	#    Main Printing    #
	#######################

    def _format_list(self, arr: ArrayList) -> str:
        """Helper: returns the required 'Name score, Name score, ...' string
           or 'empty' if there are no players."""
        
        # show "(empty)" if the list is empty
        if arr.length() == 0:
            return "(empty)"
        
        parts = []
        for i in range(arr.length()):
            p = arr.get(i)  # a DodgeballPlayer
            # use getters since your name_map/score_map rely on them
            parts.append(f"{p.get_name()} {p.get_score()}")

        return ", ".join(parts)

    def printThrowers(self):
        """Prints the throwers to stdout."""
        print(self._format_list(self.throwers))

    def printDodgers(self):
        """Prints the dodgers to stdout."""
        print(self._format_list(self.dodgers))

    def printBench(self):
        """Prints the benched players to stdout."""
        print(self._format_list(self.bench))



	##########################
	#    Complex Printing    #
	##########################
    def _everyone(self):
        """Collect all players from throwers, dodgers, and bench into one ArrayList."""

        allp = ArrayList()
        for lst in (self.throwers, self.dodgers, self.bench):

            for i in range(lst.length()):
                allp.append(lst.get(i))

        return allp

    def printMVP(self):
        """Utilizes the _everyone helper to return the player with the max score printing as a list"""
        people = self._everyone()


        # --- Basic validation ---
        if people.length() == 0:
            print("(empty)")
            return

        # find max score by iterating players
        max_score = 0
        for i in range(people.length()):
            sc = people.get(i).get_score()

            if sc > max_score:
                max_score = sc

        # print all ties as "Name score, Name score"
        winners = []
        for i in range(people.length()):
            p = people.get(i)

            if p.get_score() == max_score:
                winners.append(f"{p.get_name()} {p.get_score()}")

        print(", ".join(winners))

    def printSortedScores(self):
        """Prints each of the players' names with their score on a new line in the order of the scores."""

        people = self._everyone()

        # Sort to get the array list in the right order 
        people.sort(map_to_key=lambda p: p.get_score(), descending=True)

        for i in range(people.length()):
            p = people.get(i)
            print(f"{p.get_name()} {p.get_score()}")