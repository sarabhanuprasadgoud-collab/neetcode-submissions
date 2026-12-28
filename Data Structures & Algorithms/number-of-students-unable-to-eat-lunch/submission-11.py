class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        result, count = len(students), Counter(students)
        for sandwich in sandwiches:
            if count[sandwich] > 0:
                result = result - 1
                count[sandwich] -= 1
            else:
                return result
        return result