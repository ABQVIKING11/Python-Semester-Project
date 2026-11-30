import random
from time import sleep

# Die class that creates the Die object
class Die:
    #Is a single die with a given number of sides
    def __init__(self, sides=6): #Sides are automatically set to 6
        self.sides = sides

    def roll(self):
        #Roll the die and return a number from 1 to sides
        return random.randint(1, self.sides) #randomly picks a side from 1 to number of sides

    def __str__(self):
        return f"d{self.sides}" 

class LoadedDie(Die): #Loaded die class, allowing to create a loaded die

    def __init__(self, sides=6, loaded_side=6, weight=0.5):
        super().__init__(sides) #calls from Die's sides method
        self.loaded_side = loaded_side
        self.weight = weight

    def roll(self):
        #Override Die.roll() so the loaded side comes up more often
        if random.random() < self.weight: #higher chance for the loaded side to land
            return self.loaded_side #returns the loaded side if it lands on the weight
        return super().roll()

    def __str__(self):
        return f"loaded d{self.sides} (favors {self.loaded_side})"


class CoinFlip(Die): #coin flip class generates a two sided die
    #A coin that returns Heads or Tails

    def __init__(self):
        super().__init__(2)

    def roll(self):
        #Override Die.roll() to return Heads or Tails
        result = super().roll()
        if result == 1:
            return "Heads"
        return "Tails"

    def __str__(self):
        return "coin"


class DiceRoller:
    #Holds a group of dice, rolls them together and keeps its history

    def __init__(self): #Creates empty lits for the dice in the cup and all past rolls
        self.dice = []  
        self.history = []

    def add_die(self, die):
        #Put a die, coin, or loaded die into the cup
        self.dice.append(die)
    
    def clear(self):
        #Empty the cup
        self.dice = []

    def show_cup(self):
        #Print the dice currently in the cup
        if not self.dice:
            print("The cup is empty")
            return
        names = []
        for die in self.dice:
            names.append(str(die))
        print("In the cup:", ", ".join(names))

    def roll_all(self): #Rolls all dice and then puts the results inside the history list while returning all results
        
        results = []
        for die in self.dice:
            results.append(die.roll())
        self.history.append(results)
        return results

    def total(self, results):
        #Add up the numbered results (skips Heads/Tails)
        total = 0
        for r in results:
            if isinstance(r, int): #checks only for int
                total += r
        return total

    def show_history(self):
        #Print every roll made so far
        if not self.history:
            print("No rolls yet")
            return
        for i, roll in enumerate(self.history, start = 1):
            print(f"Roll {i}: {roll}")


    def simulate(self, num_rolls=1000):
        #Roll the cup many times and print the totals
        counts = {} #empty dict

        for _ in range(num_rolls):
            results = []
            for die in self.dice:
                results.append(die.roll())
            t = self.total(results)

            if t in counts:
                counts[t] += 1
            else:
                counts[t] = 1

        print(f"\nResults of {num_rolls} rolls:")
        for t in sorted(counts):
            bar = "#" * (counts[t] // 5)
            print(f"{t:>3}: {bar} ({counts[t]})") #formatting 


def get_number(prompt, minimum, maximum): #tool to make sure the input matches the question
    while True:
        text = input(prompt).strip() #shows question and promts the user for input
        if text.isdigit(): #checks only for int
            number = int(text)
            if minimum <= number <=maximum:
                return number
        print(f"Please enter a whole number from {minimum} to {maximum}.")


def main():
    cup = DiceRoller() #Creates an empty cup
    running = True

    while running:
        print("\n===== DICE ROLLER =====")
        sleep(0.1)
        cup.show_cup() #show whats inside the cup
        #Prints options for user
        print("1. Add normal dice")
        sleep(0.1)
        print("2. Add a loaded die")
        sleep(0.1)
        print("3. Add a coin")
        sleep(0.1)
        print("4. Roll the cup")
        sleep(0.1)
        print("5. Simulate 1000 rolls")
        sleep(0.1)
        print("6. Show roll history")
        sleep(0.1)
        print("7. Empty the cup")
        sleep(0.1)
        print("8. Quit")
        sleep(0.1)
        choice = input("Choose an option: ").strip() #takes user input

        if choice == "1":
            sides = get_number("\nChoose a number of sides: ", 2, 100) #call the get_number method to check for a valid input
            cup.add_die(Die(sides)) #adds new die to the cup

        elif choice == "2": #Adds loaded die with based on user input
            sides = get_number("\nChoose a number of sides: ", 2, 100)
            loaded = get_number(f"Which side is loaded (1-{sides}): ", 1, sides)
            percent = get_number("How often should it land on that side (1-100%)?: ", 1, 100)
            weight = percent / 100  #makes the weight input an actual decimal
            cup.add_die(LoadedDie(sides, loaded, weight))

        elif choice == "3":
            cup.add_die(CoinFlip()) #Add coin to the roller

        elif choice == "4":
            if not cup.dice:
                print("\nAdd some dice first!")
                sleep(0.5)
            else:
                print("\nRolling...")
                sleep(1)
                results = cup.roll_all()
                print("Rolled:", results)
                print("Total:", cup.total(results))

        elif choice == "5":
            if not cup.dice:
                print("\nAdd some dice first!")
                sleep(0.5)
            else:
                print("\nSimulating 1000 rolls...")
                sleep(1)
                cup.simulate()

        elif choice == "6":
            print("\nPrinting History...")
            sleep(1)
            cup.show_history()

        elif choice == "7":
            print("\nClearing the cup...")
            sleep(1)
            cup.clear()
            print("Cup all clear!")

        elif choice == "8":
            print("\nGoodbye!")
            running = False

        else:
            print("\nInvalid input, try again.")
            
main()



