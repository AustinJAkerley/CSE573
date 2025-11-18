# multiAgents.py
# --------------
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


from collections import deque
from util import manhattanDistance
from game import Directions
import random, util

from game import Agent

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """
    posToCount = {}

    def getAction(self, gameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        # newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        h = 0
        for ghost in newGhostStates: # Eval 1
            ghostPosition = ghost.getPosition()
            distanceToGhost = abs(newPos[0]-ghostPosition[0]) + abs(newPos[1] -ghostPosition[1])
            if distanceToGhost < 2: 
                h = -float("inf")

        foodDistances = []
        for food in newFood.asList():
            foodDistances.append(manhattanDistance(newPos, food))
                                  
        if foodDistances != []: # Eval 2
              h += 10 / (1 + min(foodDistances)) # Higher score the closer you are to a food.

        return successorGameState.getScore() + h # h is our weighted sum of the evals

def scoreEvaluationFunction(currentGameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        print(gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        PACMAN = 0
        GHOSTS = [i for i in range(1, gameState.getNumAgents())] # Start at 1 to account for pacman
        

        def value(state, agentIndex, currentDepth):
            if state.isWin() or state.isLose() or currentDepth == self.depth:
                return self.evaluationFunction(state)
            
            elif agentIndex == PACMAN:  # Pacman (max)
                v = float('-inf')
                for action in state.getLegalActions(agentIndex):
                    successor = state.generateSuccessor(agentIndex, action)
                    v = max(v, value(successor, agentIndex+1, currentDepth))
                return v
            
            elif agentIndex in GHOSTS: # Ghosts (min)
                v = float('inf')
                nextAgent = (agentIndex + 1) % state.getNumAgents()
                for action in state.getLegalActions(agentIndex):
                    successor = state.generateSuccessor(agentIndex, action)
                    if nextAgent == PACMAN: # Increase the currentDepth, it's pacman's turn
                        v = min(v, value(successor, nextAgent, currentDepth+1))
                    elif nextAgent in GHOSTS: # Don't increase the currentDepth more ghosts to move.
                        v = min(v, value(successor, nextAgent, currentDepth))
                return v

        legalMoves = gameState.getLegalActions(0)
        bestScore = float('-inf')
        bestActions = []
        for action in legalMoves:
            successor = gameState.generateSuccessor(0, action)
            score = value(successor, 1, 0)
            if score > bestScore:
                bestScore = score
                bestActions = [action]
            elif score == bestScore:
                bestActions.append(action)
        return random.choice(bestActions)

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        PACMAN = 0
        GHOSTS = [i for i in range(1, gameState.getNumAgents())] # Start at 1 to account for pacman

        def value(state, agentIndex, currentDepth, alpha, beta):
            if state.isWin() or state.isLose() or currentDepth == self.depth:
                return self.evaluationFunction(state)
            
            elif agentIndex == PACMAN:  # Pacman
                v = float('-inf')
                for action in state.getLegalActions(agentIndex):
                    successor = state.generateSuccessor(agentIndex, action)
                    v = max(v, value(successor, agentIndex+1, currentDepth, alpha, beta))
                    if v > beta:
                        return v # Don't continue with the other actions (pruning)
                    alpha = max(alpha, v)
                    
                return v
    
            elif agentIndex in GHOSTS: # Ghosts
                v = float('inf')
                nextAgent = (agentIndex + 1) % state.getNumAgents()
                for action in state.getLegalActions(agentIndex):
                    successor = state.generateSuccessor(agentIndex, action)
                    if nextAgent == PACMAN: # Increase the currentDepth, it's pacman's turn
                        v = min(v, value(successor, nextAgent, currentDepth+1, alpha, beta))
                    else: # Don't increase the currentDepth more ghosts to move.
                        v = min(v, value(successor, nextAgent, currentDepth, alpha, beta))
                    if v < alpha:
                        return v # Don't continue with the other actions (pruning)
                    beta = min(v, beta)
    
                return v

        legalMoves = gameState.getLegalActions(0)
        bestScore = float('-inf')
        bestActions = []
        rootAlpha = float("-inf")
        rootBeta = float("inf")
        for action in legalMoves:
            successor = gameState.generateSuccessor(0, action)
            score = value(successor, 1, 0, rootAlpha, rootBeta)
            if score > bestScore:
                bestScore = score
                bestActions = [action]
            elif score == bestScore:
                bestActions.append(action)

            rootAlpha = max(rootAlpha, score) # root level alpha tracking
        return random.choice(bestActions)

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        PACMAN = 0
        GHOSTS = [i for i in range(1, gameState.getNumAgents())] # Starting at 1 to account for pacman
        

        def value(state, agentIndex, currentDepth):
            if state.isWin() or state.isLose() or currentDepth == self.depth:
                return self.evaluationFunction(state)
            
            elif agentIndex == PACMAN:  # Pacman (max)
                v = float('-inf')
                for action in state.getLegalActions(agentIndex):
                    successor = state.generateSuccessor(agentIndex, action)
                    v = max(v, value(successor, agentIndex+1, currentDepth))
                return v
            
            elif agentIndex in GHOSTS: # Expectations (expecti)
                v = 0
                nextAgent = (agentIndex + 1) % state.getNumAgents()
                actions = state.getLegalActions(agentIndex)
                p = 1/len(actions) # Probability is uniform in this case.
                for action in actions:
                    successor = state.generateSuccessor(agentIndex, action)
                    if nextAgent == PACMAN: # Increase the currentDepth, it's pacman's turn
                        v += p * value(successor, nextAgent, currentDepth+1)
                    elif nextAgent in GHOSTS: # Don't increase the currentDepth more ghosts to move.
                        v += p * value(successor, nextAgent, currentDepth)
                return v 

        legalMoves = gameState.getLegalActions(0)
        bestScore = float('-inf')
        bestActions = []
        for action in legalMoves:
            successor = gameState.generateSuccessor(0, action)
            score = value(successor, 1, 0)
            if score > bestScore:
                bestScore = score
                bestActions = [action]
            elif score == bestScore:
                bestActions.append(action)
        return random.choice(bestActions)
        

def betterEvaluationFunction(currentGameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION:    # If pacman can be eaten by a ghost return -500 
                    # If pacman is close to eating a ghost return up to +200  
                    # If pacman is near a capsule return up to +50 
                    # If food remains in the game return the opposite(-) of the distance from pacman to the nearest mazeDistance food
    """

    # initial state vars
    pacmanPosition = currentGameState.getPacmanPosition()
    food = currentGameState.getFood().asList()
    ghostStates = currentGameState.getGhostStates()
    ghostScaredTimes = [ghostState.scaredTimer for ghostState in ghostStates]

    # If pacman can be eaten by a ghost return -500
    # If pacman is close to eating a ghost return up to +200 
    ghostIndex = 0
    for i, ghost in enumerate(ghostStates):
        ghostPosition = ghost.getPosition()
        distanceToGhost = manhattanDistance(pacmanPosition, ghostPosition)
        scaredTimer = ghostScaredTimes[i]
        # If pacman can be eaten by a ghost return -500
        if distanceToGhost < 2 and scaredTimer == 0:
            ghostIndex += -500
        # If pacman is close to eating a ghost return up to +200
        if scaredTimer > 0 and distanceToGhost > 0:
            ghostIndex += 200 / distanceToGhost

    # If pacman is near a capsule return up to +50
    capsules = currentGameState.getCapsules()
    capsuleReward = 0

    # If any ghost is scared, Pacman just ate a capsule
    scaredGhostFound = False
    for ghost in ghostStates:
        if ghost.scaredTimer > 0:
            scaredGhostFound = True
            break
    if scaredGhostFound:
        capsuleReward += 50
    elif capsules != []:
        minCapsuleDist = mazeDistance(currentGameState, capsules)
        capsuleReward += 50 / (1 + minCapsuleDist) # The closer to a capsule the better

    # If food remains in the game return the opposite(-) of the distance from pacman to the nearest mazeDistance food.
    minFoodDist = -mazeDistance(currentGameState, food)
    
    # Return evaluation with all the weight funcs
    return currentGameState.getScore() + ghostIndex + capsuleReward + minFoodDist


def mazeDistance(gameState, targetList, maxDepth = 15):

    bfsDistanceToFood = 0

    q = util.Queue()
    s = set()

    q.push(gameState)
    s.add(gameState.getPacmanPosition())

    # print(targetList)
    if len(targetList) == 0: return 0 # Weird edge case check, should be handled by .isWin and .isLose, but ya never know 

    while not q.isEmpty():
        q_len = len(q.list)
        for i in range(0, q_len): # BFS - level by level
            currentState = q.pop()
            currentPos = currentState.getPacmanPosition()
            # print(currentState.getPacmanPosition())

            if currentPos in targetList or bfsDistanceToFood == maxDepth: 
                return bfsDistanceToFood
            
            actions = currentState.getLegalActions(0)
            successors = [currentState.generatePacmanSuccessor(action) for action in actions]
            for suc in successors:
                spos = suc.getPacmanPosition()
                if spos in s:
                    continue
                q.push(suc)
                s.add(spos)
        bfsDistanceToFood += 1
    return bfsDistanceToFood

# Abbreviation
better = betterEvaluationFunction
