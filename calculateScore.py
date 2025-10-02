class Solution(object):
    def calculateScore(self, instructions, values):
        n = len(instructions)
        visited = set()
        i = 0
        score = 0

        while 0 <= i < n and i not in visited:
            visited.add(i)
            if instructions[i] == "add":
                score += values[i]
                i += 1
            elif instructions[i] == "jump":
                i += values[i]
            else:
                raise ValueError("Invalid instruction: {}".format(instructions[i]))

        return score
