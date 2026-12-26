# Heaps

In this lab, we will build a max heap and use it to implement the [apportionment algorithm](https://www.census.gov/topics/public-sector/congressional-apportionment/about/computing.html) used to distribute seats in the U.S. House of Representatives. 


## Part 1: Build the binary heap

The lab repository comes with a template file in `heap.py`, which contains a `Heap` and `HeapItem` class. A few helper methods in `Heap` are are already implemented for you, and internally rely on your completion of the two methods below.

### Implement `percolate_up(index)`

Inserting an element into the heap starts by appending it to the end of the array. Since this might violate the heap-ordering property (where a parent must always have priority greater than or equal to its children), we percolate the new element up until the heap-ordering property is restored.

- The element starts at the end of the array. 
- Compare the item at `index` to its parent, and if the item's priority is greater, swap them.
- Repeat this process until it either reaches the root or is no longer greater than its parent.

### Implement `percolate_down(index)`

Removal from a heap always occurs at the root. We replace the root with the last element in the heap and percolate that element down until it no longer violates the heap ordering property.


- If `left_index` is past the end of the array then the node has no children,
  so stop.
- Otherwise, compare a node to both its children and swap with the 
  larger child. 
- Start by assuming the left child is larger. If `right_index` is within bounds and the right child has greater priority, use the right child instead.
- If the larger child's priority is greater than the current item's, swap them, set `index` to the child's index, and repeat. Otherwise, stop.
- A node can never have a right child without a left child, since the heap is a complete tree. 


## Part 2: Calculate apportionment

Apportionment is the term for distributing members of the US House of Representatives according to each state's population. In this part, we will implement the algorithm used to compute apportionment and explore how the algorithm and data can affect the results. The current algorithm has been in use since 1941 and is known as the [Huntington-Hill method](https://en.wikipedia.org/wiki/Huntington–Hill_method), but it's not the only way to assign seats. Both the apportionment methodology and decisions about which populations to count at all have been used to shape political power, from the Three-Fifths Compromise's undercounting of enslaved people to the exclusion of Native Americans from early censuses. 

Apportionment is computed by assigning Representative seats to a state, one at 
a time, always giving the next seat to whichever state has the highest "priority". A state's priority for its next seat is based on both its population and how many seats it currently has, using the formula:

```math
priority = \frac{state\ population} {\sqrt{new\ seat\ count * (new\ seat\ count - 1)}}
```


Every state intially starts with 1 guaranteed seat, so there is no possibility of dividing by zero. For each remaining seat, we select the state with the highest priority, assign a representative, and adjust that state's priority for the next representative according to the formula. Note that the numerator never changes, only the denominator increases with each additional seat. Therefore, large states will initially win many seats in a row until  its priority eventually drops below that of other states, which then get their turn.

### Implement `load_data()`

- Review `census-population-2020.csv` to understand the data and its fields. Notice that there are entries for the District of Columbia and Puerto Rico, with a `STATENUM` field of `X`.
- In `apportionment.py`, implement `load_data()` to read data from the given 
  CSV file, *excluding* District of Columbia and Puerto Rico, since they 
  have no official representatives.


### Implement the apportionment algorithm

Complete the `run_huntington_hill()` method in the template to calculate 
apportionment for each state using the Huntington-Hill algorithm. 

- Every state starts with 1 seat.
- For each state, calculate its priority according to the Huntington-Hill algorithm and insert it into your heap. 
- There are a limited number of seats available, specified by the 
  `total_seats` parameter. Since every state already has 1 seat, you need to 
  assign each of the remaining seats. For each remaining seat:
    - `remove()` the highest-priority state off the heap. 
    - Increment its seat count by 1.
    - Recalculate the priority for its next seat.
    - `insert()` the state back into the heap with the new priority.
- Once every seat has been assigned, print a list of all states and their number of representative seats, in order of most seats to least.


### Example output

```
California: 52
Texas: 38
Florida: 28
New York: 26
Pennsylvania: 17
Illinois: 17
Ohio: 15
North Carolina: 14
Georgia: 14
Michigan: 13
New Jersey: 12
Virginia: 11
Washington: 10
Tennessee: 9
Arizona: 9
Massachusetts: 9
Indiana: 9
Minnesota: 8
Maryland: 8
Missouri: 8
Wisconsin: 8
Colorado: 8
Alabama: 7
South Carolina: 7
Oregon: 6
Louisiana: 6
Kentucky: 6
Connecticut: 5
Oklahoma: 5
Utah: 4
Arkansas: 4
Mississippi: 4
Kansas: 4
Iowa: 4
Nevada: 4
Nebraska: 3
New Mexico: 3
Montana: 2
West Virginia: 2
New Hampshire: 2
Maine: 2
Idaho: 2
Hawaii: 2
Rhode Island: 2
Delaware: 1
North Dakota: 1
South Dakota: 1
Alaska: 1
Wyoming: 1
Vermont: 1
Total seats: 435
```

## Part 3: Explore the results

- Update `main()` to load data from `census-population-2010.csv` and run the apportionment algorithm against it to get each state's apportionment under 2010 population figures.
- Compare the 2010 and 2020 results for each state. Which states gained representatives? Which lost them?
- Update `load_data()` to *include* Puerto Rico and Washington D.C. in the apportionment, even though none currently have voting representation in the House of Representatives. 
- How would representation change if they were apportioned using the same method as the states?


## Reflection

- Compare `percolate_up()` and `percolate_down()` to the tree operations from Lab 6 and Lab 7. A heap is tree-shaped, but stored as an array rather than with node objects and pointers. What does that change about how you move between a node and its parent or children?
- How would you describe the runtime complexity of your apportionment algorithm, if $N$ is the number of representatives, and $k$ is the number of states?
- Every state's priority formula only depends on its own population and seat count, not on any other state's. Is a heap the best choice here, or would another data structure work as well?


### Acknowledgements

Census data comes from the [United States Census Bureau](https://www.census.gov/data/datasets.html).
