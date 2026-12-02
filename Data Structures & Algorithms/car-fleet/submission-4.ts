class Solution {
    /**
     * @param {number} target
     * @param {number[]} position
     * @param {number[]} speed
     * @return {number}
     */
    carFleet(target: number, position: number[], speed: number[]): number {
        let fleets = 0; 
        let lastFleetTime = 0; 
        const carSortedByPosition = position.map((pos, index) => ({
            position: pos, 
            speed: speed[index]
        }))
        carSortedByPosition.sort((a,b) => b.position - a.position)
        for(const cars of carSortedByPosition){
            const time =  (target - cars.position) / cars.speed
            if(time > lastFleetTime ){
                lastFleetTime = time
                fleets++
            }
        }
        return fleets
    }
}
