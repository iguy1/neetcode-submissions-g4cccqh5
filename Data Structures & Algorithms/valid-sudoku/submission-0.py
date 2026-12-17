class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        boxes = {}

        for i in range(9):
            row_seen = set()
            col_seen = set()

            for j in range(9):
                row_num = board[i][j]
                col_num = board[j][i]
                box = (i // 3, j // 3)

                # Check rows
                if row_num != ".":
                    if row_num in row_seen:
                        return False
                    row_seen.add(row_num)

                # Check columns
                if col_num != ".":
                    if col_num in col_seen:
                        return False
                    col_seen.add(col_num)

                # Check boxes
                if row_num != ".":
                    if box not in boxes:
                        boxes[box] = set()

                    if row_num in boxes[box]:
                        return False

                    boxes[box].add(row_num)

        return True