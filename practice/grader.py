import collections
import contextlib
import copy
import io
import json
import math
import traceback
import typing

class ListNode:
    def __init__(self,val=0,next=None):
        self.val,self.next = val,next

class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val,self.left,self.right = val,left,right

class Node:
    def __init__(self,val=0,neighbors=None):
        self.val,self.neighbors = val,neighbors or []

def linked(values, pos=-1):
    nodes = [ListNode(x) for x in values]
    for a,b in zip(nodes,nodes[1:]):
        a.next=b
    if pos>=0:
        nodes[-1].next=nodes[pos]
    return nodes[0] if nodes else None

def tree(values):
    if not values:
        return None,{}
    root=TreeNode(values[0])
    nodes={root.val:root}
    pending=collections.deque([root])
    rest=iter(values[1:])
    while pending:
        parent=pending.popleft()
        for side in ('left','right'):
            v=next(rest,None)
            if v is not None:
                child=TreeNode(v)
                setattr(parent,side,child)
                nodes[v]=child
                pending.append(child)
    return root,nodes

def graph_result(node,original):
    if node is None:
        return []
    pending=[node]
    found={}
    if node.val!=1:
        raise ValueError('Return the clone of the starting node')
    while pending:
        current=pending.pop()
        if current in original:
            raise ValueError('A node from the input was reused')
        if current.val in found:
            if found[current.val] is not current:
                raise ValueError('Duplicate node')
            continue
        found[current.val]=current
        pending.extend(current.neighbors)
    return [sorted(v.val for v in found[i].neighbors) for i in range(1,len(found)+1)]

def execute(source,number,method,inputs):
    scope={name:getattr(typing,name) for name in typing.__all__}
    scope.update(ListNode=ListNode,TreeNode=TreeNode,Node=Node)
    scope['__name__']='solution'
    exec(compile(source,'solution.py','exec'),scope)
    args=copy.deepcopy(inputs)
    if number in (146,208,295):
        init,*calls=args[0]
        obj=scope[method](*init[1:])
        return [None]+[getattr(obj,name)(*params) for name,*params in calls]
    if number==141:
        args=[linked(*args[0])]
    elif number in (19,206,92):
        args[0]=linked(args[0])
    elif number==21:
        args=list(map(linked,args))
    elif number==23:
        args=[list(map(linked,args[0]))]
    elif number in (104,236,124,102,199,98,230):
        args[0],nodes=tree(args[0])
        if number==236:
            args[1:]=[nodes[v] for v in args[1:]]
    elif number==133:
        original=[Node(i+1) for i in range(len(args[0]))]
        for node,row in zip(original,args[0]):
            node.neighbors=[original[j-1] for j in row]
        args=[original[0] if original else None]
    result=getattr(scope['Solution'](),method)(*args)
    if number==133:
        if not original and result is not None:
            raise ValueError("Expected an empty graph")
        return graph_result(result,set(original))
    if number==236:
        if result not in nodes.values():
            raise ValueError('Return a node from the tree')
        return result.val
    if number in (19,206,92,21,23):
        values=[]
        seen=set()
        while result is not None:
            if result in seen:
                raise ValueError('Cycle in returned list')
            seen.add(result)
            values.append(result.val)
            result=result.next
        return values
    return result

def matches(number,args,actual,expected):
    if number==210 and expected:
        n,edges=args
        if not isinstance(actual,(list,tuple)) or sorted(actual)!=list(range(n)):
            return False
        rank={v:i for i,v in enumerate(actual)}
        return all(rank[b]<rank[a] for a,b in edges)
    if number==295:
        return isinstance(actual,list) and len(actual)==len(expected) and all(
            a is None if b is None else type(a) in (float,int) and math.isclose(a,b,abs_tol=1e-5)
            for a,b in zip(actual,expected))
    def normalize(value):
        if number in (15,49,78,39):
            return sorted(sorted(row) for row in value)
        if number in (46,56):
            return sorted(list(row) for row in value)
        if number in (1,347,212):
            return sorted(value)
        return value
    return json.dumps(normalize(actual))==json.dumps(normalize(expected))

def grade(request):
    rows=[]
    number=request.get('id')
    for i,(value,expected) in enumerate(request['cases']):
        buf=io.StringIO()
        try:
            with contextlib.redirect_stdout(buf),contextlib.redirect_stderr(buf):
                args=value if number else [value]
                result=execute(request['source'],number,request['method'],args)
                ok=matches(number,args,result,expected)
                detail=buf.getvalue()[:1500]+'Returned '+repr(result)[:500]
        except BaseException:
            ok=False
            detail=traceback.format_exc(limit=-4)[-1300:]
        rows.append([ok,detail if i<3 else ''])
    return json.dumps(rows)
