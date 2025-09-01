import random

def create_board(rows,cols,candy_types):
    board = []
    for _ in range(rows):
      row = [random.choice(candy_types)for _ in range(cols)]
      board.append(row)
    return board

class GameLogic:
  def __init__(self, rows, cols, candy_types):
    self.rows = rows
    self.cols = cols
    self.candy_types = candy_types
    self.board = [[(i+j) % len(candy_types) for j in range(cols)] for i in range(rows)]

  def swap_candies(self,pos1,pos2):
    """Swap two candies on the board"""
    r1,c1=pos1
    r2,c2=pos2

    #Onl allow swap if he are neighbors
    if abs(r1 - r2) + abs(c1 - c2) == 1:
        self.board[r1][c1],self.board[r2][c2]= self.board[r2][c2],self.board[r1][c1]
        return True
    return False


  def print_board(self):
        for now in self.board:
          print(row)

  def find_matches(self):
      """Return a list of positions where 3+ candies are in a row or column"""
      matches = []

      # Horizontal matches
      for row in range(self.rows):
          count = 1
          for col in range(1, self.cols):
              if self.board[row][col] == self.board[row][col-1]:
                  count += 1
              else:
                  if count >= 3:
                      for k in range(col-count, col):
                          matches.append((row, k))
                  count = 1
          if count >= 3:
              for k in range(self.cols-count, self.cols):
                  matches.append((row, k))

      # Vertical matches
      for col in range(self.cols):
          count = 1
          for row in range(1, self.rows):
              if self.board[row][col] == self.board[row-1][col]:
                  count += 1
              else:
                  if count >= 3:
                      for k in range(row-count, row):
                          matches.append((k, col))
                  count = 1
          if count >= 3:
              for k in range(self.rows-count, self.rows):
                  matches.append((k, col))

      return matches

  def remove_matches(self):
    """Find matches, remove them, collapse board, and fill new candies"""
    matches = self.find_matches()
    print("Matches found:", matches)  
    if not matches:
       return 0   

    # Remove matched candies
    for r, c in matches:
        self.board[r][c] = None

    # Collapse the board column by column
    for col in range(self.cols):
        candies = [self.board[row][col] for row in range(self.rows) if self.board[row][col] is not None]
        missing = self.rows - len(candies)
        new_candies = [random.randint(0, len(self.candy_types)-1) for _ in range(missing)]
        for row in range(self.rows):
            if row < missing:
                self.board[row][col] = new_candies[row]
            else:
                self.board[row][col] = candies[row - missing]

    return True  



 