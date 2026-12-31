class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def check(list1: list[str], list2: list[str], list3: list[str]):
            concat = list1+list2+list3
            without = []
            for i in range(len(concat)):
                if concat[i] != ".":
                    without.append(concat[i])
                if len(without) != len(set(without)):
                    return False
            return True

        def check(concat: list[str]):
            without = []
            for i in range(len(concat)):
                if concat[i] != ".":
                    without.append(concat[i])
                if len(without) != len(set(without)):
                    return False
            return True


        for i in board:
            if not check(i):
                return False
        
        transpose = []
        for i in range(len(board)):
            temp = []
            for each in board:
                temp.append(each[i])
            transpose.append(temp)
            temp = []

        for i in transpose:
            if not check(i):
                return False
        
        for i in range(3):
            current = board[i*3:(i+1)*3]
            for n in range(3):
                temp = []
                for each in current:
                    temp += each[n*3:(n+1)*3]
                if not check(temp):
                    return False
                temp = []
    
        return True
        
