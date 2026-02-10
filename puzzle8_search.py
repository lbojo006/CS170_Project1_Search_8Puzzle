
#Find a way to keep track of search trees via a state of a of a list of list that has the 8 tiles and one empty block

#keep track of previous states so that you do not restart and have infinite loops

class Problem:

  initialState = [[]]
  goalState = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]

  def __init__(self):
    print("Default Starting State")
    self.initialState = [[1, 2, 3], [4, 5, 6], [8, 7, 0]] #Initial state for testing depth of 1

  def __init__(self, choice):
    if choice == 1:
      self.state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    elif choice == 2:
      for i in range (0,7):
        num = int(input("Enter numbers 1 - 8 at any order"))
        #Finish implementing later

    else:
      print("Invalid Option, Program Terminating")



def general_search(problem, queueing_funcion):
  print("Hello I guess")

choice = int(input("Welcome to my 8-puzzle solver, Enter '1' for default puzzle or '2' to create your own: "))

p1 = Problem(choice)

general_search()  