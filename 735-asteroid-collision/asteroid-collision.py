class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        
        stack = []

        for asteroid in asteroids:
            
            destroyed = False

            while asteroid < 0 and stack and stack[-1] > 0:
                
                if -asteroid > stack[-1]:
                    stack.pop()
                
                elif -asteroid == stack[-1]:
                    stack.pop()
                    destroyed = True
                    break

                else:
                    destroyed = True
                    break
            
            if not destroyed:
                stack.append(asteroid)

        return stack

                    