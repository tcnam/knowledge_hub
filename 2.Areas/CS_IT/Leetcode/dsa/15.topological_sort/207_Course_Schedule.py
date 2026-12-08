import typing as T
from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: T.List[T.List[int]]) -> bool:
        return self.bfs_method(numCourses, prerequisites)
    
    def bfs_method(self, numCourses: int, prerequisites: T.List[T.List[int]]) -> bool:
        in_degree: T.List[int] = numCourses * [0]
        adj_matrix: T.List[T.List[int]] = [
            [] for _ in range(0, numCourses, 1)
        ]
        for dep in prerequisites:
            up_node: int = dep[1]
            down_node: int = dep[0]

            adj_matrix[up_node].append(down_node)
            in_degree[down_node] += 1
        
        queue: deque = deque()
        for i in range(0, len(in_degree), 1):
            if in_degree[i] == 0:
                queue.append(i)
        
        result: int = 0
        while queue:
            cur_node: int = queue.popleft()
            result += 1
            for down_node in adj_matrix[cur_node]:
                in_degree[down_node] -= 1
                if in_degree[down_node] == 0:
                    queue.append(down_node)

        return result == numCourses
    
