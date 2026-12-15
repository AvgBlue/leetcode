from typing import List, Tuple


class Solution:
    
    def findFarmlandDFS(self, land: list[list[int]]) -> list[list[int]]:
        m: int = len(land)
        n: int = len(land[0])
        result=[]
        directions= [(1, 0),(0, 1)]
        for i in range(m):
            for j, val in enumerate(land[i]):
                if val == 1:
                    max_x,max_y=-1,-1
                    def dfs(x: int, y: int):
                        nonlocal max_x,max_y
                        land[x][y] = 0
                        if x > max_x:
                            max_x = x

                        if y > max_y:
                            max_y = y
                        for d1, d2 in directions:
                            new_x = x + d1
                            new_y = y + d2
                            if (
                                0 <= new_x <= m - 1
                                and 0 <= new_y <= n - 1
                                and land[new_x][new_y] == 1
                            ):
                                dfs(new_x, new_y)
                    dfs(i, j)
                    min_x,min_y=i,j
                    result.append([min_x,min_y,max_x,max_y])
        return result

    def findFarmlandBFS(self, land: list[list[int]]) -> list[list[int]]:
        m: int = len(land)
        n: int = len(land[0])
        result=[]
        directions= [(1, 0),(0, 1)]
        for i in range(m):
            for j, val in enumerate(land[i]):
                if val == 1:
                    land[i][j] = 0
                    curr_level=[[i, j]]
                    next_level=[]
                    while curr_level:
                        for x,y in curr_level:
                            for d1, d2 in directions:
                                new_x = x + d1
                                new_y = y + d2
                                if (new_x <= m - 1 and new_y <= n - 1 and land[new_x][new_y] == 1):
                                    land[new_x][new_y] = 0
                                    next_level.append([new_x,new_y])
                        curr_level=next_level
                        next_level=[]
                    result.append([i,j,x,y])
        return result

    def findFarmlandRUN(self, land: list[list[int]]) -> list[list[int]]:
        m: int = len(land)
        n: int = len(land[0])
        result=[]
        for i in range(m):
            for j, val in enumerate(land[i]):
                if (val == 1 and (i == 0 or land[i-1][j] == 0)and (j == 0 or land[i][j-1] == 0)):
                    x,y=i,j
                    while y+1<n and land[i][y+1]==1:
                        y+=1
                    while x+1<m and land[x+1][y]==1:
                        x+=1
                    result.append([i,j,x,y])
        return result

    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        return self.findFarmlandRUN(land)


def run_tests() -> None:
    cases = [
        ("Diagonal groups", [[1,0,0],[0,1,1],[0,1,1]], [[0,0,0,0],[1,1,2,2]]),
        ("One square", [[1,1],[1,1]], [[0,0,1,1]]),
        ("No farmland", [[0]], []),
        ("Single hectare", [[1]], [[0,0,0,0]]),
        ("One row", [[0,1,1,0,1]], [[0,1,0,2],[0,4,0,4]]),
        ("One column", [[1],[1],[0],[1]], [[0,0,1,0],[3,0,3,0]]),
        ("Rectangles at edges", [[0,1,1,1,0],[0,1,1,1,0],[0,0,0,0,1],[1,1,0,0,1]], [[0,1,1,3],[2,4,3,4],[3,0,3,1]]),
        ("Diagonal singletons", [[1,0,1],[0,1,0],[1,0,1]], [[0,0,0,0],[0,2,0,2],[1,1,1,1],[2,0,2,0],[2,2,2,2]]),
    ]

    passed = 0
    for name, land, expected in cases:
        actual = Solution().findFarmland([row[:] for row in land])
        ok = actual is not None and sorted(actual) == sorted(expected)
        passed += int(ok)
        print(f"{'PASS' if ok else 'FAIL'}: {name}")
        print(f"  Input:    {land}")
        print(f"  Actual:   {actual}")
        print(f"  Expected: {expected}")

    print(f"\n{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
