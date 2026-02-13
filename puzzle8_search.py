import copy
import time
#Find a way to keep track of search trees via a state of a list of lists that has the 8 tiles and one empty block

#keep track of previous states so that you do not restart and have infinite loops using sets of tuples maybe so that we can store them 
#in a set

#must keep track of nodes so that we know how we got to a state 
class Node:
  def __init__(self, state = None, h = 0, g = 0, parent = None, f = 0, depth = 0):
    if state is None:
      state = []
    self.state = state
    self.h = h #cost to goal which will be different depending on what search
    self.g = g #current cost 
    self.f = f
    self.parent = parent #add parent to keep track of our pats
    self.depth = depth

class Problem:
  def __init__(self, choice = 1):
    self.initialNode = Node()
    self.goalState = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    self.maxQueueSize = 1
    self.numOfNodesExpanded = 0
    self.FinalNode = Node()

    if choice == 1:
      self.initialNode.state = [[0, 2, 3], [4, 5, 6], [7, 8, 1]] #no solution test case

    elif choice == 2:
      numsEntered = set() #set to keep track of entered nums
      for i in range (0,3): # 3 by 3 state
        currRow = []
        print(f"Enter Row {i + 1}: ", end="")
        for j in range (0,3):
          num = int(input()) #must input one by one
          while(num in numsEntered or num < 0 or num > 8):        #loop to validate input and state
            print("Invalid or Already Entered Input Try Again: ")
            num = int(input("Enter number 0 - 8 at any order: "))
          numsEntered.add(num)
          currRow.append(num)
        self.initialNode.state.append(currRow)
    else:
      raise Exception("Invalid Option, Program Terminating")

def general_search(problem: Problem, queueing_funcion):
  visited = set()
  nodes = [problem.initialNode]

  while(True):
    if len(nodes) == 0:
      return -1
  
    node = nodes.pop(0)
    tuple_state = tuple(tuple(row) for row in node.state)

    if tuple_state in visited: #prevents from researching from a previous state
      continue

    visited.add(tuple_state)

    if node.state == problem.goalState: #If we reach our goal state
      problem.FinalNode = node
      problem.numOfNodesExpanded = len(visited)
      return node
    
    children = expand(node, visited)
    
    nodes = queueing_funcion(nodes, children)

    problem.maxQueueSize = max(problem.maxQueueSize, len(nodes))
    
def expand(node: Node, visited):
  children = []

  emptyCoord = 0,0
  for i in range (0, len(node.state)): #looks for empty slot to move also adapts to any size puzzle
    for j in range (0, len(node.state[0])):
      if node.state[i][j] == 0:
        emptyCoord = i,j

        #go down  go right  go up    go left
  moves = [[1, 0], [0, 1], [-1, 0], [0, -1]]
  #After we find the empty slot we can only move in 4 directions
  for i in range (0, 4):
    row = emptyCoord[0]
    col = emptyCoord[1]
    newRow = row + moves[i][0]
    newCol = col + moves[i][1]

    if newRow >= 0 and newRow < len(node.state) and newCol >= 0 and newCol < len(node.state[0]): #this will take care of any size of puzzle
      
      newState = copy.deepcopy(node.state) #make a proper deep copy of state

      newState[row][col] = newState[newRow][newCol] #move the tile onto the empty tile
      newState[newRow][newCol] = 0 

      stateTuple = tuple(tuple(row) for row in newState) #conver into a hashable state

      if stateTuple not in visited: 
        newNode = Node(newState, 0, node.g + 1, node, 0, node.depth + 1) #add cost to the newnode via g but don't change h
        children.append(newNode)

  return children

#enqueueing for bfs or uniform search cost since h(n) is hardcoded to 0 (FIFO)
def ucs(nodes, children):
  return nodes + children #just adds all possible children to the queue 
  
def a_star_misplaced(nodes, children):
  #Expand function which we call before passing in children to queueing will only have 4 possible states so we only need to check
  #which is the cheapest of the four I believe
  goalState = [[1, 2, 3], [4, 5, 6], [7, 8, 0]] #change for different size puzzles

  for child in children: #runs maximum 4 times if a parent has 4 children
    misplacedTiles = 0

    for i in range(0, len(child.state)): #runs max 9 times for 8 puzzle
      for j in range(0, len(child.state[0])):
        if child.state[i][j] != goalState[i][j] and child.state[i][j] != 0:
          misplacedTiles += 1

    child.h = misplacedTiles 
    child.f = child.h + child.g
    nodes.append(child)
  
  #sort using labmda 
  nodes.sort(key=lambda node: node.f)

  return nodes

def a_star_manhattan(nodes, children):
  
  for child in children: #runs maximum 4 times if a parent has 4 children
    distance = 0

    #Add the distance of a tile to it's correct position to h(n)
    for row in range(0, len(child.state)): #runs max 9 times for 8 puzzle
      for col in range(0, len(child.state[0])):
        if child.state[row][col] != 0:
          distance += tile_distance(row, col, child.state[row][col])
          
    child.h = distance
    child.f = child.h + child.g
    nodes.append(child)
  
  #sort using labmda 
  nodes.sort(key=lambda node: node.f)

  return nodes

def tile_distance(row, col, num):
  goalState = [[1, 2, 3], [4, 5, 6], [7, 8, 0]] #change for different size puzzles
  distance = 0
  x = 0
  y = 0
  for i in range(0, len(goalState)):
    for j in range(0, len(goalState[0])):
      if goalState[i][j] == num:
        x = i
        y = j

  distance += abs(row - x)
  distance += abs(col - y)

  return distance

def printPath(node: Node): #Function to print our path (does it backwards though)

  while(node.parent is not None):
    print("-----------")
    for row in node.state:
      print(row)
    node = node.parent

#Main

choice = int(input("Welcome to my 8-puzzle solver, Enter '1' for default puzzle or '2' to create your own: "))

p1 = Problem(choice)
p2 = copy.deepcopy(p1) 
p3 = copy.deepcopy(p1)

print("Using Uniformed Search Cost")
start = time.time()
solution = general_search(p1, ucs)
end = time.time()
print("Printing It's Path: ")
printPath(p1.FinalNode)
print("-----------")
for row in p1.initialNode.state:
  print(row)
print("------------------------------")

print("Using A* Misplaced Tile")
startMisplaced = time.time()
solution1 = general_search(p2, a_star_misplaced)
endMisplaced = time.time()
print("Printing It's Path: ")
printPath(p2.FinalNode)
print("-----------")
for row in p2.initialNode.state:
  print(row)
print("------------------------------")

print("Using A* Manhattan")
startManhattan = time.time()
solution2 = general_search(p3, a_star_manhattan)
endManhattan = time.time()
print("Printing It's Path: ")
printPath(p3.FinalNode)
print("-----------")
for row in p3.initialNode.state:
  print(row)
print("------------------------------")

if solution == -1:
  print("No solution found.")
  print(f"Seconds Taken to find no solution via UCS: {end - start}")
    
else:
  print("\n ----Solution found!----")
  print(f"Seconds Taken to find Solution via UCS: {end - start}")
  print(f"Solution Depth was: {p1.FinalNode.depth}")
  print(f"Number of Nodes Expanded: {p1.numOfNodesExpanded}")
  print(f"Max Queue Size: {p1.maxQueueSize}")

if solution1 == -1:
  print("No Solution Found")
  print(f"Seconds Taken to find no solution via A* Misplaced Tile: {endMisplaced - startMisplaced}")
else:
  print("\n ----Solution found!----")
  print(f"Seconds Taken to find Solution via A* Misplaced Tile: {endMisplaced - startMisplaced}")
  print(f"Solution Depth was: {p2.FinalNode.depth}")
  print(f"Number of Nodes Expanded: {p2.numOfNodesExpanded}")
  print(f"Max Queue Size: {p2.maxQueueSize}")

if solution2 == -1:
  print("\n No Solution Found")
  print(f"Seconds Taken to find no solution via A* Manhattan Tile: {endManhattan - startManhattan}")
else:
  print("\n ----Solution found!----")
  print(f"Seconds Taken to find Solution via A* Manhattan: {endManhattan - startManhattan}")
  print(f"Solution Depth was: {p3.FinalNode.depth}")
  print(f"Number of Nodes Expanded: {p3.numOfNodesExpanded}")
  print(f"Max Queue Size: {p3.maxQueueSize}")