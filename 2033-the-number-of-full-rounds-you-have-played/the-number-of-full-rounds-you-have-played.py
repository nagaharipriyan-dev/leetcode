class Solution:
    def numberOfRounds(self, loginTime: str, logoutTime: str) -> int:
        # Convert login time into minutes
        start = int(loginTime[:2]) * 60 + int(loginTime[3:])

        # Convert logout time into minutes
        end = int(logoutTime[:2]) * 60 + int(logoutTime[3:])

        # Handle midnight crossing
        if end < start:
            end += 1440

        # Round login UP
        start = (start + 14) // 15

        # Round logout DOWN
        end = end // 15

        return max(0, end - start)