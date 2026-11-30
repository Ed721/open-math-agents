# Wedge discharging at a maximum free pivot

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Assume G is K4-free, n=67..71, and beta(G)<=13. All degrees are at most 13 because open neighborhoods are free. Fix any degree-13 vertex v. Let S=N(v), and let X be the n-14 outsiders other than v. Let c(x) count contacts to S, double-counting ambient bare contacts, and let delta=26+sum_X c(x)-4|X|. Then delta>=3. A stronger lower bound when all 13 private representatives exist is delta>=n−62.

The baseline pivot classifications and the proof that a cost-2 or unique cost-3 pivot is exclusive are as in PivotEquality.md and PivotSlackOne.md. An ordinary pivot s has a private representative p_s, whose only edge to S is the bare spoke to s. Let q count the missing ordinary pivots, and E=sum_{c(x)>4}(c(x)−4). Each ordinary pivot receives two deficit units, every other pivot receives at most one, so delta>=q+E.

## Pair and wedge capacities

A no-pivot cost-4 outsider has at least one two-anchor cover; removing a cover from S permits adding it. Pure outsiders have only two contacts, both bare, so one cover. The one-bare-plus-two-nonbare profile has two covers. The four-nonbare profile has a trace of 2K2, P4 or C4, hence four, three or two covers. Thus M such outsiders, of which z are pure, require at least 2M−z cover assignments.

If a pair contains at least one ordinary anchor, at most one outsider can use that pair, via the duplicate-pair/K4 argument. If a pair has no ordinary anchor, at most two outsiders can use it: three would be addable after removing the pair. Indeed two such outsiders always remain mutually compatible. Their mutual edge, if any, is nonbare via a removed anchor. A bare spoke into that pair would forbid their adjacency; otherwise a shared retained neighbor belongs to a nonisolated four-nonbare trace and must see some removed anchor by the cover property, giving K4. Three such outsiders cannot span a triangle as all see the same removed anchor.

Cover pairs whose representatives include an ordinary clone map to bare edges between representatives. When the other representative is a unique cost-3 pivot, this is the argument of PivotSlackOne.md. A shared cost-2 pivot has two contacts, both to its adjacent pivot pair; it also works as a representative on either anchor. Its only possibly retained contact is adjacent to the removed pivot, so a triangle with a common retained neighbor and the outsider would force K4. Abstractly duplicate this one representative as two independent twins when bounding degrees or the bare-edge total of the graph of representatives.

Form P from pure two-bare outsiders whose endpoints have distinct usable representatives and whose pair is mapped to a bare edge. Any wedge s-u-t in P forces at least one crossing bare edge p_s x_{ut} or p_t x_{su}. Otherwise remove {s,u,t} and add both pure outsiders and both endpoint representatives. The outsiders are nonadjacent because their common u-spokes are bare. Endpoint representatives are nonadjacent because both have bare edges to the center representative. Each representative cannot see its own incident outsider via the bare shared anchor. Pure outsiders have no retained contacts, so even special representatives create no triangle with the retained S. Therefore all four could be added if both crossing edges are absent or nonbare. A representative-to-outsider crossing can be used by at most one wedge, since if both endpoints of that outsider were neighbors of the representative's anchor in P, then P would have a triangle. Representative capacity is at most 12 minus its degree in the graph of pairs already known to be bare, as it uses at least one edge to S.

In particular on r distinct representatives the pure graph has
  sum binom(d_P,2)+2e(P)<=12r.
Jensen gives e(P)<= floor((sqrt(97)−1)r/4), at most 28 if r≤13. This remains at most 29 with one physically shared pair of representatives and r=13, where we omit at most 11 wedges with both shared labels as endpoints. Capacities are counted separately in the abstract duplicates: each actual edge to an outsider serves at most one wedge per abstract representative.

If q=0, no outsider other than ordinary clones has any pivot. Mantel bounds all cover assignments by 42, while at most 28 pure outsiders exist, giving M≤35. Hence at least (n−27)−35=n−62 other outsiders have excess at least one. This rules out delta<=2.

## Small slack

If q=1 and there is a cost-3 representative at the missing anchor, all 13 representative labels can be used in both the pair bound and the wedge bound. M≤35. But if delta<=2, at most one outsider has excess and (n−27)−1≥39 must be cost four, impossible. If no cost-3 representative exists, missing pivot deficit is zero. Thus delta=2 is the sole case left, and every outsider other than the 12 ordinary clones has cost four.

If q=2 and delta<=2, E=0, and both missing pivots have load one. There are two distinct unique cost-3 representatives, one shared cost-2 representative, or two shared cost-3 outsiders using both missing pivots. The last is impossible because they must be adjacent and their two common pivots form an edge, giving K4. In the distinct case, pairs touching an ordinary anchor account for at most 42 cover assignments and 28 pure outsiders; the sole remaining pair adds at most two assignments and two pure outsiders. Thus M≤37, but M=n−27≥40. In the shared case the two special anchors are adjacent so their pair is never pure. Use the doubled abstract representative as above, giving at most 42 ordinary-touching assignments and 29 pure outsiders. The special pair adds at most two assignments. Hence M≤36, but M=n−26≥41.

## Last missing-ordinary-pivot case

There are 12 ordinary anchors U and one missing anchor a. At most p<=2 of the cost-four outsiders have any pivot, in which case their pivot is a. Write M=n−26−p, total no-pivot cost-four outsiders. Let e be the number of pure two-bare outsiders attached to two members of U and r the number with one anchor a. Let B be the actual ambient bare graph on the 12 ordinary clones, with b<=36 edges. Write h=deg_{G[S]}(a).

No-pivot cover assignments involving a are injective into 12 possible pairs. The r pure outsiders use one each, and every other such outsider uses at most two choices containing a by the trace classification. Outside S∪{v}, a has at most 12−h neighbors, of which the p pivot outsiders do not count toward M. Thus these crossing cover assignments number at most min(12,24−2h−r−2p). Consequently
  b>=2M−e−r−min(12,24−2h−r−2p).

For each pair of pure cross cells x_{au},x_{av}, if p_u p_v is not bare, remove {a,u,v} and try to add x_{au},x_{av},p_u,p_v. The cells are nonadjacent via bare spokes to a. Each cell avoids its own clone, and no four-added triangle can occur. Thus one cross bare incidence is necessary. Each is distinct and none was charged in the preceding internal wedge count. Among the r involved clones there are at most min(b,floor(r²/4)) bare edges, so
  W_min(12,e)+2b+binom(r,2)−min(b,floor(r²/4))<=144,
where W_min is the sum of binomial degrees of the balanced degree sequence with sum 2e, a lower bound on internal pure wedges. Use e≤b≤36 and 0≤r≤12−h−p.

There is a direct certificate with no enumeration. For integer degree d, binom(d,2)>=3d−6. Summing gives W_min(12,e)>=6e−72. Also binom(r,2)−floor(r²/4)>=3r−12, directly for even and odd r. The wedge capacity then implies 6e+2b+3r<=228. The cover bound implies both e+b+r>=2n−64−2p and e+b>=2n−76+2h. Therefore
  6e+2b+3r = 3(e+b+r)+3(e+b)−4b
              >= 12n−564−6p+6h
              >= 228+12(n−67)+6h.
The last inequality uses p<=2 and b<=36. Equality requires n=67, p=2 and h=0, and the co-pivot adjacency argument below excludes it.

The integer check /tmp/ed151-h14-wedges-check.py leaves only (n,p,h,e,r,b)=(67,2,0,22,8,36). But p=2 means the two outsiders sharing the pivot a must be adjacent, so both a-spokes are nonbare. A nonbare pivot necessarily has an edge from a to another S-neighbor of its outsider, since otherwise removing a cannot eliminate any constraint. Thus h≥1, excluding the last tuple.

## A global consequence

If G is 13-regular and has a spanning edge-minimal Folkman core, all bare degrees are at most five, and the graph has at least 4n triangles by the core's triangle-to-edge bound and minimum degree eight. Sum the pivot cost upper identity over all degree-13 vertices, giving 156n+12 sum b_v−6T≤192n. On the other hand delta≥3 gives a lower bound (4n−79)n, a contradiction for all n≥68. A 13-regular graph cannot have odd order, so n=67 is also excluded. This removes the uniform-bare-degree assumption in the 13-regular, spanning-core case. More generally a core of size m gives m/n≤(391−4n)/120 at these orders. A truly unrestricted H14 contradiction still requires treating nonregular graphs and cores with exterior vertices.

## Stronger conditional slack bounds

The same certificate in the q=1 case with no low-cost representative extends beyond small slack. If k is the number of outsiders of cost above four, replace M by n−26−p−k. Both linear cover bounds lose 2k. Then k≥n−67+(h+2−p)/2. When p≤1 the additive term is at least one half, and p=2 forces h≥1. Thus delta=2+E≥n−64. If q=1 has a unique cost-3 representative, the earlier M≤35 proof gives delta≥n−61.

The certificate also excludes delta=3 with q=2 when the only additional low-cost outsider is a unique-pivot cost-3 representative. Apply the same count to the 12 physical representatives, one of which is the unique cost-3 pivot representative. Covers entirely among them still include an ordinary anchor and map to bare edges. Let a be the sole anchor without a representative. The cross cover cap is now 13 instead of 12, because only the pair containing both nonordinary anchors can be used twice. A pure outsider on that pair is unique: otherwise the two pure outsiders and the cost-3 representative would all extend the free set after removing the two anchors. The row argument remains valid with the one cost-3 representative, because pure outsiders and ordinary clones have no retained contacts. The linear certificate loses just 3 from its lower bound 228+12(n−67)+6h+6(2−p). Thus n≥68 is impossible, and n=67 still forces p=2 and h=0, which are incompatible. A shared two-pivot cost-3 outsider is a different case because its isolated retained contact can invalidate the bare-edge map for some cover pairs.
