# Python3 program to show segment tree operations like
# construction, query and update
from math import ceil, log2;

# A utility function to get the
# middle index from corner indexes
def getMid(s, e):
    return s + (e -s)//2;

""""A recursive function to get the array sum of values 
in the given range of the array. The following 
are parameters for this function

st --> Pointer to segment tree
st --> Index of current node in the segment tree
Initially 0 is passed as root is always at index 0
ss & se --> Staarting and ending at indexes of segment
    represented by current node, i.e., st[si]
qs & qe --> Starting and ending indexes of quarry range
"""
def getSumUtil(st, ss, se, qs, qe, si) :
    # If segment of this node is a part of given range,
    # then return the sum of the segment
    if (qs <= ss and qe >= se):
        return st[si];

    # If segment of this node is
    # outside the given range
    if (se < qs or ss > qe) :
        return 0;

    # If a part of this segment overlaps
    # with the given range
    mid = getMid(ss, se);

    return (getSumUtil(st, ss, mid, qs, qe, 2 * si + 1) + 
            getSumUtil(st, mid + 1, se, qs, qe, 2 * si + 2));

def updateValueUtil(st, ss, se, i, diff, si) :
    # Base Case: If the input index lies
    # outside the range of this segment
    if (i < ss or i > se) :
        return;

    # If the input index is in range of this node,
    # then update the value of the node and its children
    st[si] = st[si] + diff;

    if (se != ss):
        mid = getMid(ss, se);
        updateValueUtil(st, ss, mid, i, 
                        diff, 2 * si + 1);
        updateValueUtil(st, mid + 1, se, i, 
                        diff, 2 * si + 2);

def updateValue(arr, st, n, i, new_val) :
    # Check for erroneous input index
    if (i < 0 or i > n -1) :
        print("Invalid Input", end = "");
        return;

    # Get the difference between
    # new value and old value
    diff = new_val - arr[i];

    # Update the value in array
    arr[i] = new_val;

    # Update the values of nodes in segment tree
    updateValueUtil(st, 0, n - 1, i, diff, 0);

def getSum(st, n, qs, qe) :
    # Check for erroneous input values
    if (qs < 0 or qe > n - 1 or qs > qe):
        print("Invalid Input", end = "");
        return -1;

    return getSumUtil(st, 0, n - 1, qs, qe, 0);

# A recursive function that constructs 
# Segment Tree for array[ss..se]
# si is index of current node in segment tree st
def constructSTUtil(arr, ss, se, st, si) :
    # If there is one element in array,
    # store it in current node of
    # segment tree and return
    if (ss == se) :
        st[si] = arr[ss];
        return arr[ss];