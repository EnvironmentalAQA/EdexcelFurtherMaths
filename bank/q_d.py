"""Options 3D Decision Mathematics 1 and 4D Decision Mathematics 2.  Networks are given as tables of arcs."""
from gen.model import Q, P, T

QUESTIONS = [
    # ================================================================== D1: algorithms and graphs
    Q("D1-01", "d1-algorithms-graphs", title="Bubble sort and order", parts=[
        P(r"Use a bubble sort to arrange the list 23, 9, 17, 31, 4, 12 into ascending order. Show the list after each pass.", 3,
          [r"M1: First pass: 9, 17, 23, 4, 12, 31", r"A1: Passes 2 and 3: 9, 17, 4, 12, 23, 31 then 9, 4, 12, 17, 23, 31", r"A1: 4, 9, 12, 17, 23, 31, with a final pass with no swaps"], d=1),
        P(r"State the maximum number of comparisons needed to bubble sort a list of 6 items.", 1, [r"B1: $15$"], d=1),
        P(r"Bubble sort has quadratic order. A computer sorts 6 items in 0.03 seconds. Estimate the time to sort 60 items.", 3,
          [r"B1: Time $\propto n^2$", r"M1: $0.03 \times \left(\frac{60}{6}\right)^2$", r"A1: $3$ seconds"], d=2),
    ]),
    Q("D1-02", "d1-algorithms-graphs", title="Bin packing", parts=[
        P(r"Items of sizes 8, 7, 14, 9, 6, 9, 5, 15, 6, 7, 8 are to be packed into bins of size 20. Find a lower bound for the number of bins.", 2, [r"M1: $\frac{94}{20}$", r"A1: $5$"], d=1),
        P(r"Use the first-fit algorithm to pack the items.", 3,
          [r"M1: Items placed in the first bin with room, in the order given", r"A1: At least four bins correct", r"A1: 8, 7, 5 | 14, 6 | 9, 9 | 15 | 6, 7 | 8 (6 bins)"], d=2),
        P(r"Use the first-fit decreasing algorithm, and explain whether your packing is optimal.", 3,
          [r"M1: Sorts into decreasing order and applies first fit", r"A1: 15, 5 | 14, 6 | 9, 9 | 8, 8 | 7, 7, 6", r"B1: 5 bins equals the lower bound, so optimal"], d=2),
    ]),
    Q("D1-12", "d1-algorithms-graphs", title="Quick sort and binary search", parts=[
        P(r"Use a quick sort, choosing the middle item of each sublist as the pivot, to arrange 14, 27, 8, 19, 33, 5, 21 into ascending order.", 3,
          [r"M1: First pass with pivot 19: 14, 8, 5, 19, 27, 33, 21", r"A1: Second pass with pivots 8 and 33", r"A1: 5, 8, 14, 19, 21, 27, 33"], d=2),
        P(r"Use the binary search algorithm to locate 21 in your sorted list.", 2, [r"M1: Pivot $\left[\frac{1+7}{2}\right]=4$: 19, reject 1–4; then 27, reject 6–7", r"A1: Found at position 5"], d=2),
    ]),
    Q("D1-04", "d1-algorithms-graphs", title="Dijkstra's algorithm", parts=[
        P(r"The table gives the lengths, in km, of roads between seven places. Use Dijkstra's algorithm to find the shortest route from $S$ to $T$ and its length.", 4,
          [r"M1: Dijkstra applied with working values", r"A1: Final values $A$ 3, $B$ 2, $C$ 8, $D$ 10", r"A1: $T$ 13", r"A1: Route $SBACDT$"], d=2,
          figs=[T(["Road", "SA", "SB", "AB", "AC", "BC", "BD", "CD", "CT", "DT"], [["Length", "4", "2", "1", "5", "8", "10", "2", "6", "3"]])]),
        P(r"Road $AC$ is closed. Find the new shortest distance from $S$ to $T$", 1, [r"B1: $15$"], d=3),
    ]),
    Q("D1-10", "d1-algorithms-graphs", title="Graph theory", parts=[
        P(r"Explain why every graph has an even number of vertices of odd degree.", 1, [r"B1: The sum of the degrees is twice the number of arcs, so it is even"], d=2),
        P(r"State the number of arcs in the complete graph $K_5$, and whether $K_5$ is Eulerian.", 2, [r"B1: $10$", r"B1: Eulerian: every vertex has even degree 4"], d=1),
        P(r"State the number of arcs in a spanning tree of a graph with $n$ vertices.", 1, [r"B1: $n-1$"], d=1),
    ]),
    Q("D1-13", "d1-algorithms-graphs", title="Floyd's algorithm", parts=[
        P(r"The initial distance table for three vertices is shown. Perform the iteration of Floyd's algorithm through $B$, giving the updated distance and route tables.", 3,
          [r"M1: Compares $d(A, B)+d(B, C)$ with $d(A, C)$", r"A1: $d(A, C)=d(C, A)=6$", r"A1: Route entries $AC$ and $CA$ become $B$"], d=3,
          figs=[T(["", "A", "B", "C"], [["A", "–", "4", "9"], ["B", "4", "–", "2"], ["C", "9", "2", "–"]])]),
    ]),
    # ================================================================== D1: route inspection and TSP
    Q("D1-05", "d1-route", title="Route inspection", parts=[
        P(r"The table shows the lengths of roads in a network. A road inspector must travel along every road, starting and finishing at $A$. Find the length of the shortest inspection route, showing which roads are repeated.", 5,
          [r"M1: Identifies the odd vertices", r"A1: $B$ and $E$", r"M1: Shortest $B$ to $E$: $BDE=9$ (vs $BCE=13$)", r"A1: Repeat $BD$ and $DE$", r"A1: $51+9=60$"], d=2,
          figs=[T(["Road", "AB", "AC", "BC", "BD", "CD", "CE", "DE", "DF", "EF"], [["Length", "8", "5", "4", "6", "7", "9", "3", "5", "4"]])]),
        P(r"The inspector may now start and finish at any vertices. State the length of the shortest route and where it should start and finish.", 1, [r"B1: 51, starting at $B$ and finishing at $E$ (or vice versa)"], d=2),
    ]),
    Q("D1-03", "d1-route", title="Minimum spanning tree and the travelling salesperson", also=["d1-algorithms-graphs"], parts=[
        P(r"The table gives the distances between five towns. Use Prim's algorithm, starting at $A$, to find a minimum spanning tree, stating the order in which arcs are added and its weight.", 4,
          [r"M1: Prim's algorithm on the table", r"A1: $AC$, $CB$ first", r"A1: Then $AE$ (or $CD$), $ED$", r"B1: Weight 18"], d=2,
          figs=[T(["", "A", "B", "C", "D", "E"], [["A", "–", "7", "4", "9", "6"], ["B", "7", "–", "5", "8", "10"], ["C", "4", "5", "–", "6", "11"],
                                                  ["D", "9", "8", "6", "–", "3"], ["E", "6", "10", "11", "3", "–"]])]),
        P(r"Use the nearest neighbour algorithm starting at $A$ to find an upper bound for the travelling salesperson problem.", 2, [r"M1: $A C B D E A$", r"A1: $26$"], d=2),
        P(r"By deleting $A$, find a lower bound.", 2, [r"M1: Minimum spanning tree of $B$, $C$, $D$, $E$ (14) plus the two shortest arcs from $A$ (4 + 6)", r"A1: $24$"], d=3),
        P(r"Write down an interval in which the length of the optimal tour lies.", 1, [r"B1: $24 \leq$ optimal $\leq 26$"], d=2),
    ]),
    # ================================================================== D1: critical path analysis and linear programming
    Q("D1-06", "d1-cpa-lp", title="Critical path analysis", parts=[
        P(r"The table shows the activities in a project, their durations (hours) and immediate predecessors. Find the early and late times for each activity.", 4,
          [r"M1: Forward pass", r"A1: Early starts: $C$ 4, $D$ 4, $E$ 7, $F$ 7, $G$ 9, $H$ 14", r"M1: Backward pass", r"A1: Late starts: $A$ 0, $B$ 1, $C$ 4, $D$ 5, $E$ 8, $F$ 7, $G$ 10, $H$ 14"], d=2,
          figs=[T(["Activity", "A", "B", "C", "D", "E", "F", "G", "H"], [["Duration", "4", "6", "3", "5", "2", "7", "4", "3"], ["Preceded by", "–", "–", "A", "A", "B, C", "B, C", "D, E", "F, G"]])]),
        P(r"State the critical activities and the minimum completion time.", 2, [r"B1: $A$, $C$, $F$, $H$", r"B1: 17 hours"], d=2),
        P(r"Find the total float on activity $D$", 1, [r"B1: $10-4-5=1$"], d=2),
        P(r"Find a lower bound for the number of workers needed to finish the project in the minimum time.", 2, [r"M1: $\frac{34}{17}$", r"A1: 2"], d=2),
    ]),
    Q("D1-07", "d1-cpa-lp", title="Graphical linear programming", parts=[
        P(r"Maximise $P=3x+2y$ subject to $x+y \leq 10$, $x+3y \leq 21$, $2x+y \leq 16$, $x \geq 0$, $y \geq 0$. Draw the feasible region.", 3,
          [r"B1: Two lines correct", r"B1: Third line correct", r"B1: Feasible region identified"], d=1, draw=12),
        P(r"Use the vertex method to find the optimal solution.", 2, [r"M1: Evaluates $P$ at the vertices", r"A1: $P=26$ at $(6, 4)$"], d=2),
        P(r"The objective changes to $P=x+ky$. Find the range of values of $k$ for which $(6, 4)$ remains optimal.", 2,
          [r"M1: Gradient $-\frac{1}{k}$ between $-2$ and $-1$", r"A1: $\frac{1}{2} \leq k \leq 1$"], d=4),
    ]),
    Q("D1-08", "d1-cpa-lp", title="Formulating a linear programme", parts=[
        P(r"A workshop makes $x$ chairs and $y$ tables per week. A chair needs 2 hours of cutting and 1 hour of finishing; a table needs 3 hours of cutting and 3 hours of finishing. "
          r"There are 120 hours of cutting and 90 hours of finishing available, and at least twice as many chairs as tables must be made. The profit is £20 per chair and £45 per table. Formulate this as a linear programming problem.", 4,
          [r"B1: Maximise $P=20x+45y$", r"B1: $2x+3y \leq 120$", r"B1: $x+3y \leq 90$", r"B1: $x \geq 2y$, $x \geq 0$, $y \geq 0$"], d=2),
        P(r"Find the optimal vertex of the feasible region.", 2, [r"M1: Solves $x=2y$ with $2x+3y=120$", r"A1: $\left(34\frac{2}{7}, 17\frac{1}{7}\right)$"], d=3),
        P(r"Find the integer solution that maximises the profit, and the profit.", 2, [r"M1: Tests integer points near the vertex", r"A1: 34 chairs, 17 tables, £1445"], d=4),
    ]),
    Q("D1-09", "d1-cpa-lp", title="The simplex algorithm", parts=[
        P(r"Use the simplex algorithm to maximise $P=3x+4y$ subject to $x+2y \leq 8$, $3x+2y \leq 12$, $x \geq 0$, $y \geq 0$, using slack variables $s$ and $t$", 5,
          [r"B1: Correct initial tableau", r"M1: Pivots on the $y$ column, row 1 (ratio 4)", r"A1: Second tableau: $P$ row $-x+2s$, value 16", r"M1: Pivots on the $x$ column, row 2",
           r"A1: Final tableau with no negatives in the objective row"], d=3),
        P(r"State the optimal values of $x$, $y$ and $P$", 1, [r"B1: $x=2$, $y=3$, $P=18$"], d=2),
    ]),
    # ================================================================== D2: transportation and allocation
    Q("D2-01", "d2-transport-allocation", title="A transportation problem", parts=[
        P(r"Three warehouses supply three shops. The table gives the costs per unit (£), supplies and demands. Use the north-west corner method to find an initial solution, placing a zero in cell $BZ$ where needed, and find its cost.", 3,
          [r"B1: $AX$ 20, $AY$ 10, $BY$ 40, $CZ$ 30", r"B1: Zero in $BZ$ (5 occupied cells)", r"B1: £1180"], d=2,
          figs=[T(["", "X", "Y", "Z", "Supply"], [["A", "8", "6", "10", "30"], ["B", "9", "12", "13", "40"], ["C", "14", "9", "16", "30"], ["Demand", "20", "50", "30", ""]])]),
        P(r"Calculate the shadow costs and improvement indices, and state the entering cell.", 5,
          [r"M1: Shadow costs from occupied cells", r"A1: $R_A=0$, $R_B=6$, $R_C=9$; $K_X=8$, $K_Y=6$, $K_Z=7$", r"M1: Improvement indices $c_{ij}-R_i-K_j$",
           r"A1: $AZ$ 3, $BX$ −5, $CX$ −3, $CY$ −6", r"B1: $CY$ enters"], d=3),
        P(r"Use the stepping-stone method to find an improved solution and its cost.", 4,
          [r"M1: Loop $CY+$, $CZ-$, $BZ+$, $BY-$", r"A1: $\theta=30$", r"A1: $AX$ 20, $AY$ 10, $BY$ 10, $BZ$ 30, $CY$ 30", r"A1: £1000"], d=4),
    ]),
    Q("D2-02", "d2-transport-allocation", title="The Hungarian algorithm", parts=[
        P(r"Three workers $A$, $B$, $C$ are to be allocated to tasks $P$, $Q$, $R$. The times (minutes) are shown. Use the Hungarian algorithm to find an allocation that minimises the total time.", 7,
          [r"M1: Reduces rows", r"A1: $\begin{pmatrix}3 & 0 & 1 \\ 2 & 5 & 0 \\ 3 & 0 & 2\end{pmatrix}$", r"M1: Reduces columns and covers the zeros with 2 lines", r"M1: Augments by 1",
           r"A1: $\begin{pmatrix}0 & 0 & 0 \\ 0 & 6 & 0 \\ 0 & 0 & 1\end{pmatrix}$", r"A1: e.g. $A$–$R$, $B$–$P$, $C$–$Q$", r"A1: 19 minutes"], d=3,
          figs=[T(["", "P", "Q", "R"], [["A", "10", "7", "8"], ["B", "6", "9", "4"], ["C", "8", "5", "7"]])]),
    ]),
    Q("D2-09", "d2-transport-allocation", title="Maximising with the Hungarian algorithm", parts=[
        P(r"The table shows the profit (£00s) when each of $P$, $Q$, $R$ does each job $X$, $Y$, $Z$. Find the allocation that maximises total profit.", 5,
          [r"M1: Subtracts every entry from 9 (the largest)", r"M1: Applies the Hungarian algorithm", r"A1: Reduced matrix with a complete set of independent zeros",
           r"A1: $P$–$X$, $Q$–$Y$, $R$–$Z$", r"A1: 25 (£2500)"], d=3,
          figs=[T(["", "X", "Y", "Z"], [["P", "9", "6", "7"], ["Q", "5", "8", "6"], ["R", "7", "9", "8"]])]),
    ]),
    Q("D2-08", "d2-transport-allocation", title="Transportation as a linear programme", parts=[
        P(r"For the transportation problem with supplies $A$ 30, $B$ 40, $C$ 30, demands $X$ 20, $Y$ 50, $Z$ 30 and the costs in the table, formulate a linear programme, defining your variables.", 4,
          [r"B1: $x_{ij}$ = number of units from $i$ to $j$, $x_{ij} \geq 0$", r"B1: Minimise $C=8x_{AX}+6x_{AY}+10x_{AZ}+9x_{BX}+\ldots+16x_{CZ}$",
           r"B1: Supply constraints, e.g. $x_{AX}+x_{AY}+x_{AZ} \leq 30$", r"B1: Demand constraints, e.g. $x_{AX}+x_{BX}+x_{CX} \geq 20$"], d=2,
          figs=[T(["", "X", "Y", "Z"], [["A", "8", "6", "10"], ["B", "9", "12", "13"], ["C", "14", "9", "16"]])]),
    ]),
    # ================================================================== D2: flows
    Q("D2-03", "d2-flows", title="Maximum flow and minimum cut", parts=[
        P(r"The table gives the capacities of the arcs of a directed network from source $S$ to sink $T$. Find the value of the cut that separates $S$ from all other vertices.", 1, [r"B1: $18$"], d=1,
          figs=[T(["Arc", "SA", "SB", "AB", "AC", "BD", "CT", "DC", "DT"], [["Capacity", "10", "8", "4", "6", "9", "8", "3", "7"]])]),
        P(r"Use flow augmentation to find a maximum flow.", 3, [r"M1: Flow-augmenting routes, e.g. $SACT$ 6, $SBDT$ 7, $SABDCT$ 2", r"A1: Consistent flow on every arc", r"A1: Value 15"], d=3),
        P(r"Prove that your flow is maximal.", 2, [r"M1: Cut through $AC$ and $BD$", r"A1: Value $6+9=15$; max flow = min cut"], d=3),
    ]),
    Q("D2-04", "d2-flows", title="Supersources and cuts", parts=[
        P(r"A network has two sources, $S_1$ producing 20 units and $S_2$ producing 15 units. Explain how a supersource is used.", 2,
          [r"B1: Add a supersource $S$ joined to $S_1$ and $S_2$", r"B1: Capacities 20 and 15 on the new arcs"], d=1),
        P(r"A cut crosses two arcs from the source side to the sink side, with upper capacities 8 and 5, and one arc from the sink side to the source side with lower capacity 2. Find the value of the cut.", 2,
          [r"M1: Upper capacities forwards minus lower capacities backwards", r"A1: $11$"], d=3),
    ]),
    Q("D2-17", "d2-flows", title="Values of cuts", parts=[
        P(r"For the network with arc capacities $SA$ 10, $SB$ 8, $AB$ 4, $AC$ 6, $BD$ 9, $CT$ 8, $DC$ 3, $DT$ 7, find the value of the cut separating $\{S, A\}$ from $\{B, C, D, T\}$ "
          r"and of the cut separating $\{S, A, B, C\}$ from $\{D, T\}$", 3,
          [r"M1: Counts only arcs from the source side to the sink side", r"A1: $8+4+6=18$", r"A1: $9+8=17$ ($DC$ is not counted)"], d=2),
    ]),
    # ================================================================== D2: games, dynamic programming, decisions
    Q("D2-15", "d2-games-dp", title="A game as a linear programme", parts=[
        P(r"After dominance, $A$'s pay-off matrix is $\begin{pmatrix}3 & -1 & 2 \\ -2 & 4 & 1\end{pmatrix}$. Formulate the problem of finding $A$'s optimal strategy as a linear programme, "
          r"defining your variables.", 4,
          [r"B1: Adds 3 to every entry to make them positive: $\begin{pmatrix}6 & 2 & 5 \\ 1 & 7 & 4\end{pmatrix}$", r"B1: $p_1$, $p_2$ the probabilities; maximise $V$ (value of the new game)",
           r"B1: $6p_1+p_2 \geq V$, $2p_1+7p_2 \geq V$, $5p_1+4p_2 \geq V$", r"B1: $p_1+p_2 \leq 1$, $p_1, p_2 \geq 0$"], d=3),
    ]),
    Q("D2-05", "d2-games-dp", title="A mixed-strategy game", parts=[
        P(r"The pay-off matrix for player $A$ in a zero-sum game is shown. Use dominance to reduce the matrix.", 1, [r"B1: $A_3$ is dominated by $A_1$"], d=2,
          figs=[T(["", "B1", "B2", "B3"], [["A1", "3", "−1", "2"], ["A2", "−2", "4", "1"], ["A3", "2", "−2", "1"]])]),
        P(r"Find the play-safe strategies and show that there is no stable solution.", 3, [r"M1: Row minima and column maxima", r"A1: $A$ plays $A_1$ (−1); $B$ plays $B_3$ (2)", r"B1: $-1 \neq 2$, so not stable"], d=2),
        P(r"Find the optimal mixed strategy for $A$ and the value of the game.", 5,
          [r"M1: Expected pay-offs with probability $p$ for $A_1$: $5p-2$, $4-5p$, $1+p$", r"A1: All three correct", r"M1: Graph or solves the intersection on the lower envelope",
           r"A1: $p=0.6$: $A_1$ with probability 0.6, $A_2$ with 0.4", r"A1: Value 1"], d=4),
    ]),
    Q("D2-07", "d2-games-dp", title="A stable game", parts=[
        P(r"Show that the game with pay-off matrix for $A$ shown has a stable solution, and state the value of the game.", 4,
          [r"M1: Row minima 2, 3, 0 and column maxima 6, 3, 5", r"A1: Maximin 3 ($A_2$)", r"A1: Minimax 3 ($B_2$)", r"B1: Equal, so stable; value 3"], d=2,
          figs=[T(["", "B1", "B2", "B3"], [["A1", "4", "2", "5"], ["A2", "6", "3", "4"], ["A3", "1", "0", "2"]])]),
    ]),
    Q("D2-14", "d2-games-dp", title="Mixed strategy for the column player", parts=[
        P(r"In the game shown (pay-offs to $A$), $B$ plays $B_1$ with probability $q$. Show there is no stable solution, then find $B$'s optimal strategy and the value of the game.", 6,
          [r"B1: Maximin 1, minimax 3: not stable", r"M1: Expected pay-offs to $A$: $5q-1$, $3-5q$, $1$", r"A1: All three correct", r"M1: Minimises the upper envelope",
           r"A1: $q=0.4$", r"A1: Value 1"], d=4,
          figs=[T(["", "B1", "B2"], [["A1", "4", "−1"], ["A2", "−2", "3"], ["A3", "1", "1"]])]),
    ]),
    Q("D2-06", "d2-games-dp", title="Dynamic programming", parts=[
        P(r"The table shows the arcs of a staged network from $S$ to $T$. Use dynamic programming, working backwards from $T$, to find the shortest route and its length.", 4,
          [r"M1: Stage, state, action and value table", r"A1: $C$ 7, $D$ 4", r"A1: $A$ 10, $B$ 7", r"A1: Route $SBDT$, length 12"], d=3,
          figs=[T(["Arc", "SA", "SB", "AC", "AD", "BC", "BD", "CT", "DT"], [["Length", "3", "5", "4", "6", "2", "3", "7", "4"]])]),
        P(r"The numbers now represent the maximum load each road can carry. Find the maximin route.", 2, [r"M1: Maximin values: $A$ 4, $B$ 3", r"A1: Value 3, e.g. route $SADT$"], d=4),
    ]),
    Q("D2-16", "d2-games-dp", title="A decision tree", parts=[
        P(r"A company can launch a product (60% chance of a £50k profit, otherwise a £20k loss) or not launch (£0). Find the EMV of launching.", 2, [r"M1: $0.6(50)-0.4(20)$", r"A1: £22k"], d=1),
        P(r"A survey costing £4k predicts 'good' with probability 0.5. After 'good' the chance of success is 0.9; after 'bad' it is 0.3. Find the EMV of each launch decision after the survey.", 2,
          [r"M1: $0.9(50)-0.1(20)$ and $0.3(50)-0.7(20)$", r"A1: £43k and £1k (launch in both cases)"], d=3),
        P(r"Find the EMV of commissioning the survey and state the best course of action.", 3, [r"M1: $0.5(43)+0.5(1)-4$", r"A1: £18k", r"A1: Do not survey; launch (£22k)"], d=3),
    ]),
]
