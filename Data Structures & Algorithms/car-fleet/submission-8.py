class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        combined = list(zip(position, speed))
        combined.sort(reverse=True)
        # print(combined)

        stackFleet = []
        # combined = [(pos, speed), (pos, speed)]
        for val in combined: 
            time = (target - val[0]) / val[1]
            if len(stackFleet) > 0 and time > stackFleet[-1]: 
                stackFleet.append(time)
                continue
            elif len(stackFleet) == 0: 
                stackFleet.append(time)

        # print(stackFleet)
        return len(stackFleet)