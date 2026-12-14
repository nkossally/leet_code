class Solution:
    def checkValidString(self, s: str) -> bool:
        count = 0
        stars = 0
        open_indices = []
        star_indices = []

        for i, char in enumerate(s):
            if char== "(":
                open_indices.append(i)
            elif char == ")":
                if open_indices:
                    open_indices.pop()
                elif star_indices:
                    star_indices.pop()
                else:
                    return False
            elif char == "*":
                star_indices.append(i)
        
        while open_indices:
            if not star_indices or star_indices[-1] < open_indices[-1]:
                return False
            open_indices.pop()
            star_indices.pop()

        return True