class Solution:
    def countArrangement(self, n: int) -> int:

        #Method 1 - Backtrack and form each number and in the end check if they are beautiful
        #TC - n! for permutations, n for check => n*n!, SC - O(n)
        #
        # def isbeauti(path):
        #     for i in range(1, len(path) + 1):
        #         if path[i-1] % i != 0 and i % path[i-1] != 0:
        #             return False
        #     return True

        # def helper(path):
        #     nonlocal c
        #     # base
        #     if len(path) == n:
        #         if isbeauti(path):
        #             c += 1
        #         return

        #     # logic
        #     for i in range(1, n + 1):
        #         if i not in used:
        #             # action
        #             used.add(i)
        #             path.append(i)
        #             # recurse
        #             helper(path)
        #             # backtrack
        #             path.pop()
        #             used.remove(i)

        # c = 0
        # used = set()
        # helper([])
        # return c

        #Method 2 - Instead of waiting till end, if at any point its not beautiful then prune this current branch
        #TC - n! for permutations => n!, SC - O(n)
        def helper(pos):
            nonlocal c
            # base
            if pos > n:
                c += 1
                return

            # logic
            for i in range(1, n + 1):
                if i not in used and (pos % i == 0 or i % pos == 0):
                    # action
                    used.add(i)
                    # recurse
                    helper(pos + 1)
                    # backtrack
                    used.remove(i)

        c = 0
        used = set()
        helper(1)
        return c
