# linked_list.py
# Nov. 10, 2025
# Author: Ali Soliman
# MSE 240 Assignment 2 Step 2
# This program keeps track of a linked list keeping track of the data and performing tasks such as append and remove
# Takes in empty list and returns output performing tasks such as append and remove
# Student ID: 20951172
# Email: aasolima@uwaterloo.ca


# Copyright 2023, Oliver S. Schneider
# Copyright 2013, Michael H. Goldwasser
#
# Adapted from the Dynamic Array object, which was
# developed for use with the book:
#
#    Data Structures and Algorithms in Python
#    Michael T. Goodrich, Roberto Tamassia, and Michael H. Goldwasser
#    John Wiley & Sons, 2013
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.


class ListNode:
  """A node in a linked list"""

  def __init__(self, data, next=None):
    """Constructor"""
    self.data = data
    self.next = next


class LinkedList:
  """ LinkedList
    A simplified List implemented using linked nodes.
    Uses explicit "get" and "set" functions rather
    than sequence indexing notation.
  """

  def __init__(self):
    """Create an empty list."""

    # Pointer to the first node (front/head) of the list.
    self._front: ListNode | None = None

    # References allowed by the spec of the assignment:
    self._tail: ListNode | None = None  # pointer to the last node
    self._size: int = 0        
    

  ###################
	#    Accessors    #
	###################

  def length(self) -> int:
    """Return number of elements stored in the array."""
    return self._size
  
  def contains(self, value, map_to_key=lambda x : x) -> bool:
    """ contains
      Returns True if value is in the list, False otherwise
      
      map_to_key: an optional mapping function from the stored
        object type to the key to compare with.
    """
    cur = self._front
    while cur is not None:
        
        if map_to_key(cur.data) == value:
            return True
        
        cur = cur.next

    return False
  
  def find_index_byvalue(self, value, map_to_key=lambda x : x) -> int:
    """ find_index_byvalue
      Returns the first index of value, or -1 if not found
      
      value: the value to find as an object,
        or the key to compare to (if using map_to_key)

      map_to_key: an optional mapping function from the stored
        object type to the key to compare with.
    """
    idx, cur = 0, self._front

    while cur is not None:
        
        if map_to_key(cur.data) == value:
            return idx
        
        cur = cur.next
        idx += 1

    return -1

  def get(self, k : int) -> object:
    """Return element at index k."""

    if k < 0 or k >= self._size:
        raise IndexError("Index out of range")

    cur = self._front

    for _ in range(k):
        cur = cur.next

    return cur.data
    

  ##################
	#    Mutators    #
	##################

  def _get_node_k(self, k):
    """ Optional private helper function """

    curr = self._front

    for _ in range(k):
        curr = curr.next

    return curr

  def set(self, k, value):
    """Set element at index k"""

    if k < 0 or k >= self._size:
        raise IndexError("Index out of range")

    cur = self._front

    for _ in range(k):
        cur = cur.next

    # Overwrite the normalized data
    cur.data = value


  def append(self, obj):
    """Add object to end of the array."""

    new_node = ListNode(obj)
    # Normalize: ensure every node we own has a public `obj`
    new_node.data = obj
    new_node.next = None

    if self._front is None:
        self._front = new_node

    else:
        cur = self._front

        while cur.next is not None:
            cur = cur.next

        cur.next = new_node

    self._size += 1



  def insert(self, k, value):
    """Insert value at index k, shifting subsequent values rightward."""

    # Basic validation
    if k < 0 or k > self._size:
        raise IndexError("Index out of range")

    new_node = ListNode(value)
    # Normalize the payload
    new_node.data = value

    if k == 0:
        new_node.next = self._front
        self._front = new_node

    else:
        prev = self._front

        for _ in range(k - 1):
            prev = prev.next

        new_node.next = prev.next
        prev.next = new_node

    self._size += 1



  def remove(self, k : int) -> object:
    """Remove the value at index k, returning it
    """
    if k < 0 or k >= self._size:
        raise IndexError("Index out of range")

    if k == 0:
        removed = self._front
        self._front = removed.next

        if self._size == 1:
            self._tail = None

    else:
        prev = self._get_node_k(k - 1)
        removed = prev.next
        prev.next = removed.next

        if removed is self._tail:
            self._tail = prev

    self._size -= 1

    return removed.data



	#################
	#    Sorting    #
	#################

  def _swap(self, i : int, j : int):
    """_swap
      Optional private helper function to swap two objects in place.
      Intended to help with sorting algorithms
    """
    if i == j:
        return
    
    if j < i:
        i, j = j, i  

    ni = self._get_node_k(i)
    nj = self._get_node_k(j)
    ni.data, nj.data = nj.data, ni.data




  def sort(self, map_to_key=lambda x : x, descending=False):
    """ sort
      Sorts the list in-place using selection sort algorithm.
      Default is to sort in ascending order.

      map_to_key: an optional mapping function from the stored
        object type to the key to sort by with.

      descending: an optional boolean to declare if the sort
      should be descending rather than ascending.
    """
    n = self._size

    if n <= 1:
        return

    for i in range(n - 1):
        # index of best element for position i:
        best_idx = i
        best_key = map_to_key(self._get_node_k(i).data)

        for j in range(i + 1, n):
            cur_key = map_to_key(self._get_node_k(j).data)
            better = cur_key > best_key if descending else cur_key < best_key

            if better:
                best_idx = j
                best_key = cur_key

        if best_idx != i:
            self._swap(i, best_idx)


