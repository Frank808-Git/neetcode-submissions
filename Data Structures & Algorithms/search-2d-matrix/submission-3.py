class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        s = 0
        t = len(matrix) - 1

        while (s <= t):
            mid = (s + t) // 2
            inner = matrix[mid]
            m = len(inner) - 1

            if (target >= inner[0]) and (target <= inner[m]):
                ss = 0
                st = m
                while (ss <= st):
                    smid = (ss + st) // 2
                    if (target == inner[smid]):
                        return True
                    elif (target > inner[smid]):
                        ss = smid + 1
                    else:
                        st = smid - 1
                return False

            elif target > inner[m]:
                s = mid + 1

            else:
                t = mid - 1            
        return False