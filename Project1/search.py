# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
#
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""
import time
import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:
    """

    # print("Start:", problem.getStartState())
    # print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    # print("Start's successors:", problem.getSuccessors(problem.getStartState()))

    # Data structure to store search tree
    s = util.Stack()
    s.push((problem.getStartState(), [])) # Tuple of (state->tuple, path -> list)

    # Visisted hashset
    v = set()

    while s.isEmpty() == False: # If it's empty stop the loop
        currentState, currentPath = s.pop()
        if currentState in v: continue
        if problem.isGoalState(currentState): return currentPath
        v.add(currentState)

        for successor in problem.getSuccessors(currentState):
            if successor not in v:
                newPath = currentPath + [successor[1]]
                s.push((successor[0], newPath))





    # initalize the stack






    # s = util.Stack() # Stack used for popping the last entry in the graph every loop
    # positionToPath = {} # A map used to correlate position to the path it took to get to that position, since every node is visited once. (4, 5) -> ['West', 'South', ...]

    # # Add initial position
    # s.push(problem.getStartState())
    # positionToPath.update({problem.getStartState():[]})

    # # Start the loop
    # while not s.isEmpty():
    #     position = s.pop()
    #     # print(position)
    #     successors = problem.getSuccessors(position) # List of truples [ ((state-x, state-y), Direction, Cost), ...]
    #     previousPath = positionToPath.get(position, [])

    #     for successor in successors:
    #         if successor[0] in positionToPath: continue # Already visited position, skip

    #         newPath = previousPath + [successor[1]] # Take previous path ['North', 'West'] an append the new direction 'South' = ['North', 'West', 'South'] 

    #         if problem.isGoalState(successor[0]):
    #             return newPath # This is what we're searching for the set of instructions to get to the goal state ['South', 'West', 'North' ...]
    #         positionToPath.update({successor[0]:newPath}) # Add new position and path to dicitonary
    #         s.push(successor[0]) # Add new position to stack


def breadthFirstSearch(problem):
    """Search the shallowest nodes in the search tree first."""
    que = util.Queue()
    positionToPath = {}
    startState = problem.getStartState()

    positionToPath.update({startState:[]})
    que.push(startState)

    while not que.isEmpty():
        # Primary difference between BFS & DFS is the dta structure and what "side" it pops from - left or right.
        position = que.pop() 
        previousPath = positionToPath[position]
        # print("Position: " + str(position))
        # print("Prev: " + str(previousPath))
        # time.sleep(5)
        successors = problem.getSuccessors(position)

        for successor in successors:
            if successor[0] in positionToPath: continue

            newPath = previousPath + [successor[1]] # Take previous path ['North', 'West'] an append the new direction 'South' = ['North', 'West', 'South'] 

            if problem.isGoalState(successor[0]):
                return newPath # This is what we're searching for the set of instructions to get to the goal state ['South', 'West', 'North' ...]
            positionToPath.update({successor[0] : newPath}) # Add new position and path to dicitonary
            que.push(successor[0]) # Add new position to stack

def uniformCostSearch(problem):
    """Search the node of least total cost first."""
    pq = util.PriorityQueue()
    positionToPath = {}
    positionToCost = {}
    startState = problem.getStartState()
    
    pq.push(startState, 0)
    positionToCost.update({startState:0})
    positionToPath.update({startState:[]})

    while not pq.isEmpty():
        position = pq.pop()
        previousPath = positionToPath.get(position)
        previousCost = positionToCost.get(position)
        successors = problem.getSuccessors(position)
        for successor in successors:
            if successor[0] in positionToPath: continue 
            newPath = previousPath + [successor[1]]
            newCost = previousCost + successor[2]

            if problem.isGoalState(successor[0]):
                return newPath
            
            positionToCost.update({successor[0] : newCost})
            positionToPath.update({successor[0] : newPath}) # Add new position and path to dicitonary
            
            pq.push(successor[0], newCost)
    util.raiseNotDefined()

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    
    return 0

def aStarSearch(problem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    pq = util.PriorityQueue()
    positionToPath = {}
    positionToCost = {}
    startState = problem.getStartState()
    
    pq.push(startState, 0)
    positionToCost.update({startState:(0+heuristic(startState, problem))})
    positionToPath.update({startState:[]})

    while not pq.isEmpty():
        position = pq.pop()
        previousPath = positionToPath.get(position)
        previousCost = positionToCost.get(position)
        successors = problem.getSuccessors(position)
        for successor in successors:
            if successor[0] in positionToPath: continue 
            newPath = previousPath + [successor[1]]
            fx = previousCost + successor[2] + heuristic(successor[0],problem) # Really the only change from UCS is this. fx = g(x) + h(x) where g is the cost and h is the heuristic

            if problem.isGoalState(successor[0]):
                return newPath
            
            positionToCost.update({successor[0] : fx})
            positionToPath.update({successor[0] : newPath}) # Add new position and path to dicitonary
            
            pq.push(successor[0], fx)
    


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
