class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        n, q = len(students), deque(students)
        res = n
        for sandwich in sandwiches:
            cnt = 0
            while cnt < n and q[0] != sandwich:
                cur = q.popleft()
                q.append(cur)
                cnt = cnt + 1
            
            if q[0] == sandwich:
                q.popleft()
                res = res - 1
            else:
                break
        return res