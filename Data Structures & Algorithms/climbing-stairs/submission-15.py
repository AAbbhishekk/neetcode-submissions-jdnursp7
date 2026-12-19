class Solution:
    def climbStairs(self, n: int) -> int:
        map={}
        map[2]=2
        map[1]=1

        def f(n):
            if n in map:
                return map[n]

            map[n] = f(n-1) + f(n-2)
            return map[n]


        return f(n)
        