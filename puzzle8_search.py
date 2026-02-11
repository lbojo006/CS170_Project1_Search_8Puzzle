
#Find a way to keep track of search trees via a state of a list of lists that has the 8 tiles and one empty block

#keep track of previous states so that you do not restart and have infinite loops using sets of tuples maybe so that we can store them 
#in a set

#must keep track of nodes so that we know how we got to a state 
class Node:
  def __init__(self):
    self.state = []
    self.h = 0 #cost to goal which will be different depending on what search
    self.g = 0 #current cost 

class Problem:
  def __init__(self, choice = 1):
    self.initialNode = Node()
    self.goalState = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    self.queue = []  #will be the queue of nodes for our problem

    if choice == 1:
      self.initialNode.state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
      self.queue.append(self.initialNode)

    elif choice == 2:
      numsEntered = set() #set to keep track of entered nums
      for i in range (0,3): # 3 by 3 state
        currRow = []
        for j in range (0,3):
          num = int(input("Enter numbers 0 - 8 at any order: "))
          while(num in numsEntered or num < 0 or num > 8):        #loop to validate input and state
            print("Invalid or Already Entered Input Try Again: ")
            num = int(input("Enter number 0 - 8 at any order: "))
          numsEntered.add(num)
          currRow.append(num)
        self.initialNode.state.append(currRow)
      self.queue.append(self.initialNode)
    else:
      raise Exception("Invalid Option, Program Terminating")

def general_search(problem: Problem, queueing_funcion):

  #Implement first way to make the queue and nodes
  nodes = ucs(problem.queue.pop()) #should only be one node at this line which is our initial node
  
  #Must find a way to keep track of previous states so that we do not revisit them using a set, perhaps with tuples

  while(True):
    if len(problem.queue) == 0:
      return -1
  
    node = nodes.pop(0)

    if node.state == problem.goalState:
      return node
    
    nodes = ucs(nodes, )

#enqueueing for bfs or uniform search cost since h(n) is hardcoded to 0 (FIFO)
def ucs(node: Node):
  print("I'm Uniformed Search Cost Search")
  
  
def a_star_misplaced():
  print("I'm A* Mispalced Tile Heuristic Search")

def a_star_manhattan():
  print("I'm A* Manhattan Distance Heuristic Search")

choice = int(input("Welcome to my 8-puzzle solver, Enter '1' for default puzzle or '2' to create your own: "))

p1 = Problem(choice)

general_search(p1, "UCS")
