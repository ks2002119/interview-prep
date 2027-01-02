"""Generate the browser question bank. Each row has three examples and five checks."""
import json
import re
import textwrap
from pathlib import Path
from html import unescape

root = Path(__file__).parent
plan = (root.parent/'dsa/pages/study-plan.html').read_text()
titles = {int(n): unescape(t) for n,t in re.findall(r'(\d+)\. <a href="https://leetcode.com/problems/[^>]+>([^<]+)',plan)}
topics = {}
for row in re.findall(r'<tr>(.*?)</tr>',plan,re.S):
    names = re.findall(r'<td><a href="#[^"]+">([^<]+)</a>',row)
    if names:
        for number in re.findall(r'(\d+)\. <a href="https://leetcode.com/',row):
            topics[int(number)] = unescape(names[0])
bank = []

def add(number, signature, prompt, cases, body, limits=""):
    method, *args = signature.split()
    params = ', '.join(['self'] + args)
    header = f'class Solution:\n    def {method}({params}):\n'
    solution = header + textwrap.indent(textwrap.dedent(body).strip(), '        ')
    if not limits:
        limits = 'Inputs fit in memory. Return the requested value without reading stdin.'
    bank.append(dict(id=number,title=titles[number],method=method,params=args,
                     starter=header+'        pass',solution=solution,minutes=30,
                     prompt=prompt,limits=limits,inputs=cases))

def single(values):
    return [[x] for x in values]

pairs = [([2,7,11,15],9),([-3,0,4],1),([3,3],6),([0,1],1),([-7,-2,4,9],-9),([1,3,5,9],14),([0,0],0),([-5,2,8,12],7)]
add(167,'twoSum numbers target','In a sorted array, return the two distinct 1-based indices whose values sum to target, smaller index first. Use constant extra space.',pairs,'''
left, right = 0, len(numbers)-1
while left < right:
    total = numbers[left]+numbers[right]
    if total == target:
        return [left+1,right+1]
    if total < target:
        left += 1
    else:
        right -= 1
''','At least two integers, exactly one pair. Aim for linear time.')
add(1,'twoSum nums target','Return two different zero-based indices whose values add to target, in either order.',[(a[::-1],b) for a,b in pairs],'''
seen = {}
for i, x in enumerate(nums):
    if target-x in seen:
        return [seen[target-x],i]
    seen[x] = i
''','Unsorted integers with exactly one valid pair.')
add(15,'threeSum nums','Return all distinct triples of values at different positions summing to zero. Order is free.',single([[-1,0,1,2,-1,-4],[0,0,0],[1,2,3],[0]*5,[-2,0,1,1,2],[-1]*4,[-4,2,2],list(range(-9,10))]),'''
nums.sort()
result = set()
for i,x in enumerate(nums):
    seen = set()
    for y in nums[i+1:]:
        if -x-y in seen:
            result.add((x,-x-y,y))
        seen.add(y)
return list(result)
''','At least three integers. Target quadratic time.')
heights = [[1,8,6,2,5,4,8,3,7],[1,1],[3,0,3],[0,0],[9,7,5,3],[1,2,3,4],[2,2,2,2],[0,8,1,6,9,0]]
add(11,'maxArea height','Choose two vertical walls at their array indices. Return the largest width times the shorter height.',single(heights),'''
i,j,best = 0,len(height)-1,0
while i<j:
    best = max(best,(j-i)*min(height[i],height[j]))
    if height[i]<height[j]:
        i += 1
    else:
        j -= 1
return best
''','At least two nonnegative heights. Aim for O(n).')
add(3,'lengthOfLongestSubstring s','Return the length of the longest contiguous substring with no repeated character.',single(['abcabcbb','bbbbb','pwwkew','','abba','a b!a','dvdf','abc'*5000]),'''
left = best = 0
last = {}
for i,c in enumerate(s):
    left = max(left,last.get(c,-1)+1)
    last[c] = i
    best = max(best,i-left+1)
return best
''','Letters, numbers, symbols and spaces. The string can be empty.')
add(424,'characterReplacement s k','Return the longest contiguous length that can become one repeated letter after at most k character replacements.',[('ABAB',2),('AABABBA',1),('ABC',0),('A',0),('ABCDE',5),('BAAAB',1),('ABBBCC',2),('ABACADAE',3)],'''
from collections import Counter
counts = Counter()
left = best = 0
for i,c in enumerate(s):
    counts[c] += 1
    while i-left+1-max(counts.values()) > k:
        counts[s[left]] -= 1
        left += 1
    best = max(best,i-left+1)
return best
''','Uppercase English letters. 0 ≤ k ≤ len(s).')
add(76,'minWindow s t','Return the shortest contiguous substring of s containing every character of t with its required multiplicity. Return an empty string if impossible.',[('ADOBECODEBANC','ABC'),('a','a'),('a','aa'),('AAABBC','AABC'),('ab','A'),('xyzz','zz'),('bba','ab'),('aaflslflsldkalskaaa','aaa')],'''
from collections import Counter
need = Counter(t)
left,missing,best = 0,len(t),''
for i,c in enumerate(s):
    missing -= need[c] > 0
    need[c] -= 1
    while not missing:
        if not best or i-left+1<len(best):
            best = s[left:i+1]
        need[s[left]] += 1
        missing += need[s[left]] > 0
        left += 1
return best
''','Nonempty case-sensitive strings. The minimum answer is unique.')
add(560,'subarraySum nums k','Count nonempty contiguous subarrays whose sum equals k.',[([1,1,1],2),([1,2,3],3),([0,0],0),([-1,-1,1],0),([3],3),([2],0),([1,-1,1,-1],0),([0]*200,0)],'''
counts = {0:1}
total = result = 0
for x in nums:
    total += x
    result += counts.get(total-k,0)
    counts[total] = counts.get(total,0)+1
return result
''','Integers may be negative or zero. Aim for O(n).')
add(238,'productExceptSelf nums','Return a list where each position holds the product of all the other elements. Use linear time and no division.',single([[1,2,3,4],[-1,1,0,-3,3],[2,5],[0,0],[1,-2,3],[0,2],[4,0,0,2],[-1]*17]),'''
out = [1]*len(nums)
prefix = suffix = 1
for i in range(len(nums)):
    out[i] *= prefix
    prefix *= nums[i]
    out[-1-i] *= suffix
    suffix *= nums[-1-i]
return out
''','At least two signed integers.')
add(49,'groupAnagrams strs','Group words containing exactly the same letters with the same counts. Keep duplicates. Groups and words can appear in any order.',single([['eat','tea','tan','ate','nat','bat'],[''],['a'],['',''],['ab','ba','ab'],['a','aa','aaa'],['abc','bca','bac','b'],['aa','bb','ab','ba']]),'''
groups = {}
for word in strs:
    groups.setdefault(''.join(sorted(word)),[]).append(word)
return list(groups.values())
''','Lowercase English letters. Words can be empty.')
add(128,'longestConsecutive nums','Find the longest run of consecutive integer values, ignoring original positions and duplicates. Return its length.',single([[100,4,200,1,3,2],[],[0,1,1,2],[9],[-2,-1,0,3],[1,3,5],[8,7,6,5,4],[0]*60]),'''
values = set(nums)
best = 0
for x in values:
    if x-1 not in values:
        y = x
        while y in values:
            y += 1
        best = max(best,y-x)
return best
''','Signed integers. Target O(n) expected time.')

lists = [[],[1],[1,2],[2,2],[1,2,3,4,5],[-3,0,4],[3,1,3,2],list(range(25))]
linked = 'ListNode(val, next) is provided. Arrays represent linked lists. An empty list means None.'
add(141,'hasCycle head','Return a boolean indicating whether repeatedly following next revisits a node. Examples show [values, tail index]. A tail index of -1 means no cycle.',single([([3,2,0,-4],1),([1,2],0),([1],-1),([], -1),([1],0),([1,1],-1),([1,2,3],2),(lists[-1],10)]),'''
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow is fast:
        return True
return False
''',linked)
add(19,'removeNthFromEnd head n','Remove the nth node counting from the tail (1 means last). Return the resulting head.',[(a,n) for a,n in zip(lists[1:]+[[4,3,2]],[1,2,1,2,3,1,12,2])],'''
dummy = ListNode(0,head)
fast = slow = dummy
for _ in range(n):
    fast = fast.next
while fast.next:
    fast = fast.next
    slow = slow.next
slow.next = slow.next.next
return dummy.next
''',linked+' n is valid.')
add(206,'reverseList head','Reverse the links of a singly linked list and return the new head.',single(lists),'''
prev = None
while head:
    head.next,prev,head = prev,head,head.next
return prev
''',linked)
add(92,'reverseBetween head left right','Reverse the inclusive segment between 1-based positions left and right. Return the resulting head.',[(a,lo,hi) for a,lo,hi in zip(lists[1:]+[[5,2,8,7]],[1,1,2,2,1,3,5,1],[1,2,2,4,3,4,20,3])],'''
dummy = ListNode(0,head)
before = dummy
for _ in range(left-1):
    before = before.next
tail = before.next
for _ in range(right-left):
    node = tail.next
    tail.next = node.next
    node.next = before.next
    before.next = node
return dummy.next
''',linked+' Positions are valid.')
merge_cases = [([1,2,4],[1,3,4]),([],[]),([],[0]),([1],[]),([-5,2],[0]),([2,2],[2]),([9],[1,2,3]),([-1,0],[-1,0])]
add(21,'mergeTwoLists list1 list2','Merge two ascending linked lists into one ascending list. Return its head.',merge_cases,'''
tail = dummy = ListNode()
while list1 and list2:
    if list1.val > list2.val:
        list1,list2 = list2,list1
    tail.next = list1
    tail,list1 = list1,list1.next
tail.next = list1 or list2
return dummy.next
''',linked)
add(23,'mergeKLists lists','Merge a list of ascending linked-list heads into one ascending linked list. Return its head.',single([[[1,4],[2,3],[1,6]],[],[[]],[[1]],[[2],[],[1]],[[2],[2],[2]],[[-5,3],[-4,0],[1]],[[],[],[]]]),'''
import heapq
heap = [(node.val,i,node) for i,node in enumerate(lists) if node]
heapq.heapify(heap)
tail = dummy = ListNode()
while heap:
    _,i,node = heapq.heappop(heap)
    if node.next:
        heapq.heappush(heap,(node.next.val,i,node.next))
    tail.next = tail = node
return dummy.next
''',linked)
add(20,'isValid s','Return True if each opening bracket closes in the correct order with its matching type. Otherwise return False.',single(['()[]{}','([)]','([])','}', '(((', '[{}()]','(]','()(']),'''
stack = []
pairs = {')':'(',']':'[','}':'{'}
for c in s:
    if c in pairs:
        if not stack or stack.pop()!=pairs[c]:
            return False
    else:
        stack.append(c)
return not stack
''','Nonempty strings of ()[]{}.')
add(394,'decodeString s','Decode each k[text] by repeating its decoded contents k times. Return the full string.',single(['3[a]2[bc]','3[a2[c]]','abc','10[x]','a2[b]z','2[ab3[c]]','1[1[a]]','2[a]2[a]']),'''
stack = []
text,n = '',0
for c in s:
    if c.isdigit():
        n = 10*n+int(c)
    elif c=='[':
        stack.append((text,n))
        text,n = '',0
    elif c==']':
        prefix,k = stack.pop()
        text = prefix+text*k
    else:
        text += c
return text
''','Valid nested expressions with positive repeat counts and lowercase letters.')
add(739,'dailyTemperatures temperatures','For each day return the number of days until a strictly warmer day, or 0 if none exists.',single([[73,74,75,71,69,72,76,73],[30,40,50],[40],[60,60],[80,70,60],[40,40,41],[60,50,55,61],[70,65,70,65]]),'''
out = [0]*len(temperatures)
stack = []
for i,t in enumerate(temperatures):
    while stack and temperatures[stack[-1]]<t:
        j = stack.pop()
        out[j] = i-j
    stack.append(i)
return out
''','Daily temperatures from 30 to 100 inclusive.')
add(84,'largestRectangleArea heights','Return the maximum rectangle area under a histogram of adjacent unit-width bars.',single([[2,1,5,6,2,3],[2,4],[0]]+heights[3:]),'''
stack = []
best = 0
for i,h in enumerate(heights+[0]):
    start = i
    while stack and stack[-1][1]>h:
        start,old = stack.pop()
        best = max(best,old*(i-start))
    stack.append((start,h))
return best
''','Nonnegative heights. Aim for linear time.')
tree = 'TreeNode(val, left, right) is provided. Inputs use level order with null for missing children.'
trees = [[3,9,20,None,None,15,7],[1,None,2],[],[0],[1,2,3,None,5,None,4],[-10,9,20,None,None,15,7],[1,2,None,3],[1,2,3,4,5,6,7]]
add(104,'maxDepth root','Count the nodes on the longest root-to-leaf path. An empty tree has depth zero.',single(trees),'''
if not root:
    return 0
return 1+max(self.maxDepth(root.left),self.maxDepth(root.right))
''',tree)
add(236,'lowestCommonAncestor root p q','Return the deepest node that is an ancestor of both input nodes. A node counts as its own ancestor. Examples show node values.',[(trees[i],a,b) for i,a,b in [(0,9,15),(0,15,7),(1,1,2),(4,2,5),(5,20,7),(6,1,3),(7,4,5),(7,5,6)]],'''
if root in (None,p,q):
    return root
left = self.lowestCommonAncestor(root.left,p,q)
right = self.lowestCommonAncestor(root.right,p,q)
return root if left and right else left or right
''',tree+' Values are unique. Both nodes exist.')
add(124,'maxPathSum root','Return the largest sum along a nonempty connected path. Each node may be used once. The path may start and end anywhere.',single([a for a in trees if a]+[[-7,-8,-2]]),'''
best = float('-inf')
def visit(node):
    nonlocal best
    if not node:
        return 0
    a,b = max(0,visit(node.left)),max(0,visit(node.right))
    best = max(best,a+b+node.val)
    return node.val+max(a,b)
visit(root)
return best
''',tree+' Signed values, nonempty tree.')
levels = '''
level = [root] if root else []
result = []
while level:
    result.append([node.val for node in level])
    level = [child for node in level for child in (node.left,node.right) if child]
'''
add(102,'levelOrder root','Return a list of levels, each containing values from left to right.',single(trees),levels+'return result',tree)
add(199,'rightSideView root','Return the rightmost visible value at each depth, from top to bottom.',single(trees),levels+'return [row[-1] for row in result]',tree)
bsts = [[3,1,4,None,2],[5,3,6,2,4,None,None,1],[1],[0,-1,1],[2,1],[1,None,2,None,3],[4,2,6,1,3,5,7],[-3,-5,-1]]
add(98,'isValidBST root','Return True if every node has only smaller keys in its left subtree and larger keys in its right subtree.',single([bsts[0],[5,1,4,None,None,3,6],[2,2,3],bsts[2],bsts[3],[5,3,7,None,6],[0,None,-1],bsts[6]]),'''
def valid(node,lo,hi):
    if not node:
        return True
    return lo<node.val<hi and valid(node.left,lo,node.val) and valid(node.right,node.val,hi)
return valid(root,float('-inf'),float('inf'))
''',tree)
add(230,'kthSmallest root k','Return the kth smallest key of a binary search tree, counting from 1.',list(zip(bsts,[1,3,1,2,2,3,5,1])),'''
stack = []
while root or stack:
    while root:
        stack.append(root)
        root = root.left
    root = stack.pop()
    k -= 1
    if not k:
        return root.val
    root = root.right
''',tree+' k is valid.')
def grids(rows):
    return single([[list(s) for s in row.split()] for row in rows])
add(200,'numIslands grid','Count connected groups of land cells. Only horizontal and vertical neighbors connect.',grids(['110 010 001','111 111','0','1','10101','10 01','111 101 111','100 000 001']),'''
def flood(i,j):
    if 0<=i<len(grid) and 0<=j<len(grid[0]) and grid[i][j]=='1':
        grid[i][j]='0'
        for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
            flood(i+a,j+b)
        return 1
    return 0
return sum(flood(i,j) for i in range(len(grid)) for j in range(len(grid[0])))
''','Rectangular grid of strings "1" (land) and "0" (water).')
add(133,'cloneGraph node','Return a deep copy of the connected undirected graph reachable from node 1. Preserve values and edges. Return None for an empty graph.',single([[[2,4],[1,3],[2,4],[1,3]],[[]],[],[[2],[1]],[[2,3],[1,3],[1,2]],[[2],[1,3],[2]],[[2,3,4],[1],[1],[1]],[[3],[3],[1,2]]]),'''
copies = {}
def copy(node):
    if node not in copies:
        copies[node] = Node(node.val)
        copies[node].neighbors = [copy(n) for n in node.neighbors]
    return copies[node]
return copy(node) if node else None
''','Node(val, neighbors) is provided. Adjacency row i describes node i+1. Neighbor order is free.')
add(994,'orangesRotting grid','Each minute every rotten orange infects its fresh horizontal and vertical neighbors. Return minutes until no fresh fruit remains, or -1 if impossible.',single([[[2,1,1],[1,1,0],[0,1,1]],[[2,0,1]],[[0,2]],[[1]],[[0]],[[2,1,1,1,2]],[[2,0],[0,1]],[[1,1],[1,2]]]),'''
level = [(i,j) for i,row in enumerate(grid) for j,x in enumerate(row) if x==2]
minutes = 0
while level:
    nxt = []
    for i,j in level:
        for a,b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
            if 0<=a<len(grid) and 0<=b<len(grid[0]) and grid[a][b]==1:
                grid[a][b]=2
                nxt.append((a,b))
    level = nxt
    if level:
        minutes += 1
return -1 if any(1 in row for row in grid) else minutes
''','0 is empty, 1 fresh, 2 rotten. Rectangular integer grid.')
add(1091,'shortestPathBinaryMatrix grid','Find the fewest open cells on a path from top left to bottom right, counting both endpoints. Move in eight directions. Return -1 if unreachable.',single([[[0,1],[1,0]],[[0]],[[1]],[[0,0],[0,1]],[[1,0],[0,0]],[[0,1,0],[0,1,0],[0,1,0]],[[0]*3 for _ in range(3)],[[0,0,0],[1,1,0],[1,1,0]]]),'''
from collections import deque
n = len(grid)
queue = deque([(0,0,1)])
while queue:
    i,j,d = queue.popleft()
    if 0<=i<n and 0<=j<n and grid[i][j]==0:
        grid[i][j]=1
        if i==j==n-1:
            return d
        for a in (-1,0,1):
            for b in (-1,0,1):
                queue.append((i+a,j+b,d+1))
return -1
''','Square grid. 0 is open, 1 blocked.')
add(127,'ladderLength beginWord endWord wordList','Change one letter per step. Each resulting word must be in wordList. Return the minimum number of words including both endpoints, or 0 if impossible.',[('hit','cog','hot dot dog lot log cog'.split()),('hit','cog',['hot']),('a','c',['b','c']),('aa','bb',['bb']),('ab','ac',['ac']),('cat','dog',['cot','cog','dog']),('aa','cc',['ab','ac','cc']),('aa','bc',['aa','bb','bc'])],'''
from collections import deque
remaining = set(wordList)
queue = deque([(beginWord,1)])
while queue:
    word,d = queue.popleft()
    if word == endWord:
        return d
    for other in list(remaining):
        if sum(a!=b for a,b in zip(word,other))==1:
            remaining.remove(other)
            queue.append((other,d+1))
return 0
''','Equal-length lowercase words. Endpoints differ.')
courses = [(2,[[1,0]]),(2,[[1,0],[0,1]]),(4,[[1,0],[2,0],[3,1],[3,2]]),(1,[]),(3,[]),(4,[[0,1],[1,2],[2,0]]),(3,[[0,1],[1,2]]),(5,[[4,2],[3,0]])]
order = '''
edges = [[] for _ in range(numCourses)]
degree = [0]*numCourses
for course,pre in prerequisites:
    edges[pre].append(course)
    degree[course] += 1
result = [i for i,d in enumerate(degree) if not d]
for i in result:
    for j in edges[i]:
        degree[j] -= 1
        if not degree[j]:
            result.append(j)
'''
for n,name,task,end in [(207,'canFinish','Return True if all courses can be completed.','return len(result)==numCourses'),(210,'findOrder','Return any valid course order, or [] if impossible.','return result if len(result)==numCourses else []')]:
    add(n,name+' numCourses prerequisites',task,courses,order+end,'Courses are numbered from 0. Each pair [a,b] requires b before a.')
add(684,'findRedundantConnection edges','A tree gained one undirected edge. Return the last edge in input order whose removal restores a tree.',single([[[1,2],[1,3],[2,3]],[[1,2],[2,3],[3,4],[1,4],[1,5]],[[2,3],[1,3],[1,2]]]+[[[i,i+1] for i in range(1,n)]+[[1,n]] for n in range(4,9)]),'''
parent = list(range(len(edges)+1))
def find(x):
    while x!=parent[x]:
        x = parent[x]
    return x
for u,v in edges:
    a,b = find(u),find(v)
    if a==b:
        return [u,v]
    parent[a]=b
''','Vertices are numbered 1 through len(edges).')
add(743,'networkDelayTime times n k','A signal starts at k and travels along directed edges. Return the time when all nodes have received it, or -1 if some cannot be reached.',[([[2,1,1],[2,3,1],[3,4,1]],4,2),([[1,2,1]],2,1),([[1,2,1]],2,2),([[1,2,0]],2,1),([[1,2,8],[1,3,1],[3,2,2]],3,1),([[2,1,5]],3,2),([[1,2,1],[2,1,2]],2,1),([[1,2,4],[1,3,6]],3,1)],'''
from heapq import heappop,heappush
heap = [(0,k)]
seen = {}
while heap:
    t,u = heappop(heap)
    if u in seen:
        continue
    seen[u]=t
    for a,b,cost in times:
        if a==u:
            heappush(heap,(t+cost,b))
return max(seen.values()) if len(seen)==n else -1
''','Nodes 1 through n. Each edge is [from,to,nonnegative delay].')
add(215,'findKthLargest nums k','Return the kth largest value counting duplicates.',list(zip(heights,[2,1,3,2,4,1,3,2])), 'return sorted(nums)[-k]','1 ≤ k ≤ len(nums).')
add(347,'topKFrequent nums k','Return the k most frequent distinct integers in any order.',[([1,1,1,2,2,3],2),([1],1),([0,0,-1],1),([1,2],2),([-1,-1,-2,-2,4],2),([9]*8,1),([1,2,3,3],1),([4,4,1,1,1,5],2)],'''
from collections import Counter
return [x for x,count in Counter(nums).most_common(k)]
''','The set of k winners is unique.')
intervals = [[[1,3],[2,6],[8,10],[15,18]],[[1,4],[4,5]],[[1,5]],[[1,2]]*3,[[1,9],[2,3],[4,5]],[[5,6],[1,2]],[[1,3],[2,4],[3,5]],[[3,7],[2,6],[1,5]]]
add(56,'merge intervals','Merge all intersecting closed intervals, including those sharing an endpoint. Return disjoint intervals in any order.',single(intervals),'''
out = []
for a,b in sorted(intervals):
    if out and a<=out[-1][1]:
        out[-1][1]=max(out[-1][1],b)
    else:
        out.append([a,b])
return out
''','Each interval is [start,end] with start ≤ end.')
add(435,'eraseOverlapIntervals intervals','Return the fewest intervals to discard so the rest have no overlap. Touching endpoints are allowed.',single(intervals),'''
end = float('-inf')
removed = 0
for a,b in sorted(intervals,key=lambda pair:pair[1]):
    if a<end:
        removed += 1
    else:
        end = b
return removed
''','Each pair has start < end.')
add(55,'canJump nums','Start at index zero. Each entry gives your maximum forward jump. Return True if you can reach the final index.',single([[2,3,1,1,4],[3,2,1,0,4],[0],[0,1],[1,0],[2,0,0],[1,1,0,1],[5,0,0,0]]),'''
reach = 0
for i,x in enumerate(nums):
    if i>reach:
        return False
    reach = max(reach,i+x)
return True
''','Nonempty array of nonnegative integers.')
add(134,'canCompleteCircuit gas cost','Start empty at one station and drive clockwise once around a ring. Collect gas[i] before spending cost[i] to reach the next station. Return the starting index or -1 if impossible.',[([1,2,3,4,5],[3,4,5,1,2]),([2,3,4],[3,4,3]),([1],[1]),([0],[1]),([2,0],[1,1]),([0,3,0],[1,1,1]),([0,0,4],[2,1,1]),([1,1],[2,2])],'''
start = tank = 0
for i,(a,b) in enumerate(zip(gas,cost)):
    tank += a-b
    if tank<0:
        tank,start = 0,i+1
return start if sum(gas)>=sum(cost) else -1
''','Equal nonempty arrays. A valid start is unique.')
rotated = [[4,5,6,7,0,1,2],[3,1],[1],[1,2,3],[-1,0,1,-4],[2,3,4,1],[5,1,2,3,4],[0,-3,-2,-1]]
rotation = 'Distinct integers in ascending order rotated by zero or more positions. Use O(log n) time.'
add(33,'search nums target','Return the zero-based index of target or -1 if absent.',list(zip(rotated,[0,3,2,3,-4,9,5,-2])),'''
lo,hi = 0,len(nums)-1
while lo<=hi:
    m = (lo+hi)//2
    if nums[m]==target:
        return m
    if nums[lo]<=nums[m]:
        go_left = nums[lo]<=target<nums[m]
    else:
        go_left = not nums[m]<target<=nums[hi]
    if go_left:
        hi=m-1
    else:
        lo=m+1
return -1
''',rotation)
add(153,'findMin nums','Return the smallest element in a rotated array.',single(rotated),'''
lo,hi = 0,len(nums)-1
while lo<hi:
    mid=(lo+hi)//2
    if nums[mid]>nums[hi]:
        lo=mid+1
    else:
        hi=mid
return nums[lo]
''',rotation)
add(875,'minEatingSpeed piles h','Each hour choose one pile and eat up to k bananas from it. Return the smallest positive integer k that finishes all piles within h hours.',[([3,6,7,11],8),([30,11,23,4,20],5),([1],2),([10],3),([1,1],2),([9,9],4),([1000000000],1),([5,1,6],12)],'''
lo,hi = 1,max(piles)
while lo<hi:
    m = (lo+hi)//2
    if sum((x+m-1)//m for x in piles)<=h:
        hi=m
    else:
        lo=m+1
return lo
''','Positive pile sizes. h ≥ number of piles.')
add(410,'splitArray nums k','Divide nums into exactly k nonempty contiguous parts. Minimize the largest part sum and return that sum.',[([7,2,5,10,8],2),([1,2,3,4,5],2),([0],1),([0,0],2),([9,1,1],3),([2,3],1),([1,4,4],3),([5,0,5,0],2)],'''
lo,hi = max(nums),sum(nums)
while lo<hi:
    m = (lo+hi)//2
    parts,total = 1,0
    for x in nums:
        if total+x>m:
            parts += 1
            total = 0
        total += x
    if parts<=k:
        hi=m
    else:
        lo=m+1
return lo
''','Nonnegative integers, 1 ≤ k ≤ len(nums).')
distinct = single([[1,2,3],[0],[1,2],[-1,0],[4,2,3],[1,0,-1,2],[9],list(range(5))])
add(78,'subsets nums','Return each subset once, including the empty subset. Ordering is free.',distinct,'''
out = [[]]
for x in nums:
    out += [a+[x] for a in out]
return out
''','Distinct integers, at most 10.')
add(46,'permute nums','Return all permutations. The order of the rows is free.',distinct,'''
from itertools import permutations
return list(permutations(nums))
''','Distinct integers, at most 6.')
add(39,'combinationSum candidates target','List every unique combination summing to target. Each value may be reused without limit. Order is free.',[([2,3,6,7],7),([2,3,5],8),([2],1),([3],9),([2,4],7),([8,2],8),([5,3,2],10),([9,7],7)],'''
out = []
def visit(start,left,path):
    if left==0:
        out.append(path)
    for i in range(start,len(candidates)):
        x = candidates[i]
        if x<=left:
            visit(i,left-x,path+[x])
visit(0,target,[])
return out
''','Distinct positive candidates and a positive target.')
boards = [('ABCE SFCS ADEE','ABCCED'),('ABCE SFCS ADEE','SEE'),('ABCE SFCS ADEE','ABCB'),('A','A'),('AB CD','AD'),('AA','AAA'),('abc def','abef'),('AA AA','AAAA')]
word_search = '''
def exists(word):
    def visit(i,j,k,used):
        if k==len(word):
            return True
        if (i,j) in used or not (0<=i<len(board) and 0<=j<len(board[0])) or board[i][j]!=word[k]:
            return False
        return any(visit(a,b,k+1,used|{(i,j)}) for a,b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)))
    return any(visit(i,j,0,set()) for i in range(len(board)) for j in range(len(board[0])))
'''
adj = 'Move horizontally or vertically. A cell may be used only once per word. Characters are case-sensitive.'
add(79,'exist board word','Return True if the word can be spelled along a path of adjacent cells.',[([list(r) for r in a.split()],b) for a,b in boards],word_search+'return exists(word)',adj)
add(212,'findWords board words','Return all distinct supplied words that occur along paths of adjacent cells, in any order.',[([list(r) for r in a.lower().split()],list(dict.fromkeys([b.lower(),'a','aa','ab','zzz','dc']))) for a,b in boards],word_search+'return [w for w in words if exists(w)]',adj)
add(70,'climbStairs n','Count the different ordered ways to climb n steps using jumps of 1 or 2.',single([2,3,1,4,5,10,20,45]),'''
a,b = 1,1
for _ in range(n):
    a,b = b,a+b
return a
''','1 ≤ n ≤ 45.')
add(198,'rob nums','Return the greatest sum obtainable without choosing adjacent positions.',single([[1,2,3,1],[2,7,9,3,1],[0],[2,1],[0,0],[2,1,1,2],[3,3,3],[9,1,2,9]]),'''
prev,best = 0,0
for x in nums:
    prev,best = best,max(best,prev+x)
return best
''','Nonempty list of nonnegative integers.')
add(322,'coinChange coins amount','Return the fewest coins that sum exactly to amount, or -1 if impossible. Each denomination can be used arbitrarily often.',[([1,2,5],11),([2],3),([1],0),([3],6),([2,5],1),([1,3,4],6),([7,3],21),([5,2],27)],'''
dp = [0]+[amount+1]*amount
for c in coins:
    for i in range(c,amount+1):
        dp[i]=min(dp[i],dp[i-c]+1)
return dp[-1] if dp[-1]<=amount else -1
''','Positive denominations and nonnegative amount.')
add(300,'lengthOfLIS nums','Return the length of the longest strictly increasing subsequence. You may skip elements while preserving their order.',single([[10,9,2,5,3,7,101,18],[0,1,0,3,2,3],[7]*5,[0],[-3,-2,-1],[3,2,1],[2,2,3,3],[4,10,4,3,8,9]]),'''
from bisect import bisect_left
tails = []
for x in nums:
    i=bisect_left(tails,x)
    tails[i:i+1]=[x]
return len(tails)
''','Nonempty integer list. Aim for O(n log n).')
add(139,'wordBreak s wordDict','Return True if s can be segmented entirely into dictionary words. Reuse is allowed.',[('leetcode',['leet','code']),('applepenapple',['apple','pen']),('catsandog','cats dog sand and cat'.split()),('a',['a']),('aaaaaaa',['aaa','aaaa']),('a',['b']),('aaaaab',['a','aa']),('cars',['car','ca','rs'])],'''
ok = {0}
for i in range(len(s)):
    if i in ok:
        for word in wordDict:
            if s.startswith(word,i):
                ok.add(i+len(word))
return len(s) in ok
''','Nonempty lowercase words and input.')
add(309,'maxProfit prices','Maximize profit buying and selling one share at a time. After selling, wait one full day before buying again. Return the maximum profit.',single([[1,2,3,0,2],[1],[3,1],[1,5],[1,5,1,5],[0,0],[2,1,4,5,2,9,7],[1,2,1,2,1,2]]),'''
rest,sold,hold = 0,0,float('-inf')
for price in prices:
    rest,sold,hold = max(rest,sold),hold+price,max(hold,rest-price)
return max(rest,sold)
''','Nonnegative daily prices. Start without a share.')
add(416,'canPartition nums','Return True if every value can be assigned to one of two groups with equal sums.',single([[1,5,11,5],[1,2,3,5],[1],[1,1],[2,2,3,5],[3,3,3,3],[1,2,5],[1,2,3]]),'''
sums = {0}
for x in nums:
    sums |= {s+x for s in sums}
return sum(nums)%2==0 and sum(nums)//2 in sums
''','Nonempty array of positive integers.')
add(62,'uniquePaths m n','Count paths from the top-left to bottom-right cell of an m by n grid. Only moves down or right are allowed.',[(3,7),(3,2),(1,1),(1,8),(9,1),(2,2),(5,5),(10,10)],'''
from math import comb
return comb(m+n-2,m-1)
''','Positive dimensions.')
strings=[('abcde','ace'),('abc','abc'),('abc','def'),('a','b'),('ab','ba'),('banana','ananas'),('aaaa','aa'),('xyz','xz')]
add(1143,'longestCommonSubsequence text1 text2','Return the longest length obtainable by deleting characters from both strings until they match. Keep relative order.',strings,'''
dp = [0]*(len(text2)+1)
for a in text1:
    row = [0]
    for j,b in enumerate(text2):
        row.append(dp[j]+1 if a==b else max(dp[j+1],row[-1]))
    dp = row
return dp[-1]
''','Two nonempty lowercase strings.')
add(72,'minDistance word1 word2','Return the minimum single-character insertions, deletions and replacements needed to turn word1 into word2.',[('horse','ros'),('intention','execution'),('',''),('a',''),('','ab')]+strings[4:7],'''
dp = list(range(len(word2)+1))
for i,a in enumerate(word1):
    row = [i+1]
    for j,b in enumerate(word2):
        row.append(min(dp[j]+(a!=b),dp[j+1]+1,row[-1]+1))
    dp = row
return dp[-1]
''','Lowercase strings, possibly empty.')
def design(number,name,methods,description,traces,solution):
    starter = 'class '+name+':\n'+''.join('    def '+sig+':\n        pass\n\n' for sig in methods)
    bank.append(dict(id=number,title=titles[number],method=name,params=['operations'],
                     starter=starter,solution=solution,minutes=35,prompt=description,
                     limits='Each inner list is [method, ...arguments]. The first call constructs the object. Return None for construction and mutations. Outputs follow call order.',
                     inputs=[[[[name]+args]+ops] for args,ops in traces]))

design(146,'LRUCache',['__init__(self, capacity)','get(self, key)','put(self, key, value)'],
       'Implement a positive-capacity least recently used cache. get returns the stored integer or -1. Successful reads and writes mark a key recent. Evict the least recent key on overflow. Aim for average O(1) per call.',
       [([cap],[['get',op] if isinstance(op,int) else ['put',*op] for op in ops]) for cap,ops in [
       (2,[(1,1),(2,2),1,(3,3),2,3]),(1,[(1,7),(2,5),1,2]),(2,[3]),(1,[(0,0),0]),(2,[(1,2),(1,3),1]),(2,[(1,1),(2,2),(1,4),(3,5),2,1]),(3,[(i,i) for i in range(7)]+[0,4,5,6]),(1,[(2,4),9,2])]],'''
from collections import OrderedDict
class LRUCache:
    def __init__(self, capacity):
        self.data = OrderedDict()
        self.capacity = capacity
    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]
    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data)>self.capacity:
            self.data.popitem(last=False)
''')
design(295,'MedianFinder',['__init__(self)','addNum(self, num)','findMedian(self)'],
       'Maintain a stream of integers. Return the middle value in sorted order, or the mean of the middle pair for an even count.',
       [([],[call for x in seq for call in [['addNum',x],['findMedian']]]) for seq in [[1,2,3],[5],[-2,1],[0,0],[9,6,4,1],[-9,-3,-1],[2,2,3,4],[10,-10,0,7,-1]]],'''
from heapq import heappush, heappop
class MedianFinder:
    def __init__(self):
        self.low, self.high = [], []
    def addNum(self, num):
        heappush(self.low,-num)
        heappush(self.high,-heappop(self.low))
        if len(self.high)>len(self.low):
            heappush(self.low,-heappop(self.high))
    def findMedian(self):
        if len(self.low)>len(self.high):
            return -self.low[0]
        return (self.high[0]-self.low[0])/2
''')
design(208,'Trie',['__init__(self)','insert(self, word)','search(self, word)','startsWith(self, prefix)'],
       'Store lowercase words. search checks exact membership and startsWith checks whether any inserted word begins with the supplied prefix. Return booleans for queries.',
       [([],[['insert',w] for w in words]+[['search',key],['startsWith',key]]) for words,key in [
       (['apple'],'app'),(['cat'],'cat'),(['hi'],'hit'),([],'a'),(['a','a'],'a'),(['car','cat'],'ca'),(['ab','a'],'a'),(['cab','cat'],'bat')]],'''
class Trie:
    def __init__(self):
        self.root = {}
    def insert(self, word):
        node = self.root
        for c in word:
            node = node.setdefault(c,{})
        node[None] = True
    def walk(self, word):
        node = self.root
        for c in word:
            node = node.get(c,{})
        return node
    def search(self, word):
        return None in self.walk(word)
    def startsWith(self, prefix):
        return bool(self.walk(prefix))
''')

if __name__ == '__main__':
    from grader import execute, matches
    assert len(bank)==len(titles)==65
    by_id={q['id']:q for q in bank}
    ordered=[by_id[i] for i in titles]
    for q in ordered:
        q['topic']=topics[q['id']]
        q['cases']=[]
        for args in q.pop('inputs'):
            args=json.loads(json.dumps(args))
            value = execute(q['solution'],q['id'],q['method'],args)
            assert matches(q['id'],args,value,value),q['id']
            q['cases'].append([args,value])
        assert len(q['cases'])==8
    (root/'bank.js').write_text('const coreQuestions = '+'[\n'+',\n'.join(json.dumps(q,ensure_ascii=False) for q in ordered)+'\n]'+'\n')
