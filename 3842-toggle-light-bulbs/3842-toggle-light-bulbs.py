class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mp = {}
        ans = []

        for bulb in bulbs:
            mp[bulb] = mp.get(bulb,0) + 1

        for key,value in mp.items():
            if value % 2 != 0:
                ans.append(key)

        return sorted(ans)




        
        